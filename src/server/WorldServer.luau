-- A world: one team (1-4 players) cleans the giant, then fights the Hunter together.
-- Coins, tools and upgrades live only inside this world; gears are saved forever.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TeleportService = game:GetService("TeleportService")
local Workspace = game:GetService("Workspace")

local Config = require(ReplicatedStorage.Shared.Config)
local MapBuilder = require(script.Parent.MapBuilder)
local BossBuilder = require(script.Parent.BossBuilder)
local DataService = require(script.Parent.DataService)

local Remotes = ReplicatedStorage:WaitForChild("Remotes")

local WorldServer = {}

function WorldServer.Start()
	local map = MapBuilder.Build()
	local dirtParts: { BasePart } = map.dirt
	local total = #dirtParts
	local cleanedCount = 0
	local phase = "Clean" -- Clean -> Awaken -> Boss -> End
	local teamSize = nil
	local hpMult = 1

	local runs: { [Player]: any } = {}
	local lastHit: { [Player]: number } = {}

	local function notifyAll(text: string, kind: string?)
		Remotes.Notify:FireAllClients(text, kind or "info")
	end

	------------------------------------------------------------------------
	-- Dirt
	------------------------------------------------------------------------
	local function resetDirt()
		cleanedCount = 0
		for _, d in dirtParts do
			local h = math.max(0, d.Position.Y)
			local hp = math.ceil(Config.DirtBaseHP * (1 + h * Config.HeightHPBonus) * hpMult)
			d:SetAttribute("MaxHP", hp)
			d:SetAttribute("HP", hp)
			d:SetAttribute("Value", math.ceil(Config.DirtBaseValue * (1 + h * Config.HeightValueBonus)))
			d.Transparency = 0
			d.CanCollide = true
			d.CanQuery = true
			d.CanTouch = false
		end
	end

	------------------------------------------------------------------------
	-- Top bar
	------------------------------------------------------------------------
	local boss = nil
	local bossHP, bossMax, bossDeadline = 0, 1, 0
	local endText = ""

	local function barState()
		if phase == "Clean" then
			local pct = cleanedCount / math.max(1, total)
			return pct, string.format("GIANT  %d%% CLEAN", math.floor(pct * 100)), "clean"
		elseif phase == "Awaken" then
			return 1, "THE GIANT IS WAKING UP...", "clean"
		elseif phase == "Boss" then
			local left = math.max(0, math.ceil(bossDeadline - os.clock()))
			return bossHP / bossMax,
				string.format("HUNTER  %s HP  ·  %d:%02d", Config.FormatNumber(bossHP), left // 60, left % 60),
				"boss"
		end
		return 1, endText, "end"
	end

	local barDirty = true
	local function sendBar(target: Player?)
		local f, text, style = barState()
		if target then
			Remotes.ProgressUpdate:FireClient(target, f, text, style)
		else
			Remotes.ProgressUpdate:FireAllClients(f, text, style)
		end
	end
	task.spawn(function()
		while true do
			task.wait(0.25)
			if barDirty or phase == "Boss" then
				barDirty = false
				sendBar()
			end
		end
	end)

	------------------------------------------------------------------------
	-- Players
	------------------------------------------------------------------------
	local function newRun(profile)
		local start = math.clamp(1 + (profile.workshop.StartTool or 0), 1, #Config.Tools)
		local owned = {}
		for i = 1, start do
			owned[Config.Tools[i].id] = true
		end
		return {
			coins = 0,
			owned = owned,
			equipped = Config.Tools[start].id,
			upgrades = {},
			cleaned = 0,
			settled = false,
		}
	end

	local function statsOf(player: Player)
		local run, profile = runs[player], DataService.Get(player)
		if not run or not profile then
			return nil
		end
		return Config.Stats(run, profile.workshop)
	end

	local function sendState(player: Player)
		local run, profile = runs[player], DataService.Get(player)
		if not run or not profile then
			return
		end
		Remotes.StateUpdate:FireClient(player, {
			coins = run.coins,
			owned = run.owned,
			equipped = run.equipped,
			upgrades = run.upgrades,
			gears = profile.gears,
			stats = Config.Stats(run, profile.workshop),
		})
		local ls = player:FindFirstChild("leaderstats")
		if ls then
			ls.Coins.Value = run.coins
			ls.Cleaned.Value = run.cleaned
		end
	end

	local function makeTool(def, stats): Tool
		local tool = Instance.new("Tool")
		tool.Name = def.name
		tool.CanBeDropped = false
		tool.ToolTip = string.format("Power %s · Reach %d", Config.FormatNumber(stats.power), stats.range)
		tool:SetAttribute("CleaningTool", def.id)
		tool:SetAttribute("Range", stats.range)
		tool:SetAttribute("Cooldown", stats.cooldown)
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

	-- small glowing drones circling above your shoulders
	local function updateDrones(player: Player)
		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart")
		local stats = statsOf(player)
		if not root or not stats then
			return
		end
		local folder = character:FindFirstChild("Drones")
		if not folder then
			folder = Instance.new("Folder")
			folder.Name = "Drones"
			folder.Parent = character
		end
		local have = #folder:GetChildren()
		for i = have + 1, stats.drones do
			local d = Instance.new("Part")
			d.Name = "Drone"
			d.Shape = Enum.PartType.Ball
			d.Size = Vector3.new(1.2, 1.2, 1.2)
			d.Color = Color3.fromRGB(80, 240, 255)
			d.Material = Enum.Material.Neon
			d.CanCollide = false
			d.CanQuery = false
			d.Massless = true
			local a = (i - 1) / 8 * math.pi * 2
			d.CFrame = root.CFrame * CFrame.new(math.cos(a) * 3, 3 + (i % 2) * 0.8, math.sin(a) * 3)
			local w = Instance.new("WeldConstraint")
			w.Part0 = root
			w.Part1 = d
			w.Parent = d
			d.Parent = folder
		end
	end

	local function giveTool(player: Player, autoEquip: boolean)
		local run = runs[player]
		local stats = statsOf(player)
		if not run or not stats then
			return
		end
		local def = Config.GetTool(run.equipped) or Config.Tools[1]
		local wasHolding = false
		for _, c in { player:FindFirstChild("Backpack"), player.Character } do
			if c then
				for _, t in c:GetChildren() do
					if t:IsA("Tool") and t:GetAttribute("CleaningTool") then
						wasHolding = wasHolding or t.Parent == player.Character
						t:Destroy()
					end
				end
			end
		end
		local tool = makeTool(def, stats)
		tool.Parent = player:FindFirstChild("Backpack")
		local hum = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
		if (autoEquip or wasHolding) and hum then
			hum:EquipTool(tool)
		end
		if hum then
			hum.WalkSpeed = stats.walkSpeed
		end
		updateDrones(player)
	end

	local function onCharacter(player: Player, character: Model)
		character:WaitForChild("HumanoidRootPart", 10)
		task.wait(0.2)
		giveTool(player, true)
	end

	-- gears for this world: for playing, for your own cleaning, and for the win
	local function settle(player: Player, won: boolean)
		local run, profile = runs[player], DataService.Get(player)
		if not run or not profile or run.settled then
			return 0
		end
		run.settled = true
		local gears = Config.GearsForPlaying + math.floor(run.cleaned / Config.PatchesPerGear)
		if won then
			gears += Config.GearsForWin
			profile.wins += 1
		end
		profile.gears += gears
		profile.runs += 1
		profile.cleaned += run.cleaned
		task.spawn(DataService.Save, player)
		return gears
	end

	local function onPlayerAdded(player: Player)
		local profile = DataService.Load(player)
		if not teamSize then
			local join = player:GetJoinData()
			local td = join and join.TeleportData
			teamSize = math.clamp(if type(td) == "table" and type(td.team) == "number" then td.team else #Players:GetPlayers(), 1, 4)
			hpMult = 1 + Config.TeamHPPerExtraPlayer * (teamSize - 1)
			resetDirt()
			barDirty = true
		end
		runs[player] = newRun(profile)

		local ls = Instance.new("Folder")
		ls.Name = "leaderstats"
		for _, name in { "Coins", "Cleaned" } do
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
		sendBar(player)
		Remotes.Notify:FireClient(player, "Wake the giant: hold click on the dirt! Ride the yellow lifts to reach the top.", "info")
	end

	Players.PlayerAdded:Connect(onPlayerAdded)
	for _, p in Players:GetPlayers() do
		task.spawn(onPlayerAdded, p)
	end
	Players.PlayerRemoving:Connect(function(player)
		settle(player, false)
		DataService.Release(player)
		runs[player] = nil
		lastHit[player] = nil
	end)
	DataService.StartAutosave(Config.AutosaveSeconds)

	------------------------------------------------------------------------
	-- Lifts: hold up / down while standing on the platform
	------------------------------------------------------------------------
	Remotes.LiftControl.OnServerEvent:Connect(function(player: Player, id: any, dir: any)
		local lift = type(id) == "string" and map.lifts[id]
		local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
		if not lift or not root or (dir ~= -1 and dir ~= 0 and dir ~= 1) then
			return
		end
		local platform = lift.platform
		local rel = platform.CFrame:PointToObjectSpace(root.Position)
		if math.abs(rel.X) > platform.Size.X / 2 + 3 or math.abs(rel.Z) > platform.Size.Z / 2 + 3 or rel.Y < -2 or rel.Y > 10 then
			return
		end
		local prism = lift.prism
		if dir == 1 then
			prism.TargetPosition = lift.height
		elseif dir == -1 then
			prism.TargetPosition = 0
		else
			prism.TargetPosition = math.clamp(prism.CurrentPosition, 0, lift.height)
		end
	end)

	------------------------------------------------------------------------
	-- Scrubbing (by hand or by drone)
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

	local startBoss -- defined below

	local function lightUp(color: Color3)
		for _, eye in map.eyes do
			eye.Color = color
		end
		if map.core then
			map.core.Color = color
		end
		if map.antennaBall then
			map.antennaBall.Color = color
		end
	end

	local function awaken()
		phase = "Awaken"
		barDirty = true
		lightUp(Color3.fromRGB(80, 240, 255))
		if map.core then
			local light = Instance.new("PointLight")
			light.Color = Color3.fromRGB(80, 240, 255)
			light.Range = 40
			light.Brightness = 4
			light.Parent = map.core
		end
		if map.antennaBall then
			local burst = Instance.new("ParticleEmitter")
			burst.Texture = "rbxasset://textures/particles/sparkles_main.dds"
			burst.Color = ColorSequence.new(Color3.fromRGB(255, 230, 80), Color3.fromRGB(80, 240, 255))
			burst.Speed = NumberRange.new(30, 60)
			burst.SpreadAngle = Vector2.new(180, 180)
			burst.Lifetime = NumberRange.new(1.5, 3)
			burst.Size = NumberSequence.new(2, 0)
			burst.Rate = 0
			burst.Parent = map.antennaBall
			burst:Emit(250)
			task.delay(5, function()
				burst:Destroy()
			end)
		end
		notifyAll("THE GIANT IS CLEAN! Its eyes light up...", "big")
		for _, player in Players:GetPlayers() do
			local run, stats = runs[player], statsOf(player)
			if run and stats then
				local bonus = math.floor(Config.CleanBonusPerLevel * stats.coinMult * teamSize)
				run.coins += bonus
				sendState(player)
				Remotes.Reward:FireClient(player, bonus, nil)
			end
		end
		task.wait(4)
		notifyAll("Something is coming... spend your coins on upgrades, NOW!", "bad")
		task.wait(Config.CleanCelebrationSeconds - 4)
		startBoss()
	end

	local function scrub(player: Player, target: BasePart, power: number): number
		local run, stats = runs[player], statsOf(player)
		if not run or not stats then
			return 0
		end
		if target.Parent == map.dirtFolder then
			local hp = target:GetAttribute("HP") or 0
			if hp <= 0 then
				return 0
			end
			hp = math.max(0, hp - power)
			target:SetAttribute("HP", hp)
			local maxHp = target:GetAttribute("MaxHP") or 1
			if hp > 0 then
				target.Transparency = 0.65 * (1 - hp / maxHp)
				return 0
			end
			target.Transparency = 1
			target.CanCollide = false
			target.CanQuery = false
			local reward = math.floor((target:GetAttribute("Value") or 1) * stats.coinMult)
			run.coins += reward
			run.cleaned += 1
			cleanedCount += 1
			barDirty = true
			if cleanedCount >= total and phase == "Clean" then
				task.spawn(awaken)
			end
			return reward
		elseif boss and phase == "Boss" and target:IsDescendantOf(boss.model) and target.Name == "WeakSpot" then
			bossHP = math.max(0, bossHP - power)
			local reward = math.max(1, math.floor(power * Config.BossSpotCoinShare * stats.coinMult))
			run.coins += reward
			return reward
		end
		return 0
	end

	Remotes.CleanRequest.OnServerEvent:Connect(function(player: Player, target: any)
		if phase ~= "Clean" and phase ~= "Boss" then
			return
		end
		if typeof(target) ~= "Instance" or not target:IsA("BasePart") then
			return
		end
		local run, stats = runs[player], statsOf(player)
		local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
		if not run or not stats or not root then
			return
		end
		local held = player.Character:FindFirstChildOfClass("Tool")
		if not held or held:GetAttribute("CleaningTool") ~= run.equipped then
			return
		end
		local now = os.clock()
		if now - (lastHit[player] or 0) < stats.cooldown * 0.75 then
			return
		end
		if distanceToPart(root.Position, target) > stats.range + 3 then
			return
		end
		lastHit[player] = now
		local power = stats.power
		local crit = math.random() < stats.crit
		if crit then
			power *= Config.CritMult
		end
		local reward = scrub(player, target, power)
		if reward > 0 or crit then
			sendState(player)
			Remotes.Reward:FireClient(player, reward, target.Position, crit)
		end
	end)

	-- drones: every few seconds each drone scrubs something for its owner
	task.spawn(function()
		while true do
			task.wait(Config.DroneInterval)
			if phase == "Clean" or phase == "Boss" then
				for _, player in Players:GetPlayers() do
					local stats = statsOf(player)
					if stats and stats.drones > 0 then
						local earned = 0
						for _ = 1, stats.drones do
							local target
							if phase == "Clean" then
								for _ = 1, 8 do
									local d = dirtParts[math.random(1, total)]
									if (d:GetAttribute("HP") or 0) > 0 then
										target = d
										break
									end
								end
							elseif boss then
								target = boss.spots[math.random(1, #boss.spots)]
							end
							if target then
								earned += scrub(player, target, stats.dronePower)
							end
						end
						if earned > 0 then
							sendState(player)
							Remotes.Reward:FireClient(player, earned, nil)
						end
					end
				end
			end
		end
	end)

	------------------------------------------------------------------------
	-- Shop and upgrades
	------------------------------------------------------------------------
	Remotes.BuyTool.OnServerEvent:Connect(function(player: Player, id: any)
		local run = runs[player]
		local def = type(id) == "string" and Config.GetTool(id)
		if not run or not def or run.owned[def.id] then
			return
		end
		if run.coins < def.price then
			Remotes.Notify:FireClient(player, "Not enough coins!", "bad")
			return
		end
		run.coins -= def.price
		run.owned[def.id] = true
		run.equipped = def.id
		sendState(player)
		giveTool(player, true)
		Remotes.Notify:FireClient(player, "You bought " .. def.name .. "!", "good")
	end)

	Remotes.EquipTool.OnServerEvent:Connect(function(player: Player, id: any)
		local run = runs[player]
		if not run or type(id) ~= "string" or not run.owned[id] or not Config.GetTool(id) then
			return
		end
		run.equipped = id
		sendState(player)
		giveTool(player, true)
	end)

	Remotes.BuyUpgrade.OnServerEvent:Connect(function(player: Player, id: any)
		local run = runs[player]
		local def = type(id) == "string" and Config.GetUpgrade(id)
		if not run or not def then
			return
		end
		local level = run.upgrades[def.id] or 0
		if level >= def.max then
			return
		end
		local cost = Config.UpgradeCost(def, level)
		if run.coins < cost then
			Remotes.Notify:FireClient(player, "Not enough coins!", "bad")
			return
		end
		run.coins -= cost
		run.upgrades[def.id] = level + 1
		sendState(player)
		giveTool(player, false)
		Remotes.Notify:FireClient(player, string.format("%s level %d!", def.name, level + 1), "good")
	end)

	------------------------------------------------------------------------
	-- The Hunter
	------------------------------------------------------------------------
	local function finish(won: boolean)
		if phase == "End" then
			return
		end
		phase = "End"
		endText = if won then "VICTORY! THE HUNTER IS DOWN" else "THE HUNTER ESCAPED..."
		barDirty = true
		if won then
			notifyAll("VICTORY! Your giant smashed the Hunter!", "big")
			if boss then
				boss.eye.Color = Color3.fromRGB(40, 40, 40)
				for _, p in boss.model:GetDescendants() do
					if p:IsA("BasePart") then
						p.Anchored = false -- it falls apart
					end
				end
			end
		else
			notifyAll("Out of time! The Hunter got away.", "bad")
		end
		for _, player in Players:GetPlayers() do
			local gears = settle(player, won)
			if gears > 0 then
				Remotes.Notify:FireClient(player, string.format("+%d gears! Spend them in the lobby workshop", gears), "good")
				sendState(player)
			end
		end
		for t = Config.ReturnToLobbySeconds, 1, -1 do
			if t % 5 == 0 or t <= 3 then
				notifyAll(string.format("Back to the lobby in %d...", t), "info")
			end
			task.wait(1)
		end
		local list = Players:GetPlayers()
		if #list > 0 then
			local ok, err = pcall(function()
				TeleportService:TeleportAsync(game.PlaceId, list)
			end)
			if not ok then
				warn("[World] teleport back failed:", err)
				notifyAll("Could not reach the lobby. Leave and join again.", "bad")
			end
		end
	end

	local function shockwave(center: Vector3)
		local ring = Instance.new("Part")
		ring.Name = "Shockwave"
		ring.Anchored = true
		ring.CanCollide = false
		ring.CanQuery = false
		ring.Shape = Enum.PartType.Cylinder
		ring.Material = Enum.Material.Neon
		ring.Color = Color3.fromRGB(255, 50, 50)
		ring.Transparency = 0.35
		ring.Parent = Workspace
		local hit: { [Player]: boolean } = {}
		local maxR = 150
		local t0 = os.clock()
		local duration = 2.6
		while os.clock() - t0 < duration and phase == "Boss" do
			local r = 4 + (maxR - 4) * (os.clock() - t0) / duration
			ring.Size = Vector3.new(1, r * 2, r * 2)
			ring.CFrame = CFrame.new(center.X, 0.6, center.Z) * CFrame.Angles(0, 0, math.rad(90))
			for _, player in Players:GetPlayers() do
				local character = player.Character
				local root = character and character:FindFirstChild("HumanoidRootPart")
				local hum = character and character:FindFirstChildOfClass("Humanoid")
				if root and hum and not hit[player] then
					local flat = Vector3.new(root.Position.X - center.X, 0, root.Position.Z - center.Z).Magnitude
					if math.abs(flat - r) < 4 and root.Position.Y < 5.5 then
						hit[player] = true
						hum:TakeDamage(Config.ShockDamage)
						Remotes.Notify:FireClient(player, "Ouch! JUMP over the red wave!", "bad")
					end
				end
			end
			task.wait(0.05)
		end
		ring:Destroy()
	end

	local function laser(from: BasePart, to: BasePart, color: Color3, seconds: number)
		local a0 = Instance.new("Attachment")
		a0.Parent = from
		local a1 = Instance.new("Attachment")
		a1.Parent = to
		local beam = Instance.new("Beam")
		beam.Attachment0 = a0
		beam.Attachment1 = a1
		beam.Width0 = 3
		beam.Width1 = 3
		beam.LightEmission = 1
		beam.FaceCamera = true
		beam.Color = ColorSequence.new(color)
		beam.Parent = from
		task.delay(seconds, function()
			beam:Destroy()
			a0:Destroy()
			a1:Destroy()
		end)
	end

	startBoss = function()
		if phase ~= "Awaken" then
			return
		end
		boss = BossBuilder.Build()
		local finalPos = CFrame.new(0, 0, -95)
		local startPos = CFrame.new(0, 0, -280)
		boss.model:PivotTo(startPos)
		boss.model.Parent = Workspace
		bossMax = math.floor(Config.BossBaseHP * hpMult)
		bossHP = bossMax
		notifyAll("THE HUNTER IS HERE! Scrub its RED weak spots, jump over the red waves!", "big")
		phase = "Boss"
		bossDeadline = os.clock() + Config.BossTimeLimit + Config.BossWalkInSeconds

		-- walk in
		local steps = Config.BossWalkInSeconds * 20
		for i = 1, steps do
			local a = i / steps
			local bob = math.abs(math.sin(a * math.pi * 6)) * 2
			boss.model:PivotTo(startPos:Lerp(finalPos, a) * CFrame.new(0, bob, 0))
			task.wait(0.05)
		end
		boss.model:PivotTo(finalPos)

		local nextShock = os.clock() + 3
		local nextLaser = os.clock() + 2
		local eyeL = map.eyes[1]
		while phase == "Boss" do
			local now = os.clock()
			if bossHP <= 0 then
				finish(true)
				break
			end
			if now >= bossDeadline then
				finish(false)
				break
			end
			if now >= nextShock then
				nextShock = now + Config.BossShockEvery
				laser(boss.eye, boss.spots[1], Color3.fromRGB(255, 40, 40), 0.3)
				task.spawn(shockwave, finalPos.Position)
			end
			if now >= nextLaser and eyeL then
				nextLaser = now + Config.GiantAttackEvery
				local dmg = Config.GiantBaseDamage
				for _, player in Players:GetPlayers() do
					local stats = statsOf(player)
					if stats then
						dmg += Config.GiantPowerShare * stats.power
					end
				end
				dmg = math.floor(dmg)
				laser(eyeL, boss.eye, Color3.fromRGB(80, 240, 255), 0.6)
				bossHP = math.max(0, bossHP - dmg)
				notifyAll(string.format("Your giant fires its eye laser: -%s HP!", Config.FormatNumber(dmg)), "good")
			end
			task.wait(0.1)
		end
	end
end

return WorldServer
