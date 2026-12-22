--!nonstrict
-- The part of the screen that is the same everywhere: level, coins and gears, messages,
-- big titles, cinema bars, fades and the red "danger" frame.
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local Shared = game:GetService("ReplicatedStorage"):WaitForChild("Shared")
local Config = require(Shared.Config)
local Net = require(Shared.Net)
local Sounds = require(script.Parent.Sounds)
local UI = require(script.Parent.UIKit)

local Hud = {}

local New, C = UI.New, UI.C
local KIND = {
	info = { C.cyan, "Notify" },
	good = { C.green, "Notify" },
	bad = { C.red, "Error" },
	level = { C.gold, "Level" },
}

local root, front
local listeners = {}

function Hud.OnProfile(fn)
	table.insert(listeners, fn)
	if Hud.profile then
		fn(Hud.profile)
	end
end

------------------------------------------------------------------------
-- Player card: level, XP, counters
------------------------------------------------------------------------
local function playerCard(mode: string)
	local card = New("Frame", { Name = "Card", BackgroundTransparency = 1, Size = UDim2.fromOffset(240, 130), Parent = root })
	UI.OnFit(function(_, inset)
		card.Position = UDim2.fromOffset(16, inset + 8)
	end)
	New("Frame", { Name = "Shade", BackgroundColor3 = C.glass, Position = UDim2.fromOffset(22, 1), Size = UDim2.fromOffset(200, 45), Parent = card }, {
		UI.Gradient(
			Color3.new(1, 1, 1),
			Color3.new(1, 1, 1),
			0,
			NumberSequence.new({
				NumberSequenceKeypoint.new(0, 0.2),
				NumberSequenceKeypoint.new(0.6, 0.4),
				NumberSequenceKeypoint.new(1, 1),
			})
		),
	})
	-- level: a tilted square with the number
	local badge = New("Frame", {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromOffset(22, 22),
		Size = UDim2.fromOffset(31, 31),
		Rotation = 45,
		BackgroundColor3 = C.violet,
		Parent = card,
	}, { UI.Corner(7), UI.Stroke(Color3.fromRGB(226, 208, 255), 1.6, 0.1), UI.Gradient(Color3.new(1, 1, 1), Color3.fromRGB(150, 130, 200), 45) })
	local badgeScale = New("UIScale", { Parent = badge })
	local level = UI.Label(card, "1", { Position = UDim2.fromOffset(0, 8), Size = UDim2.fromOffset(44, 28), Font = UI.BLACK, TextSize = 17, TextXAlignment = Enum.TextXAlignment.Center })
	UI.Stroke(C.ink, 1.5, 0.3, true).Parent = level
	UI.Label(card, Players.LocalPlayer.DisplayName, { Position = UDim2.fromOffset(52, 3), Size = UDim2.fromOffset(170, 18), TextSize = 15, TextTruncate = Enum.TextTruncate.AtEnd }).Name = "PlayerName"
	local xpBar = UI.Bar(card, C.violet, { Position = UDim2.fromOffset(52, 24), Size = UDim2.fromOffset(138, 5) })
	local xpText = UI.Label(card, "", { Position = UDim2.fromOffset(52, 30), Size = UDim2.fromOffset(170, 14), TextSize = 11, TextColor3 = C.dim })
	local y = 54
	if mode == "World" then
		Hud.coins = UI.Counter(card, "coin", { Name = "Coins", Position = UDim2.fromOffset(0, y) })
		y += 37
	end
	Hud.gears = UI.Counter(card, "gear", { Name = "Gears", Position = UDim2.fromOffset(0, y) })
	Hud.card = card

	local lastLevel, lastGears = nil, nil
	Hud.OnProfile(function(p)
		level.Text = tostring(p.level)
		xpBar.Set(p.xpInto / math.max(1, p.xpNeed), lastLevel == nil or p.level ~= lastLevel)
		xpText.Text = string.format("%s / %s XP", Config.FormatNumber(p.xpInto), Config.FormatNumber(p.xpNeed))
		Hud.gears.Set(p.gears, lastGears == nil)
		if lastLevel and p.level > lastLevel then
			badgeScale.Scale = 1.5
			UI.Tween(badgeScale, 0.6, { Scale = 1 }, Enum.EasingStyle.Bounce)
		end
		if lastGears and p.gears > lastGears then
			Sounds.Play("Coins")
		end
		lastLevel, lastGears = p.level, p.gears
	end)
end

------------------------------------------------------------------------
-- Messages
------------------------------------------------------------------------
-- a dark strip that fades out to both sides (behind messages and titles)
local function band(parent: Instance, transparency: number)
	New("Frame", { Name = "Band", BackgroundColor3 = C.ink, BackgroundTransparency = transparency, Size = UDim2.fromScale(1, 1), ZIndex = 0, Parent = parent }, {
		UI.Gradient(Color3.new(1, 1, 1), Color3.new(1, 1, 1), 0, UI.FadeSides),
	})
