-- Clean The Giant Robot: server entry point.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage.Shared.Config)
local MapBuilder = require(script.Parent.MapBuilder)
local DataService = require(script.Parent.DataService)

local Remotes = ReplicatedStorage:WaitForChild("Remotes")

------------------------------------------------------------------------
-- Map & dirt state
------------------------------------------------------------------------
local map = MapBuilder.Build()
local dirtParts: { BasePart } = map.dirt
local total = #dirtParts
local cleanedCount = 0
local robotLevel = 1
local celebrating = false

local function resetDirt()
	cleanedCount = 0
	local hpMult = Config.LevelHPMult ^ (robotLevel - 1)
	local valueMult = Config.LevelValueMult ^ (robotLevel - 1)
	for _, d in dirtParts do
		local h = math.max(0, d.Position.Y)
		local hp = math.ceil(Config.DirtBaseHP * (1 + h * Config.HeightHPBonus) * hpMult)
		d:SetAttribute("MaxHP", hp)
		d:SetAttribute("HP", hp)
		d:SetAttribute("Value", math.ceil(Config.DirtBaseValue * (1 + h * Config.HeightValueBonus) * valueMult))
		d.Transparency = 0
		d.CanCollide = true
		d.CanQuery = true
		d.CanTouch = false
	end
end
resetDirt()

local progressDirty = true
local function broadcastProgress(target: Player?)
	if target then
		Remotes.ProgressUpdate:FireClient(target, cleanedCount, total, robotLevel)
	else
		Remotes.ProgressUpdate:FireAllClients(cleanedCount, total, robotLevel)
	end
end
task.spawn(function()
	while true do
		task.wait(0.25)
		if progressDirty then
			progressDirty = false
			broadcastProgress()
		end
	end
end)

local function notifyAll(text: string, kind: string?)
	Remotes.Notify:FireAllClients(text, kind or "info")
end

------------------------------------------------------------------------
-- Players
------------------------------------------------------------------------
local lastHit: { [Player]: number } = {}
local stageOf: { [Player]: number } = {}

local function sendState(player: Player)
	local data = DataService.Get(player)
	if not data then
		return
	end
	Remotes.StateUpdate:FireClient(player, data)
	local ls = player:FindFirstChild("leaderstats")
	if ls then
		ls.Coins.Value = data.coins
		ls.Cleaned.Value = data.cleaned
		ls.Rebirths.Value = data.rebirths
	end
end

local function makeTool(def): Tool
	local tool = Instance.new("Tool")
	tool.Name = def.name
	tool.CanBeDropped = false
	tool.ToolTip = string.format("Power %d · Range %d", def.power, def.range)
	tool:SetAttribute("CleaningTool", def.id)
	tool:SetAttribute("Range", def.range)
	tool:SetAttribute("Cooldown", def.cooldown)
	local handle = Instance.new("Part")
	handle.Name = "Handle"
	handle.Size = Vector3.new(def.size[1], def.size[2], def.size[3])
	handle.Color = Color3.fromRGB(def.color[1], def.color[2], def.color[3])
	handle.Material = if def.id == "Laser" or def.id == "Nano" then Enum.Material.Neon else Enum.Material.SmoothPlastic
	handle.CanCollide = false
	handle.Massless = true
	handle.Parent = tool
	return tool
end

local function giveTool(player: Player, autoEquip: boolean)
	local data = DataService.Get(player)
	if not data then
		return
	end
	local def = Config.GetTool(data.equipped) or Config.Tools[1]
	-- remove old cleaning tools from backpack and hands
	local containers = { player:FindFirstChild("Backpack"), player.Character }
	for _, c in containers do
		if c then
			for _, t in c:GetChildren() do
				if t:IsA("Tool") and t:GetAttribute("CleaningTool") then
					t:Destroy()
				end
			end
		end
	end
	local tool = makeTool(def)
	tool.Parent = player:FindFirstChild("Backpack")
	local hum = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
	if autoEquip and hum then
		hum:EquipTool(tool)
	end
end

