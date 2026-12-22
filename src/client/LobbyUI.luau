--!nonstrict
-- Lobby interface: side menu, the party panel that appears on a pad, and the list of parties.
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = game:GetService("ReplicatedStorage"):WaitForChild("Shared")
local Config = require(Shared.Config)
local Net = require(Shared.Net)
local Hud = require(script.Parent.Hud)
local Sounds = require(script.Parent.Sounds)
local UI = require(script.Parent.UIKit)
local Windows = require(script.Parent.Windows)

local LobbyUI = {}

local New, C = UI.New, UI.C
local rgb = Color3.fromRGB
local me = Players.LocalPlayer
local parties = {}
local options = { max = 4, difficulty = 1, friends = false }
local refreshers = {} -- called when the parties or the profile change

local function party(...)
	Net.Get("PartyAction"):FireServer(...)
end
local function tierColor(i: number): Color3
	local c = Config.Difficulty(i).color
	return rgb(c[1], c[2], c[3])
end
local function maxDifficulty(): number
	return Config.MaxDifficulty(if Hud.profile then Hud.profile.wins else 0)
end
local function changed()
	for _, fn in refreshers do
		fn()
	end
end
local function myParty()
	for _, p in parties do
		for _, m in p.members do
			if m.id == me.UserId then
				return p
			end
		end
	end
	return nil
end
local function secondsLeft(p): number
	return math.max(0, math.ceil(p.launchAt - Workspace:GetServerTimeNow()))
end

