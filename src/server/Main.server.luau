-- Clean The Giant Robot: server entry point.
-- One place does both jobs: a normal server is the LOBBY (city + 4 portals),
-- a reserved server made by a portal is a WORLD where one team plays.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local isWorld = game.PrivateServerId ~= "" and game.PrivateServerOwnerId == 0
-- In Studio, set the Workspace attribute TestMode = "World" to try a world without teleporting.
if RunService:IsStudio() and Workspace:GetAttribute("TestMode") == "World" then
	isWorld = true
end

local mode = if isWorld then "World" else "Lobby"
ReplicatedStorage:SetAttribute("Mode", mode)

if isWorld then
	require(script.Parent.WorldServer).Start()
else
	require(script.Parent.LobbyServer).Start()
end
