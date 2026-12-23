--!nonstrict
-- Shown from the first moment until the interface is built and the character stands on the map.
local Players = game:GetService("Players")
local ReplicatedFirst = game:GetService("ReplicatedFirst")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local LoadingScreen = require(script.Parent:WaitForChild("LoadingScreen"))

local player = Players.LocalPlayer
local screen = LoadingScreen.Create("CLEAN THE GIANT", "Loading...")
screen.gui.Parent = player:WaitForChild("PlayerGui")
ReplicatedFirst:RemoveDefaultLoadingScreen()
screen.Set(0.25)

local t0 = os.clock()
local function waitFor(fn, seconds: number)
	while not fn() and os.clock() - t0 < seconds do
		task.wait(0.05)
	end
end
waitFor(function()
	return game:IsLoaded()
end, 25)
screen.Set(0.5, "Clearing the street...")
waitFor(function()
	return ReplicatedStorage:GetAttribute("Mode") ~= nil
end, 30)
screen.Set(0.75, if ReplicatedStorage:GetAttribute("Mode") == "World" then "Something is waking up..." else "Looking for a lamp that works...")
waitFor(function()
	return player:GetAttribute("Loaded") == true -- set by the client script
end, 40)
screen.Set(1, "Ready!")
screen.Close(0.5)