-- Row of buttons where one is chosen. items: { { text, color, locked? } }
local function segments(parent: Instance, props, items, width: number, height: number, onPick)
	local row = New("Frame", { BackgroundTransparency = 1, Size = UDim2.fromOffset(#items * (width + 6) - 6, height) }, { UI.List("x", 6) })
	for k, v in props do
		row[k] = v
	end
	local buttons = {}
	for i, item in items do
		buttons[i] = UI.Button(row, {
			Name = item.name or ("Option" .. i),
			Text = item.text,
			Color = item.color,
			TextSize = item.size or 15,
			LayoutOrder = i,
			Size = UDim2.fromOffset(width, height),
			OnClick = function()
				onPick(i)
			end,
		})
	end
	row.Parent = parent
	return function(selected: number, locked)
		for i, b in buttons do
			local isLocked = locked and locked(i)
			UI.Paint(b, if i == selected then items[i].color elseif isLocked then rgb(44, 52, 72) else rgb(70, 84, 114), if i == selected then C.ink elseif isLocked then C.dim else C.text)
			b.Text = if isLocked then "🔒 " .. items[i].text else items[i].text
		end
	end
end

local function difficultyPicker(parent: Instance, props, width: number)
	local items = {}
	for i, d in Config.Difficulties do
		items[i] = { name = "Difficulty" .. i, text = d.name, color = tierColor(i), size = 13 }
	end
	local info = UI.Label(parent, "", { TextSize = 12, TextColor3 = C.dim, Font = UI.TEXT, Position = props.Position + UDim2.fromOffset(0, 42), Size = UDim2.fromOffset(width * 3 + 12, 16) })
	local paint = segments(parent, props, items, width, 38, function(i)
		if i > maxDifficulty() then
			Sounds.Play("Error")
			info.Text = string.format("Win %d %s to unlock %s", Config.Difficulty(i).wins, if Config.Difficulty(i).wins == 1 then "time" else "times", Config.Difficulty(i).name)
			info.TextColor3 = C.red
			return
		end
		options.difficulty = i
		changed()
	end)
	table.insert(refreshers, function()
		options.difficulty = math.min(options.difficulty, maxDifficulty())
		local d = Config.Difficulty(options.difficulty)
		info.Text = if options.difficulty == 1 then "The usual rewards" else string.format("Tougher dirt and Hunter   ·   gears x%s   ·   XP x%s", tostring(d.gears), tostring(d.xp))
		info.TextColor3 = C.dim
		paint(options.difficulty, function(i)
			return i > maxDifficulty()
		end)
	end)
end

------------------------------------------------------------------------
-- Side menu
------------------------------------------------------------------------
local function menu()
	local list = New("Frame", { Name = "Menu", BackgroundTransparency = 1, Size = UDim2.fromOffset(200, 320), Parent = Hud.root }, { UI.List("y", 6) })
	UI.OnFit(function(_, inset)
		list.Position = UDim2.fromOffset(16, inset + 110)
	end)
	local badges = {}
	local function item(order: number, name: string, icon: string, text: string, color: Color3, onClick)
		local b = New(
			"TextButton",
			{ Name = name, LayoutOrder = order, AutoButtonColor = false, Text = "", BackgroundColor3 = C.glass, Size = UDim2.fromOffset(if order == 1 then 186 else 168, if order == 1 then 46 else 36), Parent = list },
			{
				UI.Gradient(Color3.new(1, 1, 1), Color3.new(1, 1, 1), 0, NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.05), NumberSequenceKeypoint.new(0.6, 0.25), NumberSequenceKeypoint.new(1, 1) })),
			}
		)
		local edge = New("Frame", { BackgroundColor3 = color, Size = UDim2.new(0, 3, 1, 0), Parent = b })
		local label = New("Frame", { BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Parent = b })
		UI.Label(label, icon, { Position = UDim2.fromOffset(12, 0), Size = UDim2.new(0, 28, 1, 0), TextSize = if order == 1 then 22 else 18, TextXAlignment = Enum.TextXAlignment.Center, TextColor3 = color })
		UI.Label(label, text, { Position = UDim2.fromOffset(48, 0), Size = UDim2.new(1, -48, 1, 0), Font = UI.BLACK, TextSize = if order == 1 then 21 else 15, TextColor3 = if order == 1 then color else C.text })
		b.MouseEnter:Connect(function()
			UI.Tween(label, 0.12, { Position = UDim2.fromOffset(7, 0) })
			UI.Tween(edge, 0.12, { Size = UDim2.new(0, 7, 1, 0) })
			Sounds.Play("Hover")
		end)
		b.MouseLeave:Connect(function()
			UI.Tween(label, 0.15, { Position = UDim2.new() })
			UI.Tween(edge, 0.15, { Size = UDim2.new(0, 3, 1, 0) })
		end)
		b.Activated:Connect(function()
			Sounds.Play("Click")
			onClick()
		end)
		local badge = UI.Label(b, "", {
			Name = "Badge",
			AnchorPoint = Vector2.new(0, 0.5),
			Position = UDim2.new(1, -18, 0.5, 0),
			Size = UDim2.fromOffset(22, 20),
			BackgroundTransparency = 0,
			BackgroundColor3 = C.red,
			Font = UI.BLACK,
			TextSize = 12,
			TextXAlignment = Enum.TextXAlignment.Center,
			Visible = false,
		})
		UI.Corner(1, true).Parent = badge
		badges[name] = badge
	end
	item(1, "Play", "▶", "PLAY", C.cyan, function()
		Windows.Toggle("Servers")
	end)
	item(2, "Workshop", "🔧", "WORKSHOP", C.gold, function()
		Windows.Toggle("Workshop")
	end)
	item(3, "Goals", "🏆", "GOALS", C.green, function()
		Windows.Toggle("Goals")
	end)
	item(4, "Daily", "🎁", "DAILY GIFT", C.orange, function()
		Windows.Toggle("Daily")
	end)
	item(5, "Trails", "✨", "TRAILS", C.violet, function()
		Windows.Toggle("Trails")
	end)
	item(6, "Store", "🛒", "STORE", C.pink, function()
		Windows.Toggle("Store")
	end)
	item(7, "Settings", "⚙", "SETTINGS", C.steel, function()
		Windows.Toggle("Settings")
	end)
	Hud.OnProfile(function(p)
		local upgrades = 0
		for _, def in Config.Workshop do
			local cost = def.cost[(p.workshop[def.id] or 0) + 1]
			if cost and p.gears >= cost then
				upgrades += 1
			end
		end
		local ready = Windows.ReadyGoals(p)
		for name, n in { Workshop = upgrades, Goals = ready, Daily = if p.dailyReady then 1 else 0 } do
			badges[name].Visible = n > 0
			badges[name].Text = if name == "Daily" then "!" else tostring(n)
		end
	end)
	RunService.Heartbeat:Connect(function()
		local k = 0.5 + 0.5 * math.sin(os.clock() * 5)
		for _, b in badges do
			if b.Visible then
				b.BackgroundColor3 = C.red:Lerp(rgb(255, 140, 120), k)
			end
		end
	end)
