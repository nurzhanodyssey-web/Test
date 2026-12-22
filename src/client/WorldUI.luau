--!nonstrict
-- Interface inside a world: zone card, chase tracker, fight bars, tool bar, shop, lift buttons,
-- combo, end screen. It only draws and reports clicks; WorldClient decides what they do.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Config = require(Shared.Config)
local Net = require(Shared.Net)
local Products = require(Shared.Products)
local L = require(Shared.WorldLayout)
local Controls = require(script.Parent.Controls)
local Hud = require(script.Parent.Hud)
local Sounds = require(script.Parent.Sounds)
local StoreClient = require(script.Parent.StoreClient)
local UI = require(script.Parent.UIKit)
local Windows = require(script.Parent.Windows)

local WorldUI = {}

local New, C = UI.New, UI.C
local rgb = Color3.fromRGB
local me = Players.LocalPlayer
local CENTER = Enum.TextXAlignment.Center
local RIGHT = Enum.TextXAlignment.Right
local GREY = rgb(74, 86, 112)

local root
local run = nil -- the last RunUpdate

local function attr(name: string)
	return ReplicatedStorage:GetAttribute(name)
end
local function timeLeft(): number
	local e = attr("PhaseEnd") or 0
	return if e > 0 then math.max(0, e - Workspace:GetServerTimeNow()) else 0
end
local function shop(action: string, id: string)
	Net.Get("Shop"):FireServer(action, id)
end
-- a button that works while it is held (touch and mouse)
-- holder = the frame that gets hidden together with the button (the button itself by default)
local function hold(button: GuiButton, onChange, holder: GuiObject?)
	local down, finger = false, nil
	local function set(value: boolean)
		if down ~= value then
			down = value
			onChange(value)
		end
	end
	button.InputBegan:Connect(function(input)
		if input.UserInputType == Enum.UserInputType.MouseButton1 or input.UserInputType == Enum.UserInputType.Touch then
			finger = input
			set(true)
		end
	end)
	-- a finger may slide off the button and go on holding (then its state is "Change"); the mouse may not
	button.InputEnded:Connect(function(input)
		local lifted = input.UserInputType == Enum.UserInputType.Touch and input.UserInputState ~= Enum.UserInputState.Change
		if input.UserInputType == Enum.UserInputType.MouseButton1 or lifted then
			set(false)
		end
	end)
	UserInputService.InputEnded:Connect(function(input)
		if input == finger then
			set(false)
		end
	end)
	button.MouseLeave:Connect(function()
		if not UI.Touch then
			set(false)
		end
	end)
	-- hidden while pressed: counts as released
	local shown = holder or button
	shown:GetPropertyChangedSignal("Visible"):Connect(function()
		if not shown.Visible then
			set(false)
		end
	end)
end

------------------------------------------------------------------------
-- Top of the screen: one card per phase
------------------------------------------------------------------------
local top = {}

local function buildZoneCard()
	local f = UI.Panel(root, { Name = "ZoneCard", AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 8), Size = UDim2.fromOffset(470, 80), BackgroundTransparency = 0.18, Visible = false }, C.cyan)
	local icon = UI.Label(f, "", { Position = UDim2.fromOffset(12, 6), Size = UDim2.fromOffset(34, 32), TextSize = 24, TextXAlignment = CENTER })
	local name = UI.Label(f, "", { Position = UDim2.fromOffset(52, 5), Size = UDim2.fromOffset(280, 20), Font = UI.TITLE, TextSize = 17 })
	local count = UI.Label(f, "", { Position = UDim2.fromOffset(52, 24), Size = UDim2.fromOffset(280, 14), TextSize = 12, TextColor3 = C.dim })
	local percent = UI.Label(f, "", { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -14, 0, 6), Size = UDim2.fromOffset(150, 30), Font = UI.BLACK, TextSize = 27, TextXAlignment = RIGHT })
	local bar = UI.Bar(f, C.cyan, { Position = UDim2.fromOffset(14, 43), Size = UDim2.new(1, -28, 0, 12) })
	local pips = {}
	local n = #Config.Zones
	local w = (470 - 28 - (n - 1) * 5) / n
	for i = 1, n do
		pips[i] = New("Frame", { Position = UDim2.fromOffset(14 + (i - 1) * (w + 5), 64), Size = UDim2.fromOffset(w, 5), BackgroundColor3 = C.ink, Parent = f }, { UI.Corner(1, true) })
	end
	top.zone = f
	return function()
		local zone = attr("Zone") or 1
		local state = attr("ZoneState")
		local progress = attr("ZoneProgress") or 0
		local def = Config.Zones[zone]
		icon.Text = def.icon
		name.Text = string.upper(def.name)
		local color = if state == "repair" then C.orange elseif state == "done" then C.green else C.cyan
		if state == "repair" then
			count.Text = "CLEAN!  NOW REPAIR IT"
			percent.Text = "REPAIR"
		elseif state == "done" then
			count.Text = def.repaired
			percent.Text = "DONE"
		else
			count.Text = string.format("ZONE %d OF %d", zone, n)
			-- never shows 100% while something is left
			percent.Text = string.format("%.1f%%", math.min(99.9, math.floor(progress * 1000) / 10))
		end
		count.TextColor3 = if state == "dirty" then C.dim else color
		percent.TextColor3 = color
		bar.Color(color)
		bar.Set(progress)
		local done = attr("ZonesDone") or 0
		for i, p in pips do
			p.BackgroundColor3 = if i <= done then C.green elseif i == zone then color:Lerp(C.ink, 0.35 + 0.3 * math.sin(os.clock() * 4)) else rgb(44, 54, 78)
		end
	end
end

