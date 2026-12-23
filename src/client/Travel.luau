--!nonstrict
-- Loading screen while Roblox moves the party to another server.
local Players = game:GetService("Players")
local ReplicatedFirst = game:GetService("ReplicatedFirst")
local TeleportService = game:GetService("TeleportService")

local Shared = game:GetService("ReplicatedStorage"):WaitForChild("Shared")
local Config = require(Shared.Config)
local Net = require(Shared.Net)
local LoadingScreen = require(ReplicatedFirst:WaitForChild("First"):WaitForChild("LoadingScreen"))
local Sounds = require(script.Parent.Sounds)

local Travel = {}

function Travel.Start()
	local screen = nil
	Net.Get("Teleporting").OnClientEvent:Connect(function(info)
		if screen then
			screen.Close(0.3)
			screen = nil
		end
		if info.to == "" then
			return
		end
		local world = info.to == "World"
		local status = "The street is quiet again..."
		if world then
			status = string.format("%s  ·  %s", Config.Difficulty(info.difficulty).name, if info.team == 1 then "solo run" else info.team .. " players")
		end
		screen = LoadingScreen.Create(if world then "DON'T STOP RUNNING" else "BACK TO THE CITY", status)
		screen.gui.Parent = Players.LocalPlayer:WaitForChild("PlayerGui")
		pcall(function()
			TeleportService:SetTeleportGui(screen.gui) -- stays on the screen while the new server loads
		end)
		Sounds.Play("Rise")
		local mine = screen
		task.spawn(function()
			for i = 1, 40 do
				if mine.closed then
					return
				end
				mine.Set(0.95 * (1 - 0.92 ^ i))
				task.wait(0.35)
			end
		end)
	end)
end

return Travel
