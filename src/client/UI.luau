-- Builds the whole HUD in code (no Studio needed).
local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage.Shared.Config)

local UI = {}

local player = Players.LocalPlayer
local FONT = Enum.Font.FredokaOne

local function corner(parent, r)
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, r or 10)
	c.Parent = parent
	return c
end

local function stroke(parent, thickness, color)
	local s = Instance.new("UIStroke")
	s.Thickness = thickness or 2
	s.Color = color or Color3.fromRGB(20, 20, 30)
	s.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	s.Parent = parent
	return s
end

local function label(parent, text, size, color)
	local l = Instance.new("TextLabel")
	l.BackgroundTransparency = 1
	l.Font = FONT
	l.Text = text
	l.TextScaled = true
	l.TextColor3 = color or Color3.new(1, 1, 1)
	l.Size = size or UDim2.fromScale(1, 1)
	local s = Instance.new("UIStroke")
	s.Thickness = 2
	s.Color = Color3.fromRGB(20, 20, 30)
	s.Parent = l
	l.Parent = parent
	return l
end

local function button(parent, text, color)
	local b = Instance.new("TextButton")
	b.AutoButtonColor = true
	b.Font = FONT
	b.Text = text
	b.TextScaled = true
	b.TextColor3 = Color3.new(1, 1, 1)
	b.BackgroundColor3 = color
	corner(b, 10)
	stroke(b, 3)
	local pad = Instance.new("UIPadding")
	pad.PaddingTop = UDim.new(0.15, 0)
	pad.PaddingBottom = UDim.new(0.15, 0)
	pad.PaddingLeft = UDim.new(0.08, 0)
	pad.PaddingRight = UDim.new(0.08, 0)
	pad.Parent = b
	b.TextStrokeTransparency = 0
	b.TextStrokeColor3 = Color3.fromRGB(20, 20, 30)
	b.Parent = parent
	return b
end

local function panel(parent, size, pos, color)
	local f = Instance.new("Frame")
	f.Size = size
	f.Position = pos
	f.BackgroundColor3 = color or Color3.fromRGB(40, 44, 60)
	corner(f, 14)
	stroke(f, 3)
	f.Parent = parent
	return f
end

