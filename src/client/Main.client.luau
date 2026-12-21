-- Clean The Giant Robot: client entry point. The server tells us whether this is the lobby or a world.
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local mode = ReplicatedStorage:GetAttribute("Mode")
while not mode do
	ReplicatedStorage:GetAttributeChangedSignal("Mode"):Wait()
	mode = ReplicatedStorage:GetAttribute("Mode")
end

if mode == "World" then
	require(script.Parent.WorldClient).Start()
else
	require(script.Parent.LobbyClient).Start()
end
