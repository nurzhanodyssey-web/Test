-- Clean The Giant Robot: server entry point.
-- One place does both jobs: a normal server is the LOBBY (plaza with the party pads),
-- a reserved server made by a party is a WORLD where one team plays.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

Players.CharacterAutoLoads = false -- nobody spawns before the map is built

local isWorld = game.PrivateServerId ~= "" and game.PrivateServerOwnerId == 0
-- In Studio, set the Workspace attribute TestMode = "World" to try a world without teleporting.
if RunService:IsStudio() and Workspace:GetAttribute("TestMode") == "World" then
	isWorld = true
end

local Net = require(ReplicatedStorage:WaitForChild("Shared").Net)
Net.Create(Net.Names)
ReplicatedStorage:SetAttribute("Mode", if isWorld then "World" else "Lobby")

if isWorld then
	require(script.Parent.WorldServer).Start()
else
	require(script.Parent.LobbyServer).Start()
end