local function onCharacter(player: Player, character: Model)
	local root = character:WaitForChild("HumanoidRootPart", 10)
	local stage = stageOf[player] or 1
	local cp = map.checkpoints[stage]
	if root and cp and stage > 1 then
		task.wait()
		character:PivotTo(cp.CFrame + Vector3.new(0, 4, 0))
	end
	task.wait(0.2)
	giveTool(player, true)
end

local function onPlayerAdded(player: Player)
	local data = DataService.Load(player)
	stageOf[player] = 1

	local ls = Instance.new("Folder")
	ls.Name = "leaderstats"
	for _, name in { "Coins", "Cleaned", "Rebirths" } do
		local v = Instance.new("IntValue")
		v.Name = name
		v.Parent = ls
	end
	ls.Parent = player

	player.CharacterAdded:Connect(function(c)
		onCharacter(player, c)
	end)
	if player.Character then
		task.spawn(onCharacter, player, player.Character)
	end
	sendState(player)
	broadcastProgress(player)
	Remotes.Notify:FireClient(player, "Welcome! Hold click on the dirt to clean the robot", "info")
	return data
end

Players.PlayerAdded:Connect(onPlayerAdded)
for _, p in Players:GetPlayers() do
	task.spawn(onPlayerAdded, p)
end
Players.PlayerRemoving:Connect(function(player)
	DataService.Release(player)
	lastHit[player] = nil
	stageOf[player] = nil
end)
DataService.StartAutosave(Config.AutosaveSeconds)

-- Checkpoints
for i, cp in map.checkpoints do
	if i > 1 then
		cp.Touched:Connect(function(hit)
			local character = hit.Parent
			local player = character and Players:GetPlayerFromCharacter(character)
			if player and (stageOf[player] or 1) < i then
				stageOf[player] = i
				Remotes.Notify:FireClient(player, "Checkpoint " .. i .. " saved!", "good")
			end
		end)
	end
end

------------------------------------------------------------------------
-- Cleaning
------------------------------------------------------------------------
local function distanceToPart(point: Vector3, part: BasePart): number
	local rel = part.CFrame:PointToObjectSpace(point)
	local half = part.Size / 2
	local clamped = Vector3.new(
		math.clamp(rel.X, -half.X, half.X),
		math.clamp(rel.Y, -half.Y, half.Y),
		math.clamp(rel.Z, -half.Z, half.Z)
	)
	return (rel - clamped).Magnitude
end

local function celebrate()
	celebrating = true
	for _, eye in map.eyes do
		eye.Color = Color3.fromRGB(80, 240, 255)
	end
	if map.antennaBall then
		map.antennaBall.Color = Color3.fromRGB(80, 255, 120)
	end
	local head = map.antennaBall
	local burst
	if head then
		burst = Instance.new("ParticleEmitter")
		burst.Texture = "rbxasset://textures/particles/sparkles_main.dds"
		burst.Color = ColorSequence.new(Color3.fromRGB(255, 230, 80), Color3.fromRGB(80, 240, 255))
		burst.Speed = NumberRange.new(30, 60)
		burst.SpreadAngle = Vector2.new(180, 180)
		burst.Lifetime = NumberRange.new(1.5, 3)
		burst.Size = NumberSequence.new(2, 0)
		burst.Rate = 0
		burst.Parent = head
		burst:Emit(200)
	end

	notifyAll(string.format("ROBOT #%d IS SPARKLING CLEAN! Bonus for everyone!", robotLevel), "big")
	for _, player in Players:GetPlayers() do
		local data = DataService.Get(player)
		if data then
			local bonus = math.floor(Config.CleanBonusPerLevel * robotLevel * Config.CoinMultiplier(data.rebirths))
			data.coins += bonus
			sendState(player)
			Remotes.Reward:FireClient(player, bonus, nil)
		end
	end

	for t = Config.CleanCelebrationSeconds, 1, -1 do
		if t % 5 == 0 or t <= 3 then
			notifyAll(string.format("Robot #%d gets dirty in %d...", robotLevel + 1, t), "info")
		end
		if burst and t % 4 == 0 then
			burst:Emit(80)
		end
		task.wait(1)
	end
	if burst then
		burst:Destroy()
	end

	robotLevel += 1
	for _, eye in map.eyes do
		eye.Color = Color3.fromRGB(40, 40, 50)
	end
	if map.antennaBall then
		map.antennaBall.Color = Color3.fromRGB(255, 60, 60)
	end
	resetDirt()
	progressDirty = true
	notifyAll(string.format("Robot #%d is covered in dirt! Dirt is tougher but pays more!", robotLevel), "big")
	celebrating = false