local function buildChase()
	local f = UI.Panel(root, { Name = "Chase", AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 8), Size = UDim2.fromOffset(560, 76), BackgroundTransparency = 0.18, Visible = false }, C.red)
	UI.Label(f, "RUN TO THE SAFE ZONE!", { Position = UDim2.fromOffset(16, 8), Size = UDim2.fromOffset(360, 20), Font = UI.TITLE, TextSize = 16, TextColor3 = C.red })
	local gap = UI.Label(f, "", { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -16, 0, 8), Size = UDim2.fromOffset(190, 20), TextSize = 14, TextXAlignment = RIGHT })
	local track = New("Frame", { Position = UDim2.fromOffset(28, 52), Size = UDim2.new(1, -76, 0, 4), BackgroundColor3 = rgb(60, 72, 98), Parent = f }, { UI.Corner(1, true) })
	local danger = New("Frame", { Size = UDim2.fromScale(0, 1), BackgroundColor3 = C.red, Parent = track }, { UI.Corner(1, true) })
	local function mark(icon: string, color: Color3, size: number)
		local m = New(
			"Frame",
			{ AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0, 0.5), Size = UDim2.fromOffset(size, size), BackgroundColor3 = color:Lerp(C.ink, 0.6), Parent = track },
			{ UI.Corner(1, true), UI.Stroke(color, 1.6, 0) }
		)
		UI.Label(m, icon, { Size = UDim2.fromScale(1, 1), TextSize = math.floor(size * 0.56), TextXAlignment = CENTER })
		return m
	end
	local gate = mark("🛡️", C.cyan, 30)
	gate.Position = UDim2.new(1, 12, 0.5, 0)
	local hunter = mark("👹", C.red, 32)
	local faces = {}
	local from, to = L.HunterStartZ, L.GateZ
	local function share(z: number): number
		return math.clamp((from - z) / (from - to), 0, 1)
	end
	top.chase = f
	return function()
		local world = Workspace:FindFirstChild("World")
		local model = world and world:FindFirstChild("Hunter")
		local hz = if model then model:GetAttribute("HZ") else from
		local h = share(hz)
		hunter.Position = UDim2.fromScale(h, 0.5)
		danger.Size = UDim2.fromScale(h, 1)
		for _, player in Players:GetPlayers() do
			local m = faces[player]
			if not m then
				m = mark("🏃", if player == me then C.cyan else C.steel, 24)
				m.ZIndex = if player == me then 3 else 2
				faces[player] = m
			end
			local r = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
			if r then
				local z = (r :: BasePart).Position.Z
				m.Position = UDim2.fromScale(share(z), 0.5)
				if player == me then
					local d = hz - z
					gap.Text = if z <= to then "YOU ARE SAFE!" elseif d < 26 then "IT IS RIGHT BEHIND YOU!" else string.format("%d m to the gate", math.max(0, math.floor(z - to)))
					gap.TextColor3 = if z <= to then C.green elseif d < 26 then C.red else C.text
				end
			end
		end
		for player, m in faces do
			if player.Parent ~= Players then
				faces[player] = nil
				m:Destroy()
			end
		end
	end
end

-- a simple card with one big line and one small line
local function buildInfo()
	local f = UI.Panel(root, { Name = "Info", AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 8), Size = UDim2.fromOffset(470, 74), BackgroundTransparency = 0.18, Visible = false }, C.gold)
	local big = UI.Label(f, "", { Position = UDim2.fromOffset(0, 10), Size = UDim2.new(1, 0, 0, 30), Font = UI.TITLE, TextSize = 22, TextXAlignment = CENTER, TextColor3 = C.gold })
	local small = UI.Label(f, "", { Position = UDim2.fromOffset(0, 43), Size = UDim2.new(1, 0, 0, 18), TextSize = 14, TextXAlignment = CENTER, TextColor3 = C.dim })
	top.info = f
	return function(phase: string)
		if phase == "Gather" then
			big.Text = string.format("WAITING FOR THE TEAM  %d / %d", attr("TeamHave") or 0, attr("TeamNeed") or 1)
			small.Text = Config.Difficulty(attr("Difficulty")).name .. "  ·  get ready to run"
		elseif phase == "Prep" then
			big.Text = string.format("THE HUNTER IS HERE IN %d", math.ceil(timeLeft()))
			small.Text = "Spend your coins: make the giant stronger!"
		end
	end
end

local function buildFight()
	local f = New("Frame", { Name = "Fight", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 8), Size = UDim2.fromOffset(700, 66), Visible = false, Parent = root })
	local function side(x: number, name: string, color: Color3, right: boolean)
		local p = UI.Panel(f, { Position = UDim2.fromOffset(x, 0), Size = UDim2.fromOffset(300, 58), BackgroundTransparency = 0.18 }, color)
		local align = if right then RIGHT else Enum.TextXAlignment.Left
		UI.Label(p, name, { Position = UDim2.fromOffset(14, 6), Size = UDim2.new(1, -28, 0, 20), Font = UI.TITLE, TextSize = 15, TextColor3 = color, TextXAlignment = align })
		local hp = UI.Label(p, "", { Position = UDim2.fromOffset(14, 6), Size = UDim2.new(1, -28, 0, 20), TextSize = 13, TextXAlignment = if right then Enum.TextXAlignment.Left else RIGHT })
		local bar = UI.Bar(p, color, { Position = UDim2.fromOffset(12, 32), Size = UDim2.new(1, -24, 0, 14) })
		return p, bar, hp
	end
	local giantPanel, giantBar, giantHP = side(0, "TITAN-01", C.cyan, false)
	local _, bossBar, bossHP = side(400, "HUNTER", C.red, true)
	local clock = UI.Panel(f, { Position = UDim2.fromOffset(308, 4), Size = UDim2.fromOffset(84, 50), BackgroundTransparency = 0.1 }, C.gold)
	local time = UI.Label(clock, "", { Size = UDim2.fromScale(1, 1), Font = UI.BLACK, TextSize = 24, TextXAlignment = CENTER })
	local shields = {}
	for i = 1, 3 do
		shields[i] = UI.Label(giantPanel, "🛡️", { Position = UDim2.fromOffset(14 + (i - 1) * 24, 60), Size = UDim2.fromOffset(22, 22), TextSize = 17, Visible = false })
	end
	top.fight = f
	return function()
		local g, gm = attr("GiantHP") or 0, attr("GiantMaxHP") or 1
		giantBar.Set(g / gm)
		giantBar.Color(if g / gm < 0.3 then C.orange else C.cyan)
		giantHP.Text = string.format("%d / %d", math.ceil(g), gm)
		local b, bm = attr("BossHP") or 0, attr("BossMaxHP") or 1
		bossBar.Set(b / bm)
		bossHP.Text = string.format("%s  ·  %d%%", Config.FormatNumber(b), math.ceil(b / bm * 100))
		local t = timeLeft()
		time.Text = Config.FormatTime(t)
		time.TextColor3 = if t < 30 then C.red else C.text
		for i, s in shields do
			s.Visible = i <= (attr("GiantShield") or 0)
		end
	end
