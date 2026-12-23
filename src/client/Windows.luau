--!nonstrict
-- Windows that open in the lobby and in a world: workshop, goals, daily gift, trails, store, settings.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Config = require(Shared.Config)
local Net = require(Shared.Net)
local Products = require(Shared.Products)
local Hud = require(script.Parent.Hud)
local Sounds = require(script.Parent.Sounds)
local StoreClient = require(script.Parent.StoreClient)
local UI = require(script.Parent.UIKit)

local Windows = {}

local New, C = UI.New, UI.C
local rgb = Color3.fromRGB
local root

local function color3(c): Color3
	return rgb(c[1], c[2], c[3])
end
local function meta(...)
	Net.Get("Meta"):FireServer(...)
end

-- A dark card with a coloured edge.
local function card(parent: Instance, order: number, props, accent: Color3?)
	local f = New("Frame", { BackgroundColor3 = C.glass2, BackgroundTransparency = 0.25, LayoutOrder = order }, { UI.Corner(8), UI.Stroke(accent or C.line, 1, 0.6) })
	for k, v in props do
		f[k] = v
	end
	f.Parent = parent
	return f
end
local function iconTile(parent: Instance, icon: string, color: Color3, size: number, props)
	local t = New("Frame", { Size = UDim2.fromOffset(size, size), BackgroundColor3 = color:Lerp(C.ink, 0.72) }, { UI.Corner(8), UI.Stroke(color, 1.2, 0.35) })
	for k, v in props or {} do
		t[k] = v
	end
	UI.Label(t, icon, { Size = UDim2.fromScale(1, 1), TextSize = math.floor(size * 0.54), TextXAlignment = Enum.TextXAlignment.Center })
	t.Parent = parent
	return t
end
-- button with a gear price
local function gearButton(parent: Instance, props, onClick)
	local b = UI.Button(parent, { Color = C.steel, TextSize = 16, Sound = "Buy", OnClick = onClick })
	for k, v in props do
		b[k] = v
	end
	local icon = UI.Gear(b, 18, { AnchorPoint = Vector2.new(0, 0.5), Position = UDim2.new(0, 9, 0.5, 0) }, rgb(236, 244, 255))
	New("UIPadding", { PaddingLeft = UDim.new(0, 0), Parent = b })
	local function set(text: string, color: Color3, withIcon: boolean)
		b.Text = if withIcon then "     " .. text else text
		icon.Visible = withIcon
		UI.Paint(b, color)
	end
	return b, set
end

------------------------------------------------------------------------
-- Workshop: permanent upgrades for gears
------------------------------------------------------------------------
local function workshop()
	local w = UI.Window(root, "GEAR WORKSHOP", C.gold, 780, 500)
	UI.Label(w.body, "Upgrades here stay forever and work in every world.", { TextColor3 = C.dim, TextSize = 14 })
	local scroll = UI.Scroll(w.body, { Position = UDim2.fromOffset(0, 28), Size = UDim2.new(1, 0, 1, -28) })
	New("UIGridLayout", { CellSize = UDim2.fromOffset(362, 88), CellPadding = UDim2.fromOffset(10, 10), SortOrder = Enum.SortOrder.LayoutOrder, Parent = scroll })
	local rows = {}
	for i, def in Config.Workshop do
		local f = card(scroll, i, {}, C.gold)
		iconTile(f, def.icon, C.gold, 56, { Position = UDim2.fromOffset(12, 16) })
		UI.Label(f, def.name, { Position = UDim2.fromOffset(80, 12), Size = UDim2.fromOffset(170, 20), TextSize = 17, Font = UI.BLACK })
		UI.Label(f, def.desc, { Position = UDim2.fromOffset(80, 32), Size = UDim2.fromOffset(180, 18), TextSize = 12, TextColor3 = C.dim, Font = UI.TEXT })
		local pips = New("Frame", { BackgroundTransparency = 1, Position = UDim2.fromOffset(80, 58), Size = UDim2.fromOffset(170, 8), Parent = f }, { UI.List("x", 4) })
		local dots = {}
		for k = 1, #def.cost do
			dots[k] = New("Frame", { Size = UDim2.fromOffset(18, 6), BackgroundColor3 = C.ink, LayoutOrder = k, Parent = pips }, { UI.Corner(3) })
		end
		local b, set = gearButton(f, { Name = "Buy" .. def.id, AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.new(1, -12, 0.5, 0), Size = UDim2.fromOffset(84, 40) }, function()
			meta("Workshop", def.id)
		end)
		rows[def.id] = function(p)
			local level = p.workshop[def.id] or 0
			for k, d in dots do
				d.BackgroundColor3 = if k <= level then C.gold else C.ink
			end
			local cost = def.cost[level + 1]
			b.Active = cost ~= nil
			if cost then
				set(tostring(cost), if p.gears >= cost then C.green else rgb(62, 64, 62), true)
			else
				set("MAX", C.gold, false)
			end
		end
	end
	Hud.OnProfile(function(p)
		for _, fn in rows do
			fn(p)
		end
	end)
	Windows.Workshop = w