end

local toasts = {}
local function layoutToasts()
	for i, t in toasts do
		UI.Tween(t.frame, 0.2, { Position = UDim2.new(0.5, 0, 0, Hud.toastY + (i - 1) * 34) })
	end
end
function Hud.Toast(text: string, kind: string?)
	local def = KIND[kind or "info"]
	if not def then
		Hud.Announce(text)
		return
	end
	for _, t in toasts do
		if t.text == text and os.clock() - t.at < 2 then
			return -- the same message is already on the screen
		end
	end
	Sounds.Play(def[2], { gap = 0.1 })
	local frame = New("CanvasGroup", {
		AnchorPoint = Vector2.new(0.5, 0),
		Position = UDim2.new(0.5, 0, 0, Hud.toastY + #toasts * 34 - 12),
		Size = UDim2.fromOffset(470, 30),
		BackgroundTransparency = 1,
		GroupTransparency = 1,
		ZIndex = 30,
		Parent = root,
	})
	band(frame, 0)
	UI.Line(frame, def[1], { Position = UDim2.new(0, 0, 1, -2) })
	UI.Label(frame, text, { Size = UDim2.fromScale(1, 1), TextSize = 15, TextColor3 = def[1]:Lerp(C.text, 0.55), TextXAlignment = Enum.TextXAlignment.Center, TextTruncate = Enum.TextTruncate.AtEnd })
	local toast = { frame = frame, text = text, at = os.clock() }
	table.insert(toasts, toast)
	if #toasts > 3 then
		table.remove(toasts, 1).frame:Destroy()
	end
	UI.Tween(frame, 0.18, { GroupTransparency = 0 })
	layoutToasts()
	task.delay(if kind == "level" then 4.5 else 3, function()
		local i = table.find(toasts, toast)
		if i then
			table.remove(toasts, i)
			UI.Tween(frame, 0.25, { GroupTransparency = 1 })
			layoutToasts()
			task.wait(0.3)
			frame:Destroy()
		end
	end)
end

-- One big line in the upper part of the screen.
local announce = nil
function Hud.Announce(text: string, color: Color3?, seconds: number?)
	if announce then
		announce:Destroy()
	end
	Sounds.Play("Go", { gap = 0.3 })
	local g = New("CanvasGroup", {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.new(0.5, 0, 0, Hud.toastY + 3 * 34 + 38),
		Size = UDim2.fromOffset(860, 60),
		BackgroundTransparency = 1,
		GroupTransparency = 1,
		ZIndex = 31,
		Parent = root,
	})
	band(g, 0.2)
	announce = g
	local c = color or C.gold
	UI.Line(g, c, { Position = UDim2.fromOffset(0, 0) })
	UI.Line(g, c, { Position = UDim2.new(0, 0, 1, -2) })
	UI.Label(g, text, { Position = UDim2.new(0.1, 0, 0, 8), Size = UDim2.new(0.8, 0, 1, -16), Font = UI.BLACK, TextScaled = true, TextColor3 = c, TextXAlignment = Enum.TextXAlignment.Center })
	local s = New("UIScale", { Scale = 1.25, Parent = g })
	UI.Tween(g, 0.2, { GroupTransparency = 0 })
	UI.Tween(s, 0.3, { Scale = 1 }, Enum.EasingStyle.Back)
	task.delay(seconds or 2.8, function()
		if announce ~= g then
			return -- replaced by a newer line
		end
		UI.Tween(g, 0.35, { GroupTransparency = 1 })
		task.wait(0.4)
		if announce == g then
			announce = nil
			g:Destroy()
		end
	end)
end

------------------------------------------------------------------------
-- Cinema: bars, titles, fades, danger frame
------------------------------------------------------------------------
local bars, fade, danger = {}, nil, {}
local titleGroup = nil

local function buildCinema()
	for i, y in { 0, 1 } do
		bars[i] = New("Frame", { AnchorPoint = Vector2.new(0, y), Position = UDim2.fromScale(0, y), Size = UDim2.fromScale(1, 0), BackgroundColor3 = Color3.new(), ZIndex = 5, Parent = front })
	end
	fade = New("Frame", { Name = "Fade", Size = UDim2.fromScale(1, 1), BackgroundColor3 = Color3.new(), BackgroundTransparency = 1, ZIndex = 9, Visible = false, Parent = front })
	for _, d in { { 0, 0, 0.22, 1, 0 }, { 0.78, 0, 0.22, 1, 180 }, { 0, 0, 1, 0.2, 90 }, { 0, 0.8, 1, 0.2, -90 } } do
		table.insert(
			danger,
			New("Frame", { Position = UDim2.fromScale(d[1], d[2]), Size = UDim2.fromScale(d[3], d[4]), BackgroundColor3 = Color3.fromRGB(255, 20, 40), BackgroundTransparency = 1, ZIndex = 2, Parent = front }, {
				UI.Gradient(Color3.new(1, 1, 1), Color3.new(1, 1, 1), d[5], NumberSequence.new(0, 1)),
			})
		)
	end
end

-- Hides the normal interface and closes the cinema bars.
function Hud.Cinema(on: boolean)
	Hud.inCinema = on
	for _, b in bars do
		UI.Tween(b, 0.4, { Size = UDim2.fromScale(1, if on then 0.1 else 0) })
	end
	for _, g in Hud.hideInCinema do
		g.Visible = not on
	end
	if on then
		UI.CloseWindow()
	end
end

function Hud.Title(text: string, sub: string?, color: Color3?, seconds: number?)
	if titleGroup then
		titleGroup:Destroy()
	end
	local g = New("CanvasGroup", {
		AnchorPoint = Vector2.new(0.5, 1),
		Position = UDim2.fromScale(0.5, 0.86),
		Size = UDim2.new(0.9, 0, 0, 104),
		BackgroundTransparency = 1,
		GroupTransparency = 1,
		ZIndex = 8,
		Parent = front,
	})
	titleGroup = g
	band(g, 0.35)
	UI.Label(g, text, { Size = UDim2.new(1, 0, 0, 62), Font = UI.TITLE, TextScaled = true, TextColor3 = color or C.text, TextXAlignment = Enum.TextXAlignment.Center })
	if sub then
		UI.Label(g, sub, { Position = UDim2.fromOffset(0, 68), Size = UDim2.new(1, 0, 0, 24), TextSize = 18, TextColor3 = C.dim, TextXAlignment = Enum.TextXAlignment.Center })
	end
	UI.Tween(g, 0.4, { GroupTransparency = 0 })
	task.delay(seconds or 2.6, function()
		if titleGroup ~= g then
			return
		end
		UI.Tween(g, 0.4, { GroupTransparency = 1 })
		task.wait(0.45)
		if titleGroup == g then
			titleGroup = nil
			g:Destroy()
		end
	end)
end

function Hud.Fade(alpha: number, seconds: number, color: Color3?)
	fade.Visible = true
	fade.BackgroundColor3 = color or Color3.new()
	if seconds <= 0 then
		fade.BackgroundTransparency = 1 - alpha
	else
		UI.Tween(fade, seconds, { BackgroundTransparency = 1 - alpha })
	end
	if alpha <= 0 then
		task.delay(seconds + 0.05, function()
			if fade.BackgroundTransparency > 0.99 then
				fade.Visible = false
			end
		end)
	end
end
function Hud.Flash(color: Color3?, strength: number?, seconds: number?)
	Hud.Fade(strength or 0.7, 0, color or Color3.new(1, 1, 1))
	Hud.Fade(0, seconds or 0.5, color or Color3.new(1, 1, 1))
end

local dangerNow = 0
function Hud.Danger(level: number)
	Hud.dangerLevel = level
end

------------------------------------------------------------------------
-- The Roblox chat sits in the top left corner by default, right over our card: move it down.
local function placeChat(mode: string)
	pcall(function()
		local window = game:GetService("TextChatService"):FindFirstChildOfClass("ChatWindowConfiguration")
		if window and not UI.Touch then
			window.VerticalAlignment = Enum.VerticalAlignment.Bottom
			window.HeightScale = 0.7
			window.WidthScale = 0.8
		end
	end)
	for _, kind in { Enum.CoreGuiType.Backpack, if mode == "World" then Enum.CoreGuiType.PlayerList else nil } do
		pcall(function()
			game:GetService("StarterGui"):SetCoreGuiEnabled(kind, false)
		end)
	end
end

function Hud.Start(mode: string)
	Hud.toastY = if mode == "World" then 128 else 74
	placeChat(mode)
	root = UI.Screen("Hud", 5)
	front = UI.Screen("Cinema", 8, Enum.ScreenInsets.None)
	Hud.root, Hud.front = root, front
	Hud.bars = bars
	Hud.hideInCinema = { root }
	Hud.dangerLevel = 0
	playerCard(mode)
	buildCinema()
	Net.Get("Profile").OnClientEvent:Connect(function(p)
		if p then
			Hud.profile = p
			for _, fn in listeners do
				fn(p)
			end
		end
	end)
	Net.Get("Notify").OnClientEvent:Connect(Hud.Toast)
	RunService.RenderStepped:Connect(function(dt)
		if Hud.coins then
			Hud.coins.Step(dt, Config.FormatNumber)
		end
		Hud.gears.Step(dt, Config.FormatNumber)
		dangerNow += (Hud.dangerLevel - dangerNow) * math.min(1, dt * 5)
		local pulse = dangerNow * (0.72 + 0.28 * math.sin(os.clock() * 7))
		for _, f in danger do
			f.BackgroundTransparency = 1 - math.clamp(pulse, 0, 1) * 0.75
		end
	end)
end

return Hud