end

local updaters = {}
local function buildTop()
	updaters.zone = buildZoneCard()
	updaters.chase = buildChase()
	updaters.info = buildInfo()
	updaters.fight = buildFight()
	-- one line of advice under the card
	local strip = New(
		"Frame",
		{ Name = "Hint", AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 94), Size = UDim2.fromOffset(600, 26), BackgroundColor3 = C.ink, BackgroundTransparency = 0.25, Visible = false, Parent = root },
		{
			UI.Gradient(Color3.new(1, 1, 1), Color3.new(1, 1, 1), 0, UI.FadeSides),
		}
	)
	top.hint = strip
	top.hintText = UI.Label(strip, "", { Size = UDim2.fromScale(1, 1), TextSize = 15, TextXAlignment = CENTER })
end
function WorldUI.Hint(text: string?, color: Color3?)
	top.hint.Visible = text ~= nil and text ~= ""
	if text then
		top.hintText.Text = text
		top.hintText.TextColor3 = color or C.text
	end
end

local CARD = { Gather = "info", Chase = "chase", Clean = "zone", Prep = "info", Boss = "fight" }
local SHOP_OPEN = { Clean = true, Prep = true, Boss = true }
local shopState = { tab = "Upgrades", rows = { Tools = {}, Upgrades = {}, Giant = {} } }
local clean = nil -- the CLEAN button of phones
local function updateTop()
	local phase = attr("Phase")
	local name = CARD[phase]
	local offer = SHOP_OPEN[phase] == true and not shopState.panel.Visible
	if shopState.button.Visible ~= offer then
		shopState.button.Visible = offer
	end
	local tools = SHOP_OPEN[phase] == true
	if WorldUI.toolbar.Visible ~= tools then
		WorldUI.toolbar.Visible = tools
		WorldUI.toolInfo.Visible = tools
	end
	if clean then
		local scrub = (phase == "Clean" or phase == "Boss") and not shopState.panel.Visible
		if clean.Visible ~= scrub then
			clean.Visible = scrub
		end
	end
	for _, k in { "zone", "chase", "info", "fight" } do
		if top[k].Visible ~= (k == name) then
			top[k].Visible = k == name
		end
	end
	if name then
		updaters[name](phase)
	end
end

------------------------------------------------------------------------
-- Tool bar
------------------------------------------------------------------------
local slots = {}
local SLOT = 60
local function buildToolbar()
	local n = #Config.Tools
	local bar = New("Frame", { Name = "Toolbar", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -12), Size = UDim2.fromOffset(n * (SLOT + 6) - 6, SLOT), Parent = root })
	WorldUI.toolbar = bar
	for i, def in Config.Tools do
		local color = rgb(def.color[1], def.color[2], def.color[3])
		local b = New(
			"TextButton",
			{ Name = def.id, AutoButtonColor = false, Text = "", BackgroundColor3 = C.glass, BackgroundTransparency = 0.12, Position = UDim2.fromOffset((i - 1) * (SLOT + 6), 0), Size = UDim2.fromOffset(SLOT, SLOT), Parent = bar },
			{ UI.Corner(9), UI.Stroke(C.line, 1.2, 0.55) }
		)
		local icon = UI.ToolIcon(b, def.id, UDim2.new(1, -8, 1, -14), { Position = UDim2.fromOffset(4, 2) })
		UI.Label(b, tostring(i), { Position = UDim2.fromOffset(6, 2), Size = UDim2.fromOffset(14, 14), TextSize = 11, TextColor3 = C.dim, Visible = not UI.Touch })
		local price = UI.Label(b, Config.FormatNumber(def.price), { AnchorPoint = Vector2.new(0, 1), Position = UDim2.new(0, 0, 1, -2), Size = UDim2.new(1, 0, 0, 14), Font = UI.BLACK, TextSize = 12, TextXAlignment = CENTER })
		UI.Stroke(C.ink, 1.4, 0.2, true).Parent = price
		local lock = UI.Lock(b, 18, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -4, 0, 4) }, C.dim)
		local shine = New("Frame", { Size = UDim2.new(1, -12, 0, 3), AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.fromScale(0.5, 1), BackgroundColor3 = color, Visible = false, Parent = b }, { UI.Corner(2) })
		b.Activated:Connect(function()
			WorldUI.PickTool(i)
		end)
		slots[i] = { button = b, stroke = b.UIStroke, icon = icon, price = price, lock = lock, shine = shine, color = color }
	end
	local info = UI.Label(root, "", { Name = "ToolInfo", AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -76), Size = UDim2.fromOffset(520, 18), TextSize = 13, TextColor3 = C.dim, TextXAlignment = CENTER })
	UI.Stroke(C.ink, 1.2, 0.35, true).Parent = info
	WorldUI.toolInfo = info
end