function UI.Create(callbacks)
	local gui = Instance.new("ScreenGui")
	gui.Name = "CleanRobotHUD"
	gui.ResetOnSpawn = false
	gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling
	gui.Parent = player:WaitForChild("PlayerGui")

	-- Progress bar (top)
	local bar = panel(gui, UDim2.new(0.42, 0, 0, 40), UDim2.new(0.29, 0, 0, 8), Color3.fromRGB(30, 30, 40))
	local fill = Instance.new("Frame")
	fill.Size = UDim2.fromScale(0, 1)
	fill.BackgroundColor3 = Color3.fromRGB(80, 220, 120)
	corner(fill, 14)
	fill.Parent = bar
	local barText = label(bar, "ROBOT #1 — 0% CLEAN")
	barText.ZIndex = 2

	-- Coins (left)
	local coinsPanel = panel(gui, UDim2.new(0, 210, 0, 54), UDim2.new(0, 12, 0.36, 0), Color3.fromRGB(255, 200, 40))
	local coinsText = label(coinsPanel, "0", UDim2.new(1, -20, 1, -10))
	coinsText.Position = UDim2.new(0, 10, 0, 5)
	local multText = label(gui, "", UDim2.new(0, 210, 0, 22), Color3.fromRGB(255, 240, 150))
	multText.Position = UDim2.new(0, 12, 0.36, 58)

	local shopBtn = button(gui, "SHOP", Color3.fromRGB(60, 170, 255))
	shopBtn.Size = UDim2.new(0, 100, 0, 50)
	shopBtn.Position = UDim2.new(0, 12, 0.36, 86)
	local rebirthBtn = button(gui, "REBIRTH", Color3.fromRGB(190, 80, 255))
	rebirthBtn.Size = UDim2.new(0, 100, 0, 50)
	rebirthBtn.Position = UDim2.new(0, 122, 0.36, 86)

	-- Toast & big announcement
	local toast = label(gui, "", UDim2.new(0.5, 0, 0, 30))
	toast.Position = UDim2.new(0.25, 0, 0, 56)
	toast.TextTransparency = 1
	local big = label(gui, "", UDim2.new(0.8, 0, 0, 60), Color3.fromRGB(255, 230, 80))
	big.Position = UDim2.new(0.1, 0, 0.22, 0)
	big.TextTransparency = 1

	-- Shop window
	local shop = panel(gui, UDim2.new(0, 460, 0, 380), UDim2.new(0.5, -230, 0.5, -190))
	shop.Visible = false
	local shopTitle = label(shop, "CLEANING TOOLS", UDim2.new(1, -70, 0, 40))
	shopTitle.Position = UDim2.new(0, 12, 0, 8)
	local closeBtn = button(shop, "X", Color3.fromRGB(230, 70, 70))
	closeBtn.Size = UDim2.new(0, 40, 0, 40)
	closeBtn.Position = UDim2.new(1, -50, 0, 8)
	local list = Instance.new("ScrollingFrame")
	list.Size = UDim2.new(1, -24, 1, -64)
	list.Position = UDim2.new(0, 12, 0, 56)
	list.BackgroundTransparency = 1
	list.BorderSizePixel = 0
	list.ScrollBarThickness = 6
	list.AutomaticCanvasSize = Enum.AutomaticSize.Y
	list.CanvasSize = UDim2.new()
	list.Parent = shop
	local layout = Instance.new("UIListLayout")
	layout.Padding = UDim.new(0, 8)
	layout.Parent = list

	local rows = {}
	for i, def in Config.Tools do
		local row = panel(list, UDim2.new(1, -10, 0, 64), UDim2.new(), Color3.fromRGB(60, 66, 88))
		row.LayoutOrder = i
		local swatch = Instance.new("Frame")
		swatch.Size = UDim2.new(0, 44, 0, 44)
		swatch.Position = UDim2.new(0, 10, 0, 10)
		swatch.BackgroundColor3 = Color3.fromRGB(def.color[1], def.color[2], def.color[3])
		corner(swatch, 22)
		stroke(swatch, 2)
		swatch.Parent = row
		local name = label(row, def.name, UDim2.new(0, 220, 0, 28))
		name.Position = UDim2.new(0, 64, 0, 6)
		name.TextXAlignment = Enum.TextXAlignment.Left
		local stats = label(row, string.format("Power %d · Range %d", def.power, def.range), UDim2.new(0, 220, 0, 20), Color3.fromRGB(190, 220, 255))
		stats.Position = UDim2.new(0, 64, 0, 36)
		stats.TextXAlignment = Enum.TextXAlignment.Left
		local act = button(row, "", Color3.fromRGB(80, 200, 100))
		act.Size = UDim2.new(0, 120, 0, 44)
		act.Position = UDim2.new(1, -130, 0, 10)
		act.MouseButton1Click:Connect(function()
			callbacks.onToolButton(def.id)
		end)
		rows[def.id] = act
	end

	-- Rebirth window
	local reb = panel(gui, UDim2.new(0, 380, 0, 220), UDim2.new(0.5, -190, 0.5, -110))
	reb.Visible = false
	local rebTitle = label(reb, "REBIRTH", UDim2.new(1, -24, 0, 40))
	rebTitle.Position = UDim2.new(0, 12, 0, 10)
	local rebInfo = label(reb, "", UDim2.new(1, -24, 0, 60), Color3.fromRGB(220, 220, 255))
	rebInfo.Position = UDim2.new(0, 12, 0, 56)
	local rebGo = button(reb, "REBIRTH!", Color3.fromRGB(190, 80, 255))
	rebGo.Size = UDim2.new(0, 160, 0, 50)
	rebGo.Position = UDim2.new(0, 20, 1, -66)
	local rebClose = button(reb, "CANCEL", Color3.fromRGB(120, 120, 140))
	rebClose.Size = UDim2.new(0, 160, 0, 50)
	rebClose.Position = UDim2.new(1, -180, 1, -66)

	shopBtn.MouseButton1Click:Connect(function()
		shop.Visible = not shop.Visible
		reb.Visible = false
		callbacks.onClick()
	end)
	closeBtn.MouseButton1Click:Connect(function()
		shop.Visible = false
		callbacks.onClick()
	end)
	rebirthBtn.MouseButton1Click:Connect(function()
		reb.Visible = not reb.Visible
		shop.Visible = false
		callbacks.onClick()
	end)
	rebClose.MouseButton1Click:Connect(function()
		reb.Visible = false
	end)
	rebGo.MouseButton1Click:Connect(function()
		callbacks.onRebirth()
		reb.Visible = false
	end)

	local api = {}

	function api.SetProgress(cleaned, total, level)
		local pct = if total > 0 then cleaned / total else 0
		TweenService:Create(fill, TweenInfo.new(0.3), { Size = UDim2.fromScale(pct, 1) }):Play()
		barText.Text = string.format("ROBOT #%d — %d%% CLEAN", level, math.floor(pct * 100))
	end

	local shownCoins = 0
	function api.SetState(state)
		local target = state.coins
		task.spawn(function()
			local from = shownCoins
			for i = 1, 8 do
				shownCoins = from + (target - from) * i / 8
				coinsText.Text = "$ " .. Config.FormatNumber(shownCoins)
				task.wait(0.02)
			end
			shownCoins = target
			coinsText.Text = "$ " .. Config.FormatNumber(target)
		end)
		local mult = Config.CoinMultiplier(state.rebirths)
		multText.Text = if state.rebirths > 0 then string.format("Rebirths %d · x%.1f coins", state.rebirths, mult) else ""
		for id, act in rows do
			local def = Config.GetTool(id)
			if state.equipped == id then
				act.Text = "EQUIPPED"
				act.BackgroundColor3 = Color3.fromRGB(110, 110, 130)
			elseif state.owned[id] then
				act.Text = "EQUIP"
				act.BackgroundColor3 = Color3.fromRGB(60, 170, 255)
			else
				act.Text = "$ " .. Config.FormatNumber(def.price)
				act.BackgroundColor3 = if state.coins >= def.price then Color3.fromRGB(80, 200, 100) else Color3.fromRGB(160, 70, 70)
			end
		end
		local cost = Config.RebirthCost(state.rebirths)
		rebInfo.Text = string.format(
			"Cost: $%s\nLose coins & tools, get x%.1f coins forever",
			Config.FormatNumber(cost),
			Config.CoinMultiplier(state.rebirths + 1)
		)
	end

	local toastId = 0
	function api.Toast(text, kind)
		toastId += 1
		local id = toastId
		local target = if kind == "big" then big else toast
		target.Text = text
		target.TextColor3 = if kind == "good"
			then Color3.fromRGB(120, 255, 140)
			elseif kind == "bad" then Color3.fromRGB(255, 110, 110)
			elseif kind == "big" then Color3.fromRGB(255, 230, 80)
			else Color3.new(1, 1, 1)
		target.TextTransparency = 0
		task.delay(if kind == "big" then 4 else 2.2, function()
			if id == toastId or kind == "big" then
				TweenService:Create(target, TweenInfo.new(0.5), { TextTransparency = 1 }):Play()
			end
		end)
	end

	function api.CoinPopup(amount)
		local l = label(gui, "+$" .. Config.FormatNumber(amount), UDim2.new(0, 160, 0, 36), Color3.fromRGB(255, 230, 80))
		l.Position = UDim2.new(0, 230, 0.36, 10)
		TweenService:Create(l, TweenInfo.new(1), { Position = UDim2.new(0, 230, 0.36, -40), TextTransparency = 1 }):Play()
		task.delay(1.1, function()
			l:Destroy()
		end)
	end

	return api
end

return UI
