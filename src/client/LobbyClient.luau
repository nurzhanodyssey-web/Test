--!nonstrict
-- The lobby on the client: interface, fly-by over the city, prompts of the stands.
local Players = game:GetService("Players")
local ProximityPromptService = game:GetService("ProximityPromptService")
local TeleportService = game:GetService("TeleportService")
local UserInputService = game:GetService("UserInputService")

local Shared = game:GetService("ReplicatedStorage"):WaitForChild("Shared")
local L = require(Shared.LobbyLayout)
local Net = require(Shared.Net)
local Ambient = require(script.Parent.Ambient)
local Cam = require(script.Parent.Cam)
local Controls = require(script.Parent.Controls)
local Hud = require(script.Parent.Hud)
local LobbyUI = require(script.Parent.LobbyUI)
local Sounds = require(script.Parent.Sounds)
local Travel = require(script.Parent.Travel)
local UI = require(script.Parent.UIKit)
local Windows = require(script.Parent.Windows)

local LobbyClient = {}

local V = Vector3.new
local player = Players.LocalPlayer

-- A short flight: the giant, the pads, then down behind the player's back.
local function flyBy()
	local character = player.Character
	local root = character and character:WaitForChild("HumanoidRootPart", 10)
	if not root then
		return
	end
	Hud.Cinema(true)
	Controls.frozen = true
	local skip = UserInputService.InputBegan:Connect(function(input)
		if input.UserInputType == Enum.UserInputType.MouseButton1 or input.UserInputType == Enum.UserInputType.Touch or input.KeyCode == Enum.KeyCode.Space or input.KeyCode == Enum.KeyCode.ButtonA then
			Cam.Stop()
		end
	end)
	Hud.Title("CLEAN THE GIANT ROBOT", "a dead city  ·  a sleeping giant  ·  something in the fog", UI.C.gold, 4)
	local home = root.CFrame
	Cam.Play({
		{ t = 0, from = V(-16, 7, -70), look = L.Giant + V(0, 74, 0), fov = 64 },
		{ t = 2.6, from = V(-4, 14, -46), look = L.Giant + V(0, 70, 0), fov = 58 },
		{ t = 4.4, from = V(8, 13, 24), look = L.Giant + V(0, 42, 0), fov = 66 },
		{ t = 6, from = home.Position + V(0, 5, 13), look = home.Position + V(0, 2.5, -12), fov = 70 },
	})
	skip:Disconnect()
	Controls.frozen = false
	Hud.Cinema(false)
end

function LobbyClient.Start()
	Hud.Start("Lobby")
	Windows.Start()
	LobbyUI.Start()
	Travel.Start()
	Cam.Start()
	Cam.shakeOn = function()
		return Windows.Shake
	end
	Controls.Start()
	Ambient.Start()
	Hud.OnProfile(function(p)
		Controls.baseSpeed = 16 + 2 * (p.workshop.Run or 0)
	end)
	Controls.On("Key", function(key)
		if key == "P" or key == "M" then
			Windows.Toggle("Servers")
		end
	end)
	ProximityPromptService.PromptTriggered:Connect(function(prompt)
		local name = prompt:GetAttribute("Window")
		if name then
			Windows.Open(name)
		end
	end)
	Net.Get("Ready"):FireServer()

	if not player.Character then
		player.CharacterAdded:Wait()
	end
	player:SetAttribute("Loaded", true)
	Sounds.Music("Lobby")
	local back = TeleportService:GetLocalPlayerTeleportData()
	if not back then
		task.spawn(flyBy)
	end
	task.wait(if back then 1.5 else 7)
	local p = Hud.profile
	if p and p.dailyReady and not UI.IsOpen() and p.runs > 0 then
		Windows.Open("Daily")
	elseif p and p.runs == 0 then
		Hud.Announce("STEP INTO A SQUARE TO PLAY", UI.C.gold, 5)
	end
end

return LobbyClient