-- equip, or buy when it is not owned yet
function WorldUI.PickTool(i: number)
	local def = Config.Tools[i]
	if not def or not run then
		return
	end
	if run.owned[def.id] then
		if run.equipped ~= def.id then
			Sounds.Play("Click")
			shop("Equip", def.id)
		end
	elseif run.coins >= def.price then
		Sounds.Play("Buy")
		shop("BuyTool", def.id)
	else
		Hud.Toast(string.format("%s costs %s coins", def.name, Config.FormatNumber(def.price)), "bad")
	end
end
function WorldUI.CycleTool(step: number)
	if not run then
		return
	end
	local n = #Config.Tools
	local i = Config.ToolIndex(run.equipped)
	for _ = 1, n do
		i = (i - 1 + step) % n + 1
		if run.owned[Config.Tools[i].id] then
			WorldUI.PickTool(i)
			return
		end
	end
end

local function paintToolbar(coins: number)
	for i, def in Config.Tools do
		local s = slots[i]
		local owned = run.owned[def.id] == true
		local equipped = run.equipped == def.id
		local can = not owned and coins >= def.price
		s.lock.Visible = not owned and not can
		s.price.Visible = not owned
		s.price.TextColor3 = if can then C.green else C.dim
		s.icon.ImageTransparency = if owned or can then 0 else 0.55
		s.shine.Visible = equipped
		s.stroke.Color = if equipped then s.color elseif can then C.green else C.line
		s.stroke.Transparency = if equipped or can then 0 else 0.55
		s.stroke.Thickness = if equipped then 2.4 elseif can then 1.8 else 1.2
		s.button.BackgroundColor3 = if equipped then s.color:Lerp(C.ink, 0.72) else C.glass
		s.button.Position = UDim2.fromOffset((i - 1) * (SLOT + 6), if equipped then -5 else 0)
	end
end

------------------------------------------------------------------------
-- Shop
------------------------------------------------------------------------
local TABS = { { "Tools", "TOOLS", C.cyan }, { "Upgrades", "UPGRADES", C.green }, { "Giant", "GIANT", C.gold } }

local function buildShop()
	local button = UI.Button(root, {
		Name = "ShopButton",
		Text = if UI.Touch then "🛒  SHOP" else "🛒  SHOP  [B]",
		Color = C.green,
		TextSize = 16,
		AnchorPoint = Vector2.new(1, 0),
		Position = UDim2.new(1, -14, 0, 104),
		Size = UDim2.fromOffset(144, 44),
		OnClick = function()
			WorldUI.ToggleShop()
		end,
	})
	local badge = UI.Label(button, "", {
		Name = "Badge",
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromOffset(4, 6),
		Size = UDim2.fromOffset(24, 20),
		BackgroundTransparency = 0,
		BackgroundColor3 = C.red,
		Font = UI.BLACK,
		TextSize = 12,
		TextXAlignment = CENTER,
		Visible = false,
	})
	UI.Corner(1, true).Parent = badge
	local panel = UI.Panel(root, { Name = "Shop", AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -14, 0, 64), Size = UDim2.fromOffset(362, 424), BackgroundTransparency = 0.06, Visible = false, Active = true, ZIndex = 6 }, C.green)
	local tabButtons = {}
	for i, t in TABS do
		tabButtons[t[1]] = UI.Button(panel, {
			Name = "Tab" .. t[1],
			Text = t[2],
			Color = t[3],
			TextSize = 13,
			Position = UDim2.fromOffset(10 + (i - 1) * 101, 10),
			Size = UDim2.fromOffset(96, 32),
			OnClick = function()
				shopState.tab = t[1]
				WorldUI.Refresh()
			end,
		})
	end
	UI.Button(panel, {
		Name = "ShopClose",
		Text = "✕",
		Color = C.red,
		Ghost = true,
		TextSize = 15,
		AnchorPoint = Vector2.new(1, 0),
		Position = UDim2.new(1, -10, 0, 10),
		Size = UDim2.fromOffset(32, 32),
		OnClick = function()
			WorldUI.ToggleShop(false)
		end,
	})
	local note = UI.Label(panel, "", { Position = UDim2.fromOffset(12, 46), Size = UDim2.new(1, -24, 0, 18), TextSize = 12, TextColor3 = C.dim })
	local pages = {}
	for _, t in TABS do
		local s = UI.Scroll(panel, { Name = t[1], Position = UDim2.fromOffset(10, 68), Size = UDim2.new(1, -16, 1, -78), Visible = false })
		UI.List("y", 6).Parent = s
		pages[t[1]] = s
	end

	-- one row: picture, name, description, button with the price
	local function row(page: string, order: number, id: string, action: string, name: string, desc: string, color: Color3, picture)
		local f = New("Frame", { BackgroundColor3 = C.glass2, BackgroundTransparency = 0.25, Size = UDim2.new(1, -8, 0, 60), LayoutOrder = order, Parent = pages[page] }, { UI.Corner(8), UI.Stroke(C.line, 1, 0.65) })
		picture(f)
		local title = UI.Label(f, name, { Position = UDim2.fromOffset(62, 8), Size = UDim2.fromOffset(176, 18), TextSize = 15, Font = UI.BLACK, TextTruncate = Enum.TextTruncate.AtEnd })
		local text = UI.Label(f, desc, { Position = UDim2.fromOffset(62, 27), Size = UDim2.fromOffset(180, 28), TextSize = 11, TextColor3 = C.dim, Font = UI.TEXT, TextWrapped = true, TextYAlignment = Enum.TextYAlignment.Top })
		local buy = UI.Button(f, {
			Name = "Buy" .. id,
			Color = C.green,
			TextSize = 14,
			AnchorPoint = Vector2.new(1, 0.5),
			Position = UDim2.new(1, -8, 0.5, 0),
			Size = UDim2.fromOffset(86, 38),
			Sound = "Buy",
			OnClick = function()
				if action == "Tool" then
					WorldUI.PickTool(Config.ToolIndex(id))
				else
					shop(action, id)
				end
			end,
		})
		local r = { frame = f, title = title, text = text, buy = buy, stroke = f.UIStroke, color = color }
		shopState.rows[page][id] = r
		return r
	end
	local function tile(icon: string, color: Color3)
		return function(f: Instance)
			local t = New("Frame", { Position = UDim2.fromOffset(8, 8), Size = UDim2.fromOffset(44, 44), BackgroundColor3 = color:Lerp(C.ink, 0.74), Parent = f }, { UI.Corner(8), UI.Stroke(color, 1.1, 0.4) })
			UI.Label(t, icon, { Size = UDim2.fromScale(1, 1), TextSize = 23, TextXAlignment = CENTER })
		end
	end
	for i, def in Config.Tools do
		local color = rgb(def.color[1], def.color[2], def.color[3])
		row("Tools", i, def.id, "Tool", def.name, string.format("Power %s  ·  reach %d  ·  %.1f scrubs/s", tostring(def.power), def.range, 1 / def.cooldown), color, function(f)
			UI.ToolIcon(f, def.id, UDim2.fromOffset(50, 50), { Position = UDim2.fromOffset(6, 5) })
		end)
	end
	for i, def in Config.Upgrades do
		row("Upgrades", i, def.id, "Upgrade", def.name, def.desc, C.green, tile(def.icon, C.green))
	end
	for i, def in Config.GiantUpgrades do
		row("Giant", i, def.id, "Giant", def.name, def.desc, C.gold, tile(def.icon, C.gold))
	end
	shopState.button, shopState.badge, shopState.panel = button, badge, panel
	shopState.tabs, shopState.pages, shopState.note = tabButtons, pages, note
