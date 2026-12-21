-- World HUD: top bar (cleaning / boss), coins and gears, tool shop, upgrades, lift buttons.
local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage.Shared.Config)
local W = require(script.Parent.Widgets)

local UI = {}

local player = Players.LocalPlayer
local C = W.Colors

local UPGRADE_ICONS = { Power = "💪", Speed = "⚡", Range = "📏", Greed = "💰", Crit = "🍀", Drones = "🤖" }
local UPGRADE_COLORS = {
	Power = Color3.fromRGB(255, 110, 80),
	Speed = Color3.fromRGB(255, 220, 60),
	Range = Color3.fromRGB(90, 200, 255),
	Greed = Color3.fromRGB(255, 200, 40),
	Crit = Color3.fromRGB(90, 230, 120),
	Drones = Color3.fromRGB(80, 240, 255),
}

function UI.Create(callbacks)
	local gui = Instance.new("ScreenGui")
	gui.Name = "WorldHUD"
	gui.ResetOnSpawn = false
	gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling
	gui.IgnoreGuiInset = false
	gui.Parent = player:WaitForChild("PlayerGui")

	------------------------------------------------------------------
	-- Top bar
	------------------------------------------------------------------
	local bar = W.panel(gui, UDim2.new(0.46, 0, 0, 46), UDim2.new(0.27, 0, 0, 10), Color3.fromRGB(16, 18, 26), 0.1)
	local fill = Instance.new("Frame")
	fill.Size = UDim2.fromScale(0, 1)
	fill.BackgroundColor3 = Color3.new(1, 1, 1)
	W.corner(fill, 14)
	fill.Parent = bar
	local fillGrad = Instance.new("UIGradient")
	fillGrad.Parent = fill
	local barText = W.label(bar, "GIANT  0% CLEAN", UDim2.new(1, -16, 0.8, 0))
	barText.Position = UDim2.new(0, 8, 0.1, 0)
	barText.ZIndex = 2
	local styles = {
		clean = ColorSequence.new(Color3.fromRGB(70, 220, 120), Color3.fromRGB(60, 210, 255)),
		boss = ColorSequence.new(Color3.fromRGB(255, 60, 60), Color3.fromRGB(255, 150, 40)),
		["end"] = ColorSequence.new(Color3.fromRGB(255, 210, 60), Color3.fromRGB(255, 150, 40)),
	}

	------------------------------------------------------------------
	-- Left: currencies, stats, buttons
	------------------------------------------------------------------
	local _, coinsText = W.pill(gui, "💰", C.coin, UDim2.new(0, 12, 0.3, 0))
	local _, gearsText = W.pill(gui, "⚙️", C.gear, UDim2.new(0, 12, 0.3, 58))
	local statsText = W.label(gui, "", UDim2.fromOffset(260, 20), C.sub)
	statsText.Position = UDim2.new(0, 14, 0.3, 114)
	statsText.TextXAlignment = Enum.TextXAlignment.Left

	local shop = W.window(gui, "🧽  CLEANING TOOLS", 520, 440, C.blue)
	local upgrades = W.window(gui, "⬆️  UPGRADES (this world)", 520, 440, C.purple)

	local shopBtn = W.button(gui, "🧽 TOOLS", C.blue, function()
		callbacks.onClick()
		upgrades.Toggle(false)
		shop.Toggle()
	end)
	shopBtn.Size = UDim2.fromOffset(120, 54)
	shopBtn.Position = UDim2.new(0, 12, 0.3, 142)
	local upBtn = W.button(gui, "⬆️ UPGRADES", C.purple, function()
		callbacks.onClick()
		shop.Toggle(false)
		upgrades.Toggle()
	end)
	upBtn.Size = UDim2.fromOffset(150, 54)
	upBtn.Position = UDim2.new(0, 140, 0.3, 142)
	-- "something is affordable" dot on the upgrades button
	local dot = Instance.new("Frame")
	dot.Size = UDim2.fromOffset(18, 18)
	dot.Position = UDim2.new(1, -8, 0, -8)
	dot.BackgroundColor3 = C.red
	dot.Visible = false
	W.corner(dot, 9)
	W.stroke(dot, 2)
	dot.Parent = upBtn

	-- tool rows
	local toolRows = {}
	for i, def in Config.Tools do
		local r = W.row(shop.list, i, Color3.fromRGB(def.color[1], def.color[2], def.color[3]))
		r.name.Text = def.name
		r.desc.Text = string.format("Power %d  ·  Reach %d", def.power, def.range)
		r.button.MouseButton1Click:Connect(function()
			callbacks.onTool(def.id)
		end)
		toolRows[def.id] = r
	end

	-- upgrade rows
	local upRows = {}
	for i, def in Config.Upgrades do
		local r = W.row(upgrades.list, i, UPGRADE_COLORS[def.id] or C.purple, UPGRADE_ICONS[def.id])
		r.button.MouseButton1Click:Connect(function()
			callbacks.onUpgrade(def.id)
		end)
		upRows[def.id] = r
	end

	------------------------------------------------------------------
	-- Lift buttons (bottom right, only while standing on a lift)
	------------------------------------------------------------------
	local liftPanel = Instance.new("Frame")
	liftPanel.Size = UDim2.fromOffset(110, 250)
	liftPanel.Position = UDim2.new(1, -130, 1, -300)
	liftPanel.BackgroundTransparency = 1
	liftPanel.Visible = false
	liftPanel.Parent = gui
	local liftTitle = W.label(liftPanel, "LIFT", UDim2.new(1, 0, 0, 28), Color3.fromRGB(255, 200, 60))
	local function liftButton(text, y, dir)
		local b = W.button(liftPanel, text, Color3.fromRGB(255, 180, 40))
		b.Size = UDim2.fromOffset(110, 100)
		b.Position = UDim2.fromOffset(0, y)
		b.MouseButton1Down:Connect(function()
			callbacks.onLift(dir)
		end)
		b.MouseButton1Up:Connect(function()
			callbacks.onLift(0)
		end)
		b.MouseLeave:Connect(function()
			callbacks.onLift(0)
		end)
		return b
	end
	liftButton("▲", 32, 1)
	liftButton("▼", 142, -1)
	local liftHint = W.label(liftPanel, "E up · Q down", UDim2.new(1, 0, 0, 18), C.sub)
	liftHint.Position = UDim2.new(0, 0, 1, 2)
	liftTitle.Name = "Title"

	------------------------------------------------------------------
	local api = {}

	function api.SetBar(fraction: number, text: string, style: string)
		TweenService:Create(fill, TweenInfo.new(0.3), { Size = UDim2.fromScale(math.clamp(fraction, 0, 1), 1) }):Play()
		fillGrad.Color = styles[style] or styles.clean
		barText.Text = text
	end

	local shownCoins = 0
	local coinTween = 0
	function api.SetState(state)
		local target = state.coins
		coinTween += 1
		local my = coinTween
		task.spawn(function()
			local from = shownCoins
			for i = 1, 8 do
				if my ~= coinTween then
					return
				end
				shownCoins = from + (target - from) * i / 8
				coinsText.Text = Config.FormatNumber(shownCoins)
				task.wait(0.02)
			end
		end)
		gearsText.Text = Config.FormatNumber(state.gears or 0)
		local s = state.stats
		statsText.Text = string.format(
			"Power %s · Reach %d · Drones %d",
			Config.FormatNumber(s.power),
			s.range,
			s.drones
		)

		for id, r in toolRows do
			local def = Config.GetTool(id)
			if state.equipped == id then
				r.button.Text = "EQUIPPED"
				r.button.BackgroundColor3 = C.gray
			elseif state.owned[id] then
				r.button.Text = "EQUIP"
				r.button.BackgroundColor3 = C.blue
			else
				r.button.Text = "💰 " .. Config.FormatNumber(def.price)
				r.button.BackgroundColor3 = if state.coins >= def.price then C.green else C.red
			end
		end

		local anyAffordable = false
		for id, r in upRows do
			local def = Config.GetUpgrade(id)
			local level = state.upgrades[id] or 0
			r.name.Text = string.format("%s  (Lv %d)", def.name, level)
			r.desc.Text = def.desc
			if level >= def.max then
				r.button.Text = "MAX"
				r.button.BackgroundColor3 = C.gray
			else
				local cost = Config.UpgradeCost(def, level)
				r.button.Text = "💰 " .. Config.FormatNumber(cost)
				local ok = state.coins >= cost
				r.button.BackgroundColor3 = if ok then C.green else C.red
				anyAffordable = anyAffordable or ok
			end
		end
		dot.Visible = anyAffordable
	end

	api.Toast = W.toaster(gui)

	function api.Reward(amount: number, crit: boolean?)
		if amount > 0 then
			W.popup(gui, "+" .. Config.FormatNumber(amount), C.coin, UDim2.new(0, 290, 0.3, 25))
		end
		if crit then
			W.popup(gui, "CRIT x" .. Config.CritMult .. "!", Color3.fromRGB(120, 255, 140), UDim2.new(0.5, 0, 0.45, 0), 48)
		end
	end

	function api.ShowLift(visible: boolean)
		liftPanel.Visible = visible
	end

	return api
end

return UI
