--!nonstrict
-- RemoteEvents by name. The server creates them, clients wait for them.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Net = {}

local folder: Folder
if RunService:IsServer() then
	folder = ReplicatedStorage:FindFirstChild("Remotes")
	if not folder then
		folder = Instance.new("Folder")
		folder.Name = "Remotes"
		folder.Parent = ReplicatedStorage
	end
else
	folder = ReplicatedStorage:WaitForChild("Remotes")
end

local cache = {}

function Net.Get(name: string): RemoteEvent
	local r = cache[name]
	if r then
		return r
	end
	if RunService:IsServer() then
		r = folder:FindFirstChild(name)
		if not r then
			r = Instance.new("RemoteEvent")
			r.Name = name
			r.Parent = folder
		end
	else
		r = folder:WaitForChild(name)
	end
	cache[name] = r
	return r
end

-- Server: create every remote up front so clients never wait long.
function Net.Create(names: { string })
	for _, n in names do
		Net.Get(n)
	end
end

Net.Names = {
	-- both
	"Ready", -- client -> server: the interface is built, send me everything
	"Notify", -- (text, kind) kind: info | good | bad | big | level
	"Profile", -- saved profile: gears, xp, level, wins, workshop ...
	"Meta", -- client -> server: (action, id, value) Workshop | Daily | Goal | BuyTrail | Trail | Setting
	"Teleporting", -- server -> client: show the loading screen ({ to = "" } hides it)
	-- lobby
	"PartyAction", -- client -> server: (action, args) Create | Start | Leave | Join | Host | Solo
	"PartyState", -- server -> clients: all pads
	-- world
	"Scrub", -- client -> server: (patch)
	"Shop", -- client -> server: (action, id)
	"LiftControl", -- client -> server: (direction)
	"RunUpdate", -- server -> client: personal run state
	"Hit", -- server -> client: results of your scrubs
	"Effect", -- server -> clients: (name, data)
	"Sell", -- client -> server: throw the dust down from the lift
	"Pilot", -- client -> server, from the giant's head: (Move, x, z) | (Block, on) | Punch | Laser
	"EndScreen",
	"EndChoice", -- client -> server: "Again" | "Lobby"; server -> clients: who wants to play again
}

return Net