end

Remotes.CleanRequest.OnServerEvent:Connect(function(player: Player, dirt: any)
	if celebrating or typeof(dirt) ~= "Instance" or not dirt:IsA("BasePart") or dirt.Parent ~= map.dirtFolder then
		return
	end
	local data = DataService.Get(player)
	local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
	if not data or not root then
		return
	end
	local def = Config.GetTool(data.equipped)
	if not def then
		return
	end
	-- must actually hold the tool
	local held = player.Character:FindFirstChildOfClass("Tool")
	if not held or held:GetAttribute("CleaningTool") ~= def.id then
		return
	end
	local now = os.clock()
	if now - (lastHit[player] or 0) < def.cooldown * 0.75 then
		return
	end
	if distanceToPart(root.Position, dirt) > def.range + 3 then
		return
	end
	local hp = dirt:GetAttribute("HP") or 0
	if hp <= 0 then
		return
	end
	lastHit[player] = now

	hp = math.max(0, hp - def.power)
	dirt:SetAttribute("HP", hp)
	local maxHp = dirt:GetAttribute("MaxHP") or 1
	if hp > 0 then
		dirt.Transparency = 0.65 * (1 - hp / maxHp)
		return
	end

	-- patch cleaned!
	dirt.Transparency = 1
	dirt.CanCollide = false
	dirt.CanQuery = false
	local reward = math.floor((dirt:GetAttribute("Value") or 1) * Config.CoinMultiplier(data.rebirths))
	data.coins += reward
	data.cleaned += 1
	sendState(player)
	Remotes.Reward:FireClient(player, reward, dirt.Position)

	cleanedCount += 1
	progressDirty = true
	if cleanedCount >= total then
		task.spawn(celebrate)
	end
end)

------------------------------------------------------------------------
-- Shop & rebirth
------------------------------------------------------------------------
Remotes.BuyTool.OnServerEvent:Connect(function(player: Player, id: any)
	local data = DataService.Get(player)
	local def = type(id) == "string" and Config.GetTool(id)
	if not data or not def or data.owned[def.id] then
		return
	end
	if data.coins < def.price then
		Remotes.Notify:FireClient(player, "Not enough coins!", "bad")
		return
	end
	data.coins -= def.price
	data.owned[def.id] = true
	data.equipped = def.id
	sendState(player)
	giveTool(player, true)
	Remotes.Notify:FireClient(player, "You bought " .. def.name .. "!", "good")
end)

Remotes.EquipTool.OnServerEvent:Connect(function(player: Player, id: any)
	local data = DataService.Get(player)
	if not data or type(id) ~= "string" or not data.owned[id] or not Config.GetTool(id) then
		return
	end
	data.equipped = id
	sendState(player)
	giveTool(player, true)
end)

Remotes.Rebirth.OnServerEvent:Connect(function(player: Player)
	local data = DataService.Get(player)
	if not data then
		return
	end
	local cost = Config.RebirthCost(data.rebirths)
	if data.coins < cost then
		Remotes.Notify:FireClient(player, "You need " .. Config.FormatNumber(cost) .. " coins to rebirth", "bad")
		return
	end
	data.coins = 0
	data.rebirths += 1
	data.owned = { Sponge = true }
	data.equipped = "Sponge"
	sendState(player)
	giveTool(player, true)
	Remotes.Notify:FireClient(
		player,
		string.format("REBIRTH %d! Coins x%.1f forever", data.rebirths, Config.CoinMultiplier(data.rebirths)),
		"big"
	)
end)
