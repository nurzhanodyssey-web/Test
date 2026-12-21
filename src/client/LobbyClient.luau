-- Lobby client: gears and wins on screen, the workshop window.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local SoundService = game:GetService("SoundService")

local Config = require(ReplicatedStorage.Shared.Config)
local W = require(script.Parent.Widgets)

local LobbyClient = {}

local ICONS = { StartTool = "🧽", Power = "💪", Coins = "💰", Run = "👟" }
local COLORS = {
	StartTool = Color3.fromRGB(255, 220, 80),
	Power = Color3.fromRGB(255, 110, 80),
	Coins = Color3.fromRGB(255, 200, 40),
	Run = Color3.fromRGB(90, 200, 255),
}

function LobbyClient.Start()
	local player = Players.LocalPlayer
	local Remotes = ReplicatedStorage:WaitForChild("Remotes")
	local C = W.Colors

	local click = Instance.new("Sound")
	click.SoundId = "rbxasset://sounds/button.wav"
	click.Volume = 0.5
	click.Parent = SoundService

	local gui = Instance.new("ScreenGui")
	gui.Name = "LobbyHUD"
	gui.ResetOnSpawn = false
	gui.Parent = player:WaitForChild("PlayerGui")

	local title = W.label(gui, "CLEAN THE GIANT ROBOT", UDim2.new(0.5, 0, 0, 44), Color3.fromRGB(255, 220, 90))
	title.Position = UDim2.new(0.25, 0, 0, 10)
	local sub = W.label(gui, "Step into a portal: SOLO or with up to 3 friends", UDim2.new(0.5, 0, 0, 24), C.sub)
	sub.Position = UDim2.new(0.25, 0, 0, 56)

	local _, gearsText = W.pill(gui, "⚙️", C.gear, UDim2.new(0, 12, 0.3, 0))
	local _, winsText = W.pill(gui, "🏆", C.coin, UDim2.new(0, 12, 0.3, 58))

	local shop = W.window(gui, "⚙️  WORKSHOP (forever)", 520, 420, Color3.fromRGB(230, 150, 40))
	local btn = W.button(gui, "⚙️ WORKSHOP", Color3.fromRGB(230, 150, 40), function()
		click:Play()
		shop.Toggle()
	end)
	btn.Size = UDim2.fromOffset(170, 54)
	btn.Position = UDim2.new(0, 12, 0.3, 118)

	local rows = {}
	for i, def in Config.Workshop do
		local r = W.row(shop.list, i, COLORS[def.id] or C.purple, ICONS[def.id])
		r.button.MouseButton1Click:Connect(function()
			click:Play()
			Remotes.BuyWorkshop:FireServer(def.id)
		end)
		rows[def.id] = r
	end

	local toast = W.toaster(gui)
	Remotes.Notify.OnClientEvent:Connect(toast)
	Remotes.OpenWorkshop.OnClientEvent:Connect(function()
		shop.Toggle(true)
	end)

	Remotes.StateUpdate.OnClientEvent:Connect(function(state)
		gearsText.Text = Config.FormatNumber(state.gears)
		winsText.Text = string.format("%d wins", state.wins)
		for id, r in rows do
			local def = Config.GetWorkshop(id)
			local level = state.workshop[id] or 0
			r.name.Text = string.format("%s  (%d/%d)", def.name, level, #def.cost)
			r.desc.Text = def.desc
			local cost = def.cost[level + 1]
			if not cost then
				r.button.Text = "MAX"
				r.button.BackgroundColor3 = C.gray
			else
				r.button.Text = "⚙️ " .. cost
				r.button.BackgroundColor3 = if state.gears >= cost then C.green else C.red
			end
		end
	end)
end

return LobbyClient