end

function WorldUI.ToggleShop(open: boolean?)
	local p = shopState.panel
	local value = if open == nil then not p.Visible else open
	if p.Visible == value or (value and not SHOP_OPEN[attr("Phase")]) then
		return
	end
	p.Visible = value
	Sounds.Play(if value then "Open" else "Click")
	WorldUI.Refresh()
end
function WorldUI.ShopOpen(): boolean
	return shopState.panel.Visible
end
function WorldUI.OpenShop(tab: string)
	shopState.tab = tab
	WorldUI.ToggleShop(true)
	WorldUI.Refresh()
end

local NOTES = {
	Tools = "Tools last until the end of this world.",
	Upgrades = "Upgrades last until the end of this world.",
	Giant = "Shared by the whole team. They decide the final fight!",
}
local function setBuy(r, text: string, color: Color3, active: boolean)
	if r.buy.Text ~= text then
		r.buy.Text = text
	end
	r.buy.Active = active
	UI.Paint(r.buy, color, if color == GREY then C.dim else C.ink)
end

-- repaints the shop and the tool bar from the last run state
function WorldUI.Refresh()
	if not run then
		return
	end
	local coins = run.coins
	paintToolbar(coins)
	local count = { Tools = 0, Upgrades = 0, Giant = 0 }
	for _, def in Config.Tools do
		if not run.owned[def.id] and coins >= def.price then
			count.Tools += 1
		end
	end
	local function levels(list, page: string, owned)
		for _, def in list do
			local level = owned[def.id] or 0
			local cost = Config.UpgradeCost(def, level)
			local can = level < def.max and coins >= cost
			if can then
				count[page] += 1
			end
			if shopState.panel.Visible and shopState.tab == page then
				local r = shopState.rows[page][def.id]
				r.title.Text = if level > 0 then string.format("%s  Lv %d", def.name, level) else def.name
				if level >= def.max then
					setBuy(r, "MAX", C.gold, false)
				else
					setBuy(r, Config.FormatNumber(cost), if can then C.green else GREY, true)
				end
				r.stroke.Color = if can then r.color else C.line
				r.stroke.Transparency = if can then 0.3 else 0.65
			end
		end
	end
	levels(Config.Upgrades, "Upgrades", run.upgrades)
	levels(Config.GiantUpgrades, "Giant", run.giant)
	local total = count.Tools + count.Upgrades + count.Giant
	shopState.badge.Visible = total > 0
	shopState.badge.Text = tostring(total)
	if not shopState.panel.Visible then
		return
	end
	if shopState.tab == "Tools" then
		for _, def in Config.Tools do
			local r = shopState.rows.Tools[def.id]
			local owned = run.owned[def.id]
			local can = not owned and coins >= def.price
			if run.equipped == def.id then
				setBuy(r, "IN HAND", C.cyan, false)
			elseif owned then
				setBuy(r, "TAKE", C.steel, true)
			else
				setBuy(r, Config.FormatNumber(def.price), if can then C.green else GREY, true)
			end
			r.stroke.Color = if can or run.equipped == def.id then r.color else C.line
			r.stroke.Transparency = if can or run.equipped == def.id then 0.3 else 0.65
		end
	end
	for _, t in TABS do
		local on = shopState.tab == t[1]
		shopState.pages[t[1]].Visible = on
		local b = shopState.tabs[t[1]]
		UI.Paint(b, if on then t[3] else rgb(52, 62, 86), if on then C.ink else C.text)
		b.Text = if count[t[1]] > 0 then string.format("%s %d", t[2], count[t[1]]) else t[2]
		b.TextSize = 12
	end
	shopState.note.Text = NOTES[shopState.tab]
end