end

------------------------------------------------------------------------
-- List of parties ("servers")
------------------------------------------------------------------------
local STATE_TEXT = { idle = "FREE", setup = "SETTING UP", open = "OPEN", launch = "LAUNCHING" }
local function servers()
	local w = UI.Window(Hud.windowRoot, "CHOOSE A PARTY", C.cyan, 760, 510)
	local list = New("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 282), Parent = w.body }, { UI.List("y", 6) })
	local rows = {}
	for i = 1, 6 do
		local f = New("Frame", { BackgroundColor3 = C.glass2, BackgroundTransparency = 0.3, Size = UDim2.new(1, 0, 0, 42), LayoutOrder = i, Parent = list }, { UI.Corner(7) })
		local edge = New("Frame", { BackgroundColor3 = C.cyan, Size = UDim2.new(0, 3, 1, -12), Position = UDim2.fromOffset(0, 6), Parent = f })
		UI.Label(f, tostring(i), { Position = UDim2.fromOffset(14, 0), Size = UDim2.new(0, 24, 1, 0), Font = UI.TITLE, TextSize = 18, TextColor3 = C.dim })
		local name = UI.Label(f, "", { Position = UDim2.fromOffset(48, 0), Size = UDim2.new(0, 230, 1, 0), TextSize = 15, TextTruncate = Enum.TextTruncate.AtEnd })
		local tier = UI.Label(f, "", { Position = UDim2.fromOffset(290, 0), Size = UDim2.new(0, 110, 1, 0), TextSize = 13, Font = UI.BLACK })
		local seats = New("Frame", { BackgroundTransparency = 1, Position = UDim2.new(0, 410, 0.5, -7), Size = UDim2.fromOffset(84, 14), Parent = f }, { UI.List("x", 5) })
		local dots = {}
		for k = 1, 4 do
			dots[k] = New("Frame", { Size = UDim2.fromOffset(14, 14), LayoutOrder = k, BackgroundColor3 = C.ink, Parent = seats }, { UI.Corner(4), UI.Stroke(C.line, 1, 0.5) })
		end
		local status = UI.Label(f, "", { Position = UDim2.fromOffset(502, 0), Size = UDim2.new(0, 110, 1, 0), TextSize = 13, TextColor3 = C.dim })
		local join = UI.Button(f, {
			Name = "Join" .. i,
			Text = "JOIN",
			Color = C.green,
			TextSize = 14,
			AnchorPoint = Vector2.new(1, 0.5),
			Position = UDim2.new(1, -8, 0.5, 0),
			Size = UDim2.fromOffset(92, 30),
			OnClick = function()
				local p = parties[i]
				if p and p.state == "idle" then
					party("Host")
				else
					party("Join", i)
				end
				w.Close()
			end,
		})
		rows[i] = function()
			local p = parties[i]
			if not p then
				return
			end
			local color = if p.state == "open" then C.green elseif p.state == "setup" then C.gold elseif p.state == "launch" then C.violet else C.line
			edge.BackgroundColor3 = color
			name.Text = if p.state == "idle" then "Empty square" else p.leaderName .. (if p.friends then "  ·  friends only" else "")
			name.TextColor3 = if p.state == "idle" then C.dim else C.text
			tier.Text = if p.state == "open" or p.state == "launch" then Config.Difficulty(p.difficulty).name else ""
			tier.TextColor3 = tierColor(p.difficulty)
			for k, d in dots do
				d.Visible = p.state ~= "idle" and k <= p.max
				d.BackgroundColor3 = if k <= #p.members then color else C.ink
			end
			status.Text = if p.state == "open" then string.format("starts in %d s", secondsLeft(p)) else STATE_TEXT[p.state]
			local can = (p.state == "open" and #p.members < p.max) or p.state == "idle"
			join.Active = can
			join.Text = if p.state == "idle" then "CREATE" elseif p.state == "open" and #p.members >= p.max then "FULL" else "JOIN"
			UI.Paint(join, if not can then rgb(74, 86, 112) elseif p.state == "idle" then C.cyan else C.green)
		end
	end
	local bottom = New("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 106), Parent = w.body })
	UI.Line(bottom, C.line, { Position = UDim2.fromOffset(0, 0) })
	UI.Label(bottom, "PLAY ALONE", { Position = UDim2.fromOffset(4, 16), Size = UDim2.fromOffset(200, 18), Font = UI.TITLE, TextSize = 14, TextColor3 = C.pink })
	difficultyPicker(bottom, { Position = UDim2.fromOffset(4, 42) }, 128)
	UI.Button(bottom, {
		Name = "Solo",
		Text = "START NOW",
		Color = C.pink,
		TextSize = 18,
		AnchorPoint = Vector2.new(1, 0),
		Position = UDim2.new(1, -4, 0, 36),
		Size = UDim2.fromOffset(230, 50),
		Sound = "Go",
		OnClick = function()
			party("Solo", options.difficulty)
			w.Close()
		end,
	})
	local function refresh()
		for _, fn in rows do
			fn()
		end
	end
	table.insert(refreshers, refresh)
	w.OnOpen = refresh
	task.spawn(function()
		while true do
			task.wait(0.5)
			if w.isOpen then
				refresh()
			end
		end
	end)
	Windows.Servers = w
end

------------------------------------------------------------------------
-- Party panel (standing on a pad)
------------------------------------------------------------------------
local function partyPanel()
	local root = Hud.root
	-- 1. the leader picks the options
	local setup = UI.Panel(root, { Name = "Setup", AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -26), Size = UDim2.fromOffset(620, 232), Visible = false, Active = true }, C.gold)
	UI.Label(setup, "NEW PARTY", { Position = UDim2.fromOffset(20, 12), Size = UDim2.fromOffset(300, 26), Font = UI.TITLE, TextSize = 20, TextColor3 = C.gold })
	UI.Line(setup, C.gold, { Position = UDim2.fromOffset(0, 44) })
	UI.Label(setup, "PLAYERS", { Position = UDim2.fromOffset(20, 62), Size = UDim2.fromOffset(110, 20), TextSize = 13, TextColor3 = C.dim })
	local sizes = {}
	for i = 1, 4 do
		sizes[i] = { name = "Players" .. i, text = if i == 1 then "SOLO" else tostring(i), color = C.cyan, size = if i == 1 then 14 else 18 }
	end
	local paintSize = segments(setup, { Position = UDim2.fromOffset(130, 54) }, sizes, 76, 38, function(i)
		options.max = i
		changed()
	end)
	UI.Label(setup, "DIFFICULTY", { Position = UDim2.fromOffset(20, 114), Size = UDim2.fromOffset(110, 20), TextSize = 13, TextColor3 = C.dim })
	difficultyPicker(setup, { Position = UDim2.fromOffset(130, 104) }, 154)
	local friends
	friends = UI.Button(setup, {
		Name = "Friends",
		Text = "",
		Color = C.violet,
		Ghost = true,
		TextSize = 13,
		Position = UDim2.fromOffset(20, 176),
		Size = UDim2.fromOffset(170, 40),
		OnClick = function()
			options.friends = not options.friends
			changed()
		end,
	})
	UI.Button(setup, {
		Name = "LeaveSetup",
		Text = "LEAVE",
		Color = C.red,
		Ghost = true,
		TextSize = 14,
		Position = UDim2.fromOffset(200, 176),
		Size = UDim2.fromOffset(110, 40),
		OnClick = function()
			party("Leave")
		end,
	})
	UI.Button(setup, {
		Name = "Create",
		Text = "CREATE",
		Color = C.green,
		TextSize = 20,
		AnchorPoint = Vector2.new(1, 0),
		Position = UDim2.new(1, -20, 0, 174),
		Size = UDim2.fromOffset(270, 44),
		Sound = "Go",
		OnClick = function()
			party("Create", { max = options.max, difficulty = options.difficulty, friends = options.friends })
		end,
	})

	-- 2. waiting for the start
	local bar = UI.Panel(root, { Name = "PartyBar", AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -26), Size = UDim2.fromOffset(620, 92), Visible = false, Active = true }, C.green)
	local title = UI.Label(bar, "", { Position = UDim2.fromOffset(18, 10), Size = UDim2.fromOffset(330, 20), TextSize = 15, Font = UI.BLACK })
	local detail = UI.Label(bar, "", { Position = UDim2.fromOffset(18, 30), Size = UDim2.fromOffset(330, 16), TextSize = 12, TextColor3 = C.dim })
	local heads = New("Frame", { BackgroundTransparency = 1, Position = UDim2.fromOffset(18, 50), Size = UDim2.fromOffset(170, 34), Parent = bar }, { UI.List("x", 6) })
	local faces = {}
	for i = 1, 4 do
		faces[i] = New("ImageLabel", { Size = UDim2.fromOffset(34, 34), LayoutOrder = i, BackgroundColor3 = C.glass2, Image = "", Parent = heads }, { UI.Corner(1, true), UI.Stroke(C.green, 1.4, 0.3) })
	end
	local clock =
		UI.Label(bar, "", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.new(0, 372, 0.5, 0), Size = UDim2.fromOffset(90, 60), Font = UI.BLACK, TextSize = 44, TextXAlignment = Enum.TextXAlignment.Center, TextColor3 = C.green })
	local start = UI.Button(bar, {
		Name = "StartNow",
		Text = "START",
		Color = C.green,
		TextSize = 17,
		AnchorPoint = Vector2.new(1, 0.5),
		Position = UDim2.new(1, -16, 0.5, 0),
		Size = UDim2.fromOffset(104, 46),
		Sound = "Go",
		OnClick = function()
			party("Start")
		end,
	})
	local leave = UI.Button(bar, {
		Name = "LeaveParty",
		Text = "LEAVE",
		Color = C.red,
		Ghost = true,
		TextSize = 13,
		AnchorPoint = Vector2.new(1, 0.5),
		Position = UDim2.new(1, -130, 0.5, 0),
		Size = UDim2.fromOffset(76, 40),
		OnClick = function()
			party("Leave")
		end,
	})

	local lastSecond = -1
	local function refresh()
		local p = myParty()
		local leader = p ~= nil and p.leader == me.UserId
		local isSetup = p ~= nil and p.state == "setup" and leader
		if setup.Visible ~= isSetup then
			setup.Visible = isSetup
			if isSetup then
				UI.CloseWindow()
				Sounds.Play("Open")
			end
		end
		bar.Visible = p ~= nil and not isSetup
		paintSize(options.max)
		friends.Text = if options.friends then "FRIENDS ONLY  ✓" else "FRIENDS ONLY  ✕"
		if not p or isSetup then
			return
		end
		for i, f in faces do
			local m = p.members[i]
			f.Visible = i <= math.max(p.max, #p.members)
			f.Image = if m then string.format("rbxthumb://type=AvatarHeadShot&id=%d&w=150&h=150", m.id) else ""
		end
		if p.state == "setup" then
			title.Text = p.leaderName .. "'s party"
			detail.Text = "The leader is choosing the options..."
			clock.Text = "..."
		else
			title.Text = string.format("%s's party   %d / %d", p.leaderName, #p.members, p.max)
			detail.Text = Config.Difficulty(p.difficulty).name .. (if p.max > 1 and #p.members < p.max then "   ·   friends can step into the square" else "")
			clock.Text = if p.state == "launch" then "GO" else tostring(secondsLeft(p))
		end
		start.Visible = leader and p.state == "open" and secondsLeft(p) > Config.Party.startNowSeconds
		leave.Visible = p.state ~= "launch"
	end
	table.insert(refreshers, refresh)
	RunService.Heartbeat:Connect(function()
		local p = myParty()
		if p and p.state == "open" then
			local s = secondsLeft(p)
			if s ~= lastSecond then
				lastSecond = s
				refresh()
				if s <= 5 then
					Sounds.Play(if s == 0 then "Go" else "Beep")
				end
			end
		else
			lastSecond = -1
		end
	end)
end

function LobbyUI.Start()
	Hud.windowRoot = UI.Screen("PartyWindows", 11)

	menu()
	servers()
	partyPanel()
	Net.Get("PartyState").OnClientEvent:Connect(function(list)
		parties = list
		changed()
	end)
	Hud.OnProfile(changed)
end

return LobbyUI