end

------------------------------------------------------------------------
-- Goals
------------------------------------------------------------------------
local GOAL_ICON = { cleaned = "🧽", repairs = "🔧", wins = "🏆", level = "⭐", coop = "🤝" }
local function goalValue(p, id: string): number
	return if id == "level" then p.level else p[id] or 0
end
local function goals()
	local w = UI.Window(root, "GOALS", C.green, 640, 470)
	local list = New("Frame", { BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Parent = w.body }, { UI.List("y", 9) })
	local rows = {}
	for i, goal in Config.Goals do
		local f = card(list, i, { Size = UDim2.new(1, 0, 0, 68) }, C.green)
		iconTile(f, GOAL_ICON[goal.id], C.green, 48, { Position = UDim2.fromOffset(10, 10) })
		local name = UI.Label(f, goal.name, { Position = UDim2.fromOffset(70, 9), Size = UDim2.fromOffset(330, 20), TextSize = 16, Font = UI.BLACK })
		local desc = UI.Label(f, "", { Position = UDim2.fromOffset(70, 27), Size = UDim2.fromOffset(330, 16), TextSize = 12, TextColor3 = C.dim, Font = UI.TEXT })
		local bar = UI.Bar(f, C.green, { Position = UDim2.fromOffset(70, 50), Size = UDim2.fromOffset(300, 7) })
		local count = UI.Label(f, "", { Position = UDim2.fromOffset(380, 44), Size = UDim2.fromOffset(100, 18), TextSize = 12, TextColor3 = C.dim })
		local b, set = gearButton(f, { Name = "Goal" .. goal.id, AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.new(1, -12, 0.5, 0), Size = UDim2.fromOffset(100, 42) }, function()
			meta("Goal", goal.id)
		end)
		rows[goal.id] = function(p)
			local value = goalValue(p, goal.id)
			local claimed = p.goals[goal.id] or 0
			local state = Config.GoalState(goal, claimed, value)
			name.Text = string.format("%s  %s", goal.name, ({ "I", "II", "III", "IV", "V" })[math.min(claimed + 1, #goal.tiers)])
			if not state then
				desc.Text = "All rewards collected"
				count.Text = ""
				bar.Set(1)
				b.Active = false
				set("DONE", C.gold, false)
				return
			end
			desc.Text = if state.need == 1 then string.gsub(string.gsub(goal.desc, "%%s times", "once"), "%%s worlds", "a world") else string.format(goal.desc, Config.FormatNumber(state.need))
			count.Text = string.format("%s / %s", Config.FormatNumber(math.min(value, state.need)), Config.FormatNumber(state.need))
			bar.Set(value / state.need)
			b.Active = state.ready
			set(string.format("+%d", state.gears), if state.ready then C.green else rgb(62, 64, 62), true)
		end
	end
	Hud.OnProfile(function(p)
		for _, fn in rows do
			fn(p)
		end
	end)
	Windows.Goals = w
end
-- how many goals can be claimed right now
function Windows.ReadyGoals(p): number
	local n = 0
	for _, goal in Config.Goals do
		local state = Config.GoalState(goal, p.goals[goal.id] or 0, goalValue(p, goal.id))
		if state and state.ready then
			n += 1
		end
	end
	return n
end

------------------------------------------------------------------------
-- Daily gift
------------------------------------------------------------------------
local function daily()
	local w = UI.Window(root, "DAILY GIFT", C.gold, 720, 300)
	UI.Label(w.body, "Come back every day: the gift grows. Miss a day and it starts again.", { TextColor3 = C.dim, TextSize = 14 })
	local row = New("Frame", { BackgroundTransparency = 1, Position = UDim2.fromOffset(0, 32), Size = UDim2.new(1, 0, 0, 112), Parent = w.body }, { UI.List("x", 8) })
	local days = {}
	for i, gears in Config.Daily do
		local f = card(row, i, { Size = UDim2.fromOffset(90, 108) }, C.orange)
		UI.Label(f, "DAY " .. i, { Position = UDim2.fromOffset(0, 8), TextSize = 12, TextColor3 = C.dim, TextXAlignment = Enum.TextXAlignment.Center })
		UI.Gear(f, if i == #Config.Daily then 40 else 32, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(45, 52) }, if i == #Config.Daily then C.gold else nil)
		local amount = UI.Label(f, "+" .. gears, { Position = UDim2.fromOffset(0, 80), TextSize = 17, Font = UI.BLACK, TextXAlignment = Enum.TextXAlignment.Center })
		days[i] = { frame = f, stroke = f.UIStroke, amount = amount }
	end
	local claim = UI.Button(w.body, {
		Name = "Claim",
		Text = "CLAIM",
		Color = C.orange,
		TextSize = 19,
		AnchorPoint = Vector2.new(0.5, 1),
		Position = UDim2.fromScale(0.5, 1),
		Size = UDim2.fromOffset(240, 46),
		Sound = "Level",
		OnClick = function()
			meta("Daily")
		end,
	})
	local more = UI.Button(w.body, {
		Name = "Goals",
		Text = "GOALS",
		Color = C.text,
		Ghost = true,
		TextSize = 15,
		AnchorPoint = Vector2.new(1, 1),
		Position = UDim2.fromScale(1, 1),
		Size = UDim2.fromOffset(150, 46),
		OnClick = function()
			Windows.Open("Goals")
		end,
	})
	Hud.OnProfile(function(p)
		local ready = Windows.ReadyGoals(p)
		more.Text = if ready > 0 then "GOALS  (" .. ready .. ")" else "GOALS"
		more.TextColor3 = if ready > 0 then C.gold else C.text
		-- the streak starts again after the last day
		local taken = if p.dailyReady then p.dailyStreak % #Config.Daily else p.dailyStreak
		for i, d in days do
			local isNext = p.dailyReady and i == taken + 1
			d.frame.BackgroundTransparency = if i <= taken then 0.65 elseif isNext then 0 else 0.25
			d.stroke.Transparency = if isNext then 0 else 0.6
			d.stroke.Thickness = if isNext then 2 else 1
			d.amount.Text = if i <= taken then "✓" else "+" .. Config.Daily[i]
			d.amount.TextColor3 = if i <= taken then C.green elseif isNext then C.gold else C.text
		end
		claim.Active = p.dailyReady
		claim.Text = if p.dailyReady then "CLAIM" else "COME BACK TOMORROW"
		claim.TextSize = if p.dailyReady then 19 else 14
		UI.Paint(claim, if p.dailyReady then C.orange else rgb(62, 64, 62))
	end)
	Windows.Daily = w
end

------------------------------------------------------------------------
-- Trails
------------------------------------------------------------------------
local function trails()
	local w = UI.Window(root, "TRAILS", C.violet, 720, 420)
	local grid = New("Frame", { BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Parent = w.body }, {
		New("UIGridLayout", { CellSize = UDim2.fromOffset(164, 154), CellPadding = UDim2.fromOffset(9, 10), SortOrder = Enum.SortOrder.LayoutOrder }),
	})
	local cells = {}
	for i, def in Config.Trails do
		local a, b_ = color3(def.colors[1]), color3(def.colors[2])
		local f = card(grid, i, {}, a)
		New("Frame", { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 18), Size = UDim2.fromOffset(136, 34), BackgroundColor3 = Color3.new(1, 1, 1), Parent = f }, {
			UI.Corner(17),
			UI.Gradient(b_, a, 0, NumberSequence.new(1, 0)),
		})
		New("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.new(0.5, 52, 0, 35), Size = UDim2.fromOffset(26, 26), BackgroundColor3 = Color3.new(1, 1, 1), Parent = f }, { UI.Corner(1, true), UI.Stroke(a, 3) })
		UI.Label(f, def.name, { Position = UDim2.fromOffset(0, 66), TextSize = 15, Font = UI.BLACK, TextXAlignment = Enum.TextXAlignment.Center })
		local b, set = gearButton(f, { Name = "Trail" .. def.id, AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -12), Size = UDim2.fromOffset(136, 38) }, function()
			local p = Hud.profile
			if not p then
				return
			end
			local owned = p.trails[def.id] or (def.vip and StoreClient.Owned("VIP"))
			if owned then
				meta("Trail", if p.trail == def.id then "" else def.id)
			elseif def.vip then
				Windows.Open("Store")
			else
				meta("BuyTrail", def.id)
			end
		end)
		b.TextSize = 14
		cells[def.id] = function(p)
			local owned = p.trails[def.id] or (def.vip and StoreClient.Owned("VIP"))
			f.UIStroke.Transparency = if p.trail == def.id then 0 else 0.6
			if p.trail == def.id then
				set("TAKE OFF", C.violet, false)
			elseif owned then
				set("WEAR", C.cyan, false)
			elseif def.vip then
				set("VIP ONLY", C.gold, false)
			else
				set(tostring(def.cost), if p.gears >= def.cost then C.green else rgb(62, 64, 62), true)
			end
		end
	end
	local function refresh()
		if Hud.profile then
			for _, fn in cells do
				fn(Hud.profile)
			end
		end
	end
	Hud.OnProfile(refresh)
	Players.LocalPlayer:GetAttributeChangedSignal("Pass_VIP"):Connect(refresh)
	Windows.Trails = w
end

------------------------------------------------------------------------
-- Robux store
------------------------------------------------------------------------
local PASS_LOOK = {
	VIP = { "👑", C.gold },
	DoubleCoins = { "💰", C.orange },
	DoubleGears = { "⚙️", C.steel },
	DroneSquad = { "🤖", C.cyan },
	AutoClean = { "🌀", C.green },
	Gears25 = { "⚙️", C.steel },
	Gears100 = { "📦", C.violet },
	Gears300 = { "🧰", C.pink },
	CoinBoost = { "🚀", C.orange },
	CleanZone = { "💣", C.cyan },
	RepairGiant = { "🔧", C.green },
}
Windows.PassLook = PASS_LOOK

local function robuxButton(parent: Instance, props, def)
	local b = UI.Button(parent, {
		Color = C.green,
		TextSize = 16,
		OnClick = function()
			StoreClient.Prompt(def)
		end,
	})
	for k, v in props do
		b[k] = v
	end
	local icon = UI.Robux(b, 17, { AnchorPoint = Vector2.new(0, 0.5), Position = UDim2.new(0, 10, 0.5, 0), ImageColor3 = C.ink })
	return function()
		local owned = Products.Pass(def.key) and StoreClient.Owned(def.key)
		local ready = StoreClient.Ready(def)
		b.Active = ready and not owned
		icon.Visible = ready and not owned
		b.Text = if owned then "OWNED" elseif ready then "    " .. StoreClient.Price(def) else "SOON"
		UI.Paint(b, if owned then C.gold elseif ready then C.green else rgb(62, 64, 62))
	end
end
Windows.RobuxButton = robuxButton

local function store()
	local w = UI.Window(root, "STORE", C.pink, 800, 520)
	local scroll = UI.Scroll(w.body, {})
	UI.List("y", 10).Parent = scroll
	local refreshers = {}
	local function section(order: number, title: string, note: string, list, columns: number, height: number)
		local head = New("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 24), LayoutOrder = order, Parent = scroll })
		UI.Label(head, title, { Font = UI.TITLE, TextSize = 15, TextColor3 = C.pink, Size = UDim2.fromScale(0.5, 1) })
		UI.Label(head, note, { TextSize = 13, TextColor3 = C.dim, Position = UDim2.fromScale(0.4, 0), Size = UDim2.new(0.6, -12, 1, 0), TextXAlignment = Enum.TextXAlignment.Right, Font = UI.TEXT })
		local rowsCount = math.ceil(#list / columns)
		local width = math.floor((750 - (columns - 1) * 9) / columns)
		local grid = New("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, rowsCount * (height + 9)), LayoutOrder = order + 1, Parent = scroll }, {
			New("UIGridLayout", { CellSize = UDim2.fromOffset(width, height), CellPadding = UDim2.fromOffset(9, 9), SortOrder = Enum.SortOrder.LayoutOrder }),
		})
		for i, def in list do
			local look = PASS_LOOK[def.key]
			local f = card(grid, i, {}, look[2])
			iconTile(f, look[1], look[2], 46, { Position = UDim2.fromOffset(10, 10) })
			UI.Label(f, def.name, { Position = UDim2.fromOffset(66, 9), Size = UDim2.new(1, -74, 0, 20), TextSize = 16, Font = UI.BLACK, TextTruncate = Enum.TextTruncate.AtEnd })
			UI.Label(f, def.desc, { Position = UDim2.fromOffset(66, 29), Size = UDim2.new(1, -76, 0, 32), TextSize = 12, TextColor3 = C.dim, Font = UI.TEXT, TextWrapped = true, TextYAlignment = Enum.TextYAlignment.Top })
			table.insert(refreshers, robuxButton(f, { Name = "Robux" .. def.key, AnchorPoint = Vector2.new(1, 1), Position = UDim2.new(1, -10, 1, -9), Size = UDim2.fromOffset(104, 32) }, def))
		end
	end
	UI.Button(scroll, {
		Name = "Trails",
		Text = "TRAILS   ·   a line of light behind you, for gears",
		Color = C.text,
		Ghost = true,
		TextSize = 14,
		LayoutOrder = 0,
		Size = UDim2.new(1, -8, 0, 40),
		OnClick = function()
			Windows.Open("Trails")
		end,
	})
	section(1, "GAME PASSES", "bought once, yours forever", Products.Passes, 2, 104)
	section(3, "GEARS", "for the workshop and trails", { Products.Item("Gears25"), Products.Item("Gears100"), Products.Item("Gears300") }, 3, 104)
	section(5, "TEAM HELP", "buttons appear inside a world", { Products.Item("CoinBoost"), Products.Item("CleanZone"), Products.Item("RepairGiant") }, 3, 104)
	local function refresh()
		for _, fn in refreshers do
			fn()
		end
	end
	refresh()
	StoreClient.LoadPrices(refresh)
	for _, pass in Products.Passes do
		Players.LocalPlayer:GetAttributeChangedSignal("Pass_" .. pass.key):Connect(refresh)
	end
	Windows.Store = w
end

------------------------------------------------------------------------
-- Settings
------------------------------------------------------------------------
Windows.Shake = true
local function settings()
	-- the owner's extra line in the lobby: film the video for the game page
	local owner = Config.IsOwner(Players.LocalPlayer) and ReplicatedStorage:GetAttribute("Mode") == "Lobby"
	local w = UI.Window(root, "SETTINGS", C.cyan, 470, if owner then 370 else 300)
	local list = New("Frame", { BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Parent = w.body }, { UI.List("y", 10) })
	local values = { music = 0.7, sound = 1, shake = true }
	local setters = {}
	local function apply()
		Sounds.Volume("Music", values.music)
		Sounds.Volume("Effects", values.sound)
		Windows.Shake = values.shake
		for _, fn in setters do
			fn()
		end
	end
	for i, def in { { "music", "Music", "🎵" }, { "sound", "Sounds", "🔊" } } do
		local f = card(list, i, { Size = UDim2.new(1, 0, 0, 60) }, C.cyan)
		UI.Label(f, def[3] .. "  " .. def[2], { Position = UDim2.fromOffset(16, 0), Size = UDim2.new(0, 150, 1, 0), TextSize = 16 })
		local steps = {}
		for k = 0, 5 do
			local share = k / 5
			steps[k] = UI.Button(f, {
				Name = def[1] .. k,
				Text = if k == 0 then "0" else "",
				Color = C.cyan,
				Radius = 5,
				TextSize = 13,
				AnchorPoint = Vector2.new(1, 0.5),
				Position = UDim2.new(1, -16 - (5 - k) * 40, 0.5, 0),
				Size = UDim2.fromOffset(34, 14 + k * 5),
				OnClick = function()
					values[def[1]] = share
					apply()
					meta("Setting", def[1], share)
				end,
			})
		end
		table.insert(setters, function()
			for k, b in steps do
				UI.Paint(b, if k / 5 <= values[def[1]] + 0.01 then C.cyan else rgb(62, 64, 62))
			end
		end)
	end
	local f = card(list, 3, { Size = UDim2.new(1, 0, 0, 60) }, C.cyan)
	UI.Label(f, "📳  Camera shake", { Position = UDim2.fromOffset(16, 0), Size = UDim2.new(0, 220, 1, 0), TextSize = 16 })
	local shake = UI.Button(f, {
		Name = "Shake",
		AnchorPoint = Vector2.new(1, 0.5),
		Position = UDim2.new(1, -16, 0.5, 0),
		Size = UDim2.fromOffset(96, 36),
		OnClick = function()
			values.shake = not values.shake
			apply()
			meta("Setting", "shake", values.shake)
		end,
	})
	table.insert(setters, function()
		shake.Text = if values.shake then "ON" else "OFF"
		UI.Paint(shake, if values.shake then C.green else rgb(62, 64, 62))
	end)
	if owner then
		local film = card(list, 4, { Size = UDim2.new(1, 0, 0, 60) }, C.pink)
		UI.Label(film, "🎬  Трейлер (только для тебя)", { Position = UDim2.fromOffset(16, 0), Size = UDim2.new(0, 280, 1, 0), TextSize = 16 })
		UI.Button(film, {
			Name = "Trailer",
			Text = "СНЯТЬ",
			Color = C.pink,
			AnchorPoint = Vector2.new(1, 0.5),
			Position = UDim2.new(1, -16, 0.5, 0),
			Size = UDim2.fromOffset(96, 36),
			OnClick = function()
				Net.Get("PartyAction"):FireServer("Trailer")
			end,
		})
	end
	local loaded = false
	Hud.OnProfile(function(p)
		if not loaded and p.settings then
			loaded = true
			for k, v in p.settings do
				if values[k] ~= nil then
					values[k] = v
				end
			end
			apply()
		end
	end)
	apply()
	Windows.Settings = w
end

------------------------------------------------------------------------
function Windows.Open(name: string)
	local w = Windows[name]
	if w then
		w.Open()
	end
end
function Windows.Toggle(name: string)
	local w = Windows[name]
	if w then
		w.Toggle()
	end
end

function Windows.Start()
	root = UI.Screen("Windows", 12)
	workshop()
	goals()
	daily()
	trails()
	store()
	settings()
end

return Windows