------------------------------------------------------------------------
-- Lift buttons, CLEAN button for touch, combo, small menu
------------------------------------------------------------------------
local lift = {}
local function buildLift()
	local f = New("Frame", { Name = "Lift", BackgroundTransparency = 1, AnchorPoint = Vector2.new(1, 1), Position = UDim2.new(1, -18, 1, if UI.Touch then -170 else -18), Size = UDim2.fromOffset(118, 150), Visible = false, Parent = root })
	local function arrow(name: string, y: number, rotation: number, key: string, direction: number)
		local b = New(
			"TextButton",
			{ Name = name, AutoButtonColor = false, Text = "", Position = UDim2.fromOffset(40, y), Size = UDim2.fromOffset(78, 70), BackgroundColor3 = C.glass, BackgroundTransparency = 0.1, Parent = f },
			{ UI.Corner(12), UI.Stroke(C.cyan, 1.8, 0.2) }
		)
		UI.Arrow(b, 34, rotation, C.cyan, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, if UI.Touch then 0.5 else 0.4) })
		UI.Label(b, key, { AnchorPoint = Vector2.new(0, 1), Position = UDim2.new(0, 0, 1, -4), Size = UDim2.new(1, 0, 0, 14), TextSize = 12, TextColor3 = C.dim, TextXAlignment = CENTER, Visible = not UI.Touch })
		hold(b, function(down)
			b.BackgroundColor3 = if down then C.cyan:Lerp(C.ink, 0.5) else C.glass
			Net.Get("LiftControl"):FireServer(if down then direction else 0)
		end, f)
		return b
	end
	arrow("Up", 0, 0, "HOLD E", 1)
	arrow("Down", 78, 180, "HOLD Q", -1)
	local rail = New("Frame", { Position = UDim2.fromOffset(16, 4), Size = UDim2.fromOffset(6, 140), BackgroundColor3 = rgb(50, 62, 90), Parent = f }, { UI.Corner(3) })
	local knob = New("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 1), Size = UDim2.fromOffset(22, 8), BackgroundColor3 = C.cyan, Parent = rail }, { UI.Corner(3) })
	lift.frame, lift.knob = f, knob
end
-- share = height 0..1 or nil when the player is not on a lift
function WorldUI.Lift(share: number?)
	local on = share ~= nil
	if lift.frame.Visible ~= on then
		lift.frame.Visible = on
	end
	if share then
		lift.knob.Position = UDim2.fromScale(0.5, 1 - share)
	end
end

local function buildTouch()
	if not UI.Touch then
		return
	end
	clean = New("TextButton", {
		Name = "CleanButton",
		AutoButtonColor = false,
		Text = "",
		AnchorPoint = Vector2.new(1, 1),
		Position = UDim2.new(1, -176, 1, -26),
		Size = UDim2.fromOffset(118, 118),
		BackgroundColor3 = C.cyan,
		BackgroundTransparency = 0.25,
		Parent = root,
	}, {
		UI.Corner(1, true),
		UI.Stroke(rgb(220, 250, 255), 3, 0.2),
	})
	UI.Label(clean, "🧽", { Position = UDim2.fromOffset(0, 16), Size = UDim2.new(1, 0, 0, 50), TextSize = 42, TextXAlignment = CENTER })
	UI.Label(clean, "CLEAN", { Position = UDim2.fromOffset(0, 72), Size = UDim2.new(1, 0, 0, 22), TextSize = 17, Font = UI.BLACK, TextColor3 = C.ink, TextXAlignment = CENTER })
	hold(clean, function(down)
		Controls.Touch(down)
		clean.BackgroundTransparency = if down then 0 else 0.25
	end)
end

local combo = {}
local function buildCombo()
	local f = New("Frame", { Name = "Combo", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -100), Size = UDim2.fromOffset(220, 34), Visible = false, Parent = root })
	local text = UI.Label(f, "", { Size = UDim2.new(1, 0, 0, 24), Font = UI.BLACK, TextSize = 20, TextColor3 = C.orange, TextXAlignment = CENTER })
	UI.Stroke(C.ink, 1.8, 0.1, true).Parent = text
	local bar = UI.Bar(f, C.orange, { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 27), Size = UDim2.fromOffset(120, 5) })
	combo = { frame = f, text = text, bar = bar, value = 0, at = 0 }
end
function WorldUI.Combo(n: number)
	combo.value = n
	combo.at = os.clock()
	if n >= 5 then
		local bonus = if run then (run.stats.combo or 0) * n / Config.ComboMax else 0
		combo.text.Text = if bonus > 0.004 then string.format("COMBO x%d  +%d%%", n, math.floor(bonus * 100 + 0.5)) else "COMBO x" .. n
		combo.text.TextSize = math.min(30, 20 + n / 5)
	end
end

