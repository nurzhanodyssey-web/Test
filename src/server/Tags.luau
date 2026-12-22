--!nonstrict
-- "Lv 12 · Name" tag above every player and the leaderstats list.
local Tags = {}

local function levelColor(level: number): Color3
	if level >= 50 then
		return Color3.fromRGB(255, 90, 200)
	elseif level >= 30 then
		return Color3.fromRGB(255, 170, 40)
	elseif level >= 20 then
		return Color3.fromRGB(180, 120, 255)
	elseif level >= 10 then
		return Color3.fromRGB(80, 200, 255)
	end
	return Color3.fromRGB(190, 200, 214)
end

local function tag(character: Model, player: Player, level: number)
	local head = character:FindFirstChild("Head")
	if not head then
		return
	end
	local old = head:FindFirstChild("LevelTag")
	if old then
		old:Destroy()
	end
	local g = Instance.new("BillboardGui")
	g.Name = "LevelTag"
	g.Size = UDim2.fromScale(5, 1.5)
	g.StudsOffset = Vector3.new(0, 2.4, 0)
	g.LightInfluence = 0
	g.MaxDistance = 90
	g.PlayerToHideFrom = player
	local badge = Instance.new("TextLabel")
	badge.BackgroundColor3 = levelColor(level)
	badge.Size = UDim2.fromScale(0.36, 0.46)
	badge.AnchorPoint = Vector2.new(0.5, 0)
	badge.Position = UDim2.fromScale(0.5, 0)
	badge.Font = Enum.Font.GothamBlack
	badge.TextScaled = true
	badge.TextColor3 = Color3.fromRGB(16, 18, 26)
	badge.Text = "LV " .. level
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0.4, 0)
	corner.Parent = badge
	badge.Parent = g
	local name = Instance.new("TextLabel")
	name.BackgroundTransparency = 1
	name.Size = UDim2.fromScale(1, 0.5)
	name.Position = UDim2.fromScale(0, 0.5)
	name.Font = Enum.Font.FredokaOne
	name.TextScaled = true
	local vip = player:GetAttribute("Pass_VIP")
	name.TextColor3 = if vip then Color3.fromRGB(255, 214, 90) else Color3.new(1, 1, 1)
	name.TextStrokeTransparency = 0.4
	name.Text = if vip then "👑 " .. player.DisplayName else player.DisplayName
	name.Parent = g
	g.Adornee = head
	g.Parent = head
end

function Tags.Update(player: Player, level: number)
	local ls = player:FindFirstChild("leaderstats")
	if ls and ls:FindFirstChild("Level") then
		ls.Level.Value = level
	end
	if player.Character then
		tag(player.Character, player, level)
	end
end

-- stats: { Name = value } shown in the player list, Level is always there
function Tags.Setup(player: Player, level: number, stats)
	local ls = Instance.new("Folder")
	ls.Name = "leaderstats"
	local function value(name: string, v: number)
		local i = Instance.new("IntValue")
		i.Name = name
		i.Value = v
		i.Parent = ls
	end
	value("Level", level)
	for _, s in stats do
		value(s[1], s[2])
	end
	ls.Parent = player
end

function Tags.SetStat(player: Player, name: string, v: number)
	local ls = player:FindFirstChild("leaderstats")
	local i = ls and ls:FindFirstChild(name)
	if i then
		i.Value = math.floor(math.min(v, 2 ^ 53))
	end
end

function Tags.OnCharacter(player: Player, character: Model, level: number)
	local hum = character:WaitForChild("Humanoid", 10)
	if hum then
		hum.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
	end
	character:WaitForChild("Head", 10)
	tag(character, player, level)
end

return Tags