local boost = nil
local function buildSide()
	local f = New("Frame", { Name = "Side", BackgroundTransparency = 1, Size = UDim2.fromOffset(200, 220), Parent = root })
	UI.OnFit(function(_, inset)
		f.Position = UDim2.fromOffset(16, inset + 142)
	end)
	for i, def in { { "Goals", "🏆", C.green }, { "Store", "🛍️", C.pink }, { "Settings", "⚙️", C.steel } } do
		local b = UI.Button(f, {
			Name = def[1] .. "Button",
			Text = def[2],
			Color = def[3],
			Ghost = true,
			TextSize = 18,
			Position = UDim2.fromOffset((i - 1) * 44, 0),
			Size = UDim2.fromOffset(38, 34),
			OnClick = function()
				Windows.Toggle(def[1])
			end,
		})
		b.BackgroundTransparency = 0.1
	end
	boost = UI.Label(f, "", { Position = UDim2.fromOffset(2, 40), Size = UDim2.fromOffset(190, 20), TextSize = 14, Font = UI.BLACK, TextColor3 = C.orange, Visible = false })
	UI.Stroke(C.ink, 1.4, 0.2, true).Parent = boost
	-- help for the whole team (Robux); only what can be used right now is shown
	local list = New("Frame", { BackgroundTransparency = 1, Position = UDim2.fromOffset(0, 64), Size = UDim2.fromOffset(190, 120), Parent = f }, { UI.List("y", 6) })
	local help = {}
	for i, key in { "CoinBoost", "CleanZone", "RepairGiant" } do
		local def = Products.Item(key)
		local look = Windows.PassLook[key]
		local b = UI.Button(list, {
			Name = "Help" .. key,
			Text = "",
			Color = look[2],
			Ghost = true,
			LayoutOrder = i,
			Size = UDim2.fromOffset(176, 34),
			OnClick = function()
				StoreClient.Prompt(def)
			end,
		})
		b.BackgroundTransparency = 0.12
		UI.Label(b, look[1], { Position = UDim2.fromOffset(6, 0), Size = UDim2.new(0, 26, 1, 0), TextSize = 17, TextXAlignment = CENTER })
		UI.Label(b, def.name, { Position = UDim2.fromOffset(36, 0), Size = UDim2.new(0, 88, 1, 0), TextSize = 12, Font = UI.BLACK, TextTruncate = Enum.TextTruncate.AtEnd })
		UI.Robux(b, 14, { AnchorPoint = Vector2.new(0, 0.5), Position = UDim2.new(1, -48, 0.5, 0) })
		local price = UI.Label(b, "", { Position = UDim2.new(1, -31, 0, 0), Size = UDim2.new(0, 28, 1, 0), TextSize = 13, Font = UI.BLACK })
		help[key] = { button = b, def = def, price = price }
	end
	return function(phase: string)
		local left = (attr("BoostEnd") or 0) - Workspace:GetServerTimeNow()
		boost.Visible = left > 0
		if left > 0 then
			boost.Text = "🚀 x2 COINS  " .. Config.FormatTime(left)
		end
		for key, h in help do
			local usable = if key == "RepairGiant" then phase == "Boss" elseif key == "CleanZone" then phase == "Clean" and attr("ZoneState") == "dirty" else phase == "Clean"
			h.button.Visible = usable and StoreClient.Ready(h.def)
			h.price.Text = tostring(StoreClient.Price(h.def))
		end
	end
end

------------------------------------------------------------------------
-- End screen
------------------------------------------------------------------------
local finish = nil
function WorldUI.End(data)
	if finish then
		finish.gui:Destroy()
	end
	UI.CloseWindow()
	WorldUI.ToggleShop(false)
	local color = if data.won then C.gold else C.red
	local overlay = New("Frame", { Name = "EndScreen", Size = UDim2.fromScale(1, 1), BackgroundColor3 = C.ink, BackgroundTransparency = 1, ZIndex = 25, Active = true, Parent = Hud.endRoot })
	UI.Tween(overlay, 0.5, { BackgroundTransparency = 0.35 })
	local p = UI.Panel(overlay, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromOffset(720, 456), BackgroundTransparency = 0.04 }, color)
	local pop = New("UIScale", { Scale = 0.8, Parent = p })
	UI.Tween(pop, 0.35, { Scale = 1 }, Enum.EasingStyle.Back)
	UI.Label(p, if data.won then "VICTORY!" else "THE GIANT FELL", { Position = UDim2.fromOffset(0, 16), Size = UDim2.new(1, 0, 0, 44), Font = UI.TITLE, TextSize = 38, TextColor3 = color, TextXAlignment = CENTER })
	UI.Label(
		p,
		if data.won then "The Hunter is scrap metal. The city is safe... for now." else string.format("%d of %d zones cleaned. Stronger giant upgrades will win it!", data.zones, #Config.Zones),
		{ Position = UDim2.fromOffset(0, 62), Size = UDim2.new(1, 0, 0, 20), TextSize = 14, TextColor3 = C.dim, TextXAlignment = CENTER }
	)
	UI.Line(p, color, { Position = UDim2.fromOffset(0, 92) })

	-- numbers run up one after another
	local steps = {}
	local function stat(i: number, icon: string, name: string, value: number, format)
		local y = 110 + (i - 1) * 38
		UI.Label(p, icon, { Position = UDim2.fromOffset(28, y), Size = UDim2.fromOffset(28, 28), TextSize = 19, TextXAlignment = CENTER })
		UI.Label(p, name, { Position = UDim2.fromOffset(64, y), Size = UDim2.fromOffset(170, 28), TextSize = 15, TextColor3 = C.dim })
		local l = UI.Label(p, "", { Position = UDim2.fromOffset(210, y), Size = UDim2.fromOffset(120, 28), TextSize = 18, Font = UI.BLACK, TextXAlignment = RIGHT })
		table.insert(steps, { label = l, value = value, format = format })
	end
	stat(1, "⏱️", "Time", data.seconds, Config.FormatTime)
	stat(2, "🧽", "Dirt cleaned", data.cleaned, Config.FormatNumber)
	stat(3, "💰", "Coins earned", data.coins, Config.FormatNumber)
	stat(4, "⚔️", "Hunter damage", data.bossDamage, Config.FormatNumber)
	stat(5, "🔧", "Zones restored", data.zones, function(n)
		return string.format("%d / %d", n + 0.01, #Config.Zones)
	end)
	New("Frame", { Position = UDim2.fromOffset(360, 108), Size = UDim2.fromOffset(1, 190), BackgroundColor3 = C.line, BackgroundTransparency = 0.5, Parent = p })
	UI.Gear(p, 62, { Position = UDim2.fromOffset(400, 116) })
	local gears = UI.Label(p, "", { Position = UDim2.fromOffset(476, 112), Size = UDim2.fromOffset(220, 44), Font = UI.BLACK, TextSize = 40 })
	UI.Label(
		p,
		if data.levelGears > 0 then string.format("gears  (+%d for levels)", data.levelGears) else "gears for the workshop",
		{ Position = UDim2.fromOffset(478, 156), Size = UDim2.fromOffset(220, 18), TextSize = 13, TextColor3 = C.dim }
	)
	table.insert(steps, {
		label = gears,
		value = data.gears,
		format = function(n)
			return "+" .. math.floor(n + 0.01)
		end,
		sound = "Coins",
	})
	UI.Label(p, string.format("LEVEL %d", data.levelAfter), { Position = UDim2.fromOffset(400, 204), Size = UDim2.fromOffset(150, 22), Font = UI.BLACK, TextSize = 18, TextColor3 = C.violet })
	UI.Label(p, string.format("+%s XP", Config.FormatNumber(data.xp)), { Position = UDim2.fromOffset(560, 204), Size = UDim2.fromOffset(132, 22), TextSize = 15, TextXAlignment = RIGHT })
	local xp = UI.Bar(p, C.violet, { Position = UDim2.fromOffset(400, 232), Size = UDim2.fromOffset(292, 10) })
	if data.levelAfter > data.levelBefore then
		UI.Label(
			p,
			string.format("▲ %d %s UP!", data.levelAfter - data.levelBefore, if data.levelAfter - data.levelBefore == 1 then "LEVEL" else "LEVELS"),
			{ Position = UDim2.fromOffset(400, 250), Size = UDim2.fromOffset(292, 22), Font = UI.BLACK, TextSize = 16, TextColor3 = C.gold }
		)
	end
	task.delay(0.9, function()
		if Hud.profile then
			xp.Set(Hud.profile.xpInto / math.max(1, Hud.profile.xpNeed))
		end
	end)
	task.spawn(function()
		task.wait(0.4)
		for _, s in steps do
			if s.sound then
				Sounds.Play(s.sound)
			end
			for i = 1, 10 do
				s.label.Text = s.format(s.value * i / 10)
				task.wait(0.03)
			end
			s.label.Text = s.format(s.value)
		end
	end)

	local votes = UI.Label(p, "", { Position = UDim2.fromOffset(0, 318), Size = UDim2.new(1, 0, 0, 20), TextSize = 14, TextColor3 = C.green, TextXAlignment = CENTER })
	local buttons = {}
	local function choice(name: string, text: string, c: Color3, width: number)
		local b
		b = UI.Button(p, {
			Name = "End" .. name,
			Text = text,
			Color = c,
			TextSize = 18,
			Size = UDim2.fromOffset(width, 52),
			Sound = "Go",
			OnClick = function()
				Net.Get("EndChoice"):FireServer(name)
				for _, other in buttons do
					other.BackgroundTransparency = if other == b then 0 else 0.55
				end
			end,
		})
		table.insert(buttons, b)
	end
	if data.harder then
		choice("Harder", "PLAY " .. Config.Difficulty(data.difficulty + 1).name, C.pink, 224)
	end
	choice("Again", "PLAY AGAIN", C.green, 200)
	choice("Lobby", "LOBBY", C.steel, 150)
	local total = -14
	for _, b in buttons do
		total += b.Size.X.Offset + 14
	end
	local x = (720 - total) / 2
	for _, b in buttons do
		b.Position = UDim2.fromOffset(x, 348)
		x += b.Size.X.Offset + 14
	end
	local clock = UI.Label(p, "", { Position = UDim2.fromOffset(0, 414), Size = UDim2.new(1, 0, 0, 20), TextSize = 13, TextColor3 = C.dim, TextXAlignment = CENTER })
	finish = { gui = overlay, votes = votes, clock = clock }
end
function WorldUI.Votes(list)
	if not finish then
		return
	end
	local names = {}
	for _, v in list do
		table.insert(names, v.name .. (if v.vote == "Harder" then " (harder)" else ""))
	end
	finish.votes.Text = if #names > 0 then table.concat(names, ", ") .. (if #names == 1 then " wants to play again" else " want to play again") else ""
end

------------------------------------------------------------------------
function WorldUI.Run(update)
	local first = run == nil
	run = update
	WorldUI.run = update
	Hud.coins.Set(update.coins, first)
	local s = update.stats
	WorldUI.toolInfo.Text = string.format("%s   ·   power %s   ·   reach %d", Config.GetTool(s.tool).name, if s.power < 100 then string.format("%.1f", s.power) else Config.FormatNumber(s.power), s.range)
	WorldUI.Refresh()
end
-- coins changed by a scrub (between two RunUpdates)
function WorldUI.Coins(total: number)
	if run then
		run.coins = total
		Hud.coins.Set(total)
	end
end

function WorldUI.Start()
	root = UI.Screen("World", 4)
	WorldUI.root = root
	Hud.endRoot = UI.Screen("EndScreen", 14, Enum.ScreenInsets.None)
	table.insert(Hud.hideInCinema, root)
	buildTop()
	buildToolbar()
	buildShop()
	buildLift()
	buildTouch()
	buildCombo()
	local side = buildSide()
	Net.Get("EndChoice").OnClientEvent:Connect(WorldUI.Votes)

	local income, history = 0, {}
	local lastPaint = 0
	RunService.RenderStepped:Connect(function(dt)
		updateTop()
		-- combo runs out
		local limit = Config.ComboWindow + (if run then run.stats.cooldown else 0)
		local share = 1 - (os.clock() - combo.at) / limit
		combo.frame.Visible = share > 0 and combo.value >= 5
		if share > 0 then
			combo.bar.Set(share, true)
		end
		if finish then
			finish.clock.Text = string.format("The team leaves in %d s", math.ceil(timeLeft()))
		end
		income += dt
		if income >= 0.5 then
			income = 0
			side(attr("Phase"))
			if run then
				-- coins per second over the last 5 seconds
				table.insert(history, Hud.coins.value)
				if #history > 11 then
					table.remove(history, 1)
				end
				local gained = 0
				for i = 2, #history do
					gained += math.max(0, history[i] - history[i - 1])
				end
				local rate = gained / math.max(0.5, (#history - 1) * 0.5)
				Hud.coins.extra.Text = if rate >= 0.5 then "+" .. Config.FormatNumber(rate + 0.5) .. "/s" else ""
			end
		end
		if os.clock() - lastPaint > 0.25 then
			lastPaint = os.clock()
			WorldUI.Refresh()
		end
	end)
end

return WorldUI
