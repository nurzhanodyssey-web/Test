-- Does the team always arrive together? Roblox fails, somebody leaves, an old Roblox version.
--   lune run tools/test/teleport
local process = require("@lune/process")
local roblox = require("@lune/roblox")
local Mock = require("./mock")

Mock.verbose = table.find(process.args, "-v") ~= nil
Mock.Setup({})
local ok = true
local function check(cond, text: string)
	if not cond then
		ok = false
		print("FAIL " .. text)
	end
end

Mock.Players.CharacterAutoLoads = false
local api = { stayed = {} }
Mock.G.api = api
Mock.Run(Mock.TestScript([[
	local Teleports = require(game:GetService("ServerScriptService").Server.Teleports)
	Teleports.Start(function(player, reason)
		api.stayed[player.Name] = reason
	end)
	api.Send = Teleports.Send
]]))
check(api.Send ~= nil, "the module is loaded")

local function player(name: string)
	return (Mock.AddPlayer(name))
end
-- Sends a team; returns the teleport that worked and all the tries.
local function send(team, newWorld: boolean, data, during)
	local tries, done = #Mock.teleportTries, #Mock.teleports
	table.clear(api.stayed)
	Mock.As(Mock.server, function()
		api.Send(team, newWorld, data)
	end)
	if during then
		during()
	end
	Mock.Wait(6)
	local list = {}
	for i = tries + 1, #Mock.teleportTries do
		table.insert(list, Mock.teleportTries[i])
	end
	return Mock.teleports[done + 1], list
end

local anna, boris, clara = player("Anna"), player("Boris"), player("Clara")

-- 1. everything works: one try, an own server, nobody waits for an access code
local go, tries = send({ anna, boris }, true, { difficulty = 2 })
check(#tries == 1 and go ~= nil, "one try is enough")
check(go and go.world and not go.code and Mock.reserved == 0, "a new world has its own id")
check(go and go.data.team == 2 and go.data.difficulty == 2, "the world knows its team")
local first = go and go.world

-- 2. Roblox fails twice: the same server is tried again, the third try goes the old way
Mock.teleportFails = 2
go, tries = send({ anna, boris }, true, { difficulty = 1 })
check(#tries == 3 and go ~= nil, "three tries")
check(tries[1].world ~= first and tries[1].world == tries[2].world, "the same new server for both tries")
check(go and go.code and not go.world and Mock.reserved == 1, "the last try uses an access code")
check(next(api.stayed) == nil, "nobody is told about a failure")

-- 3. Clara leaves between two tries: the others must not be stuck because of her
Mock.teleportFails = 1
go, tries = send({ anna, boris, clara }, true, { difficulty = 1 }, function()
	Mock.Wait(0.5)
	Mock.RemovePlayer(clara)
end)
check(#tries == 2 and go and #go.players == 2 and go.data.team == 2, "the rest of the team goes on")

-- 4. a Roblox version that does not know the new way
Mock.oldRoblox = true
go, tries = send({ anna }, true, { difficulty = 1 })
check(#tries == 1 and go and go.code and not go.world, "an old version gets the access code at once")
Mock.oldRoblox = false

-- 5. back to the lobby: a public server
go, tries = send({ anna }, false, { from = "World" })
check(#tries == 1 and go and not go.world and not go.code and go.data.from == "World", "the lobby is a public server")

-- 6. nothing works: both get the controls back
Mock.teleportFails = 3
go, tries = send({ anna, boris }, true, { difficulty = 1 })
check(#tries == 3 and go == nil, "three tries, then the end")
check(api.stayed.Anna and api.stayed.Boris, "both are told that it did not work")

-- 7. Roblox gives up on Boris after the start: two more tries to the same place, then he stays
send({ anna, boris }, true, { difficulty = 1 })
local options = roblox.Instance.new("TeleportOptions")
options.ReservedServerId = "same"
local service = Mock.game:GetService("TeleportService")
local before = #Mock.teleports
for i = 1, 3 do
	Mock.Fire(service, "TeleportInitFailed", boris, roblox.Enum.TeleportResult.Failure, "test", 1, options)
	Mock.Wait(3)
	if i < 3 then
		local last = Mock.teleports[before + i]
		check(last and #last.players == 1 and last.world == "same", "Boris follows his team, try " .. i)
	end
end
check(#Mock.teleports == before + 2, "two more tries")
check(api.stayed.Boris and not api.stayed.Anna, "Boris gets the controls back, Anna is on her way")

-- 8. the teleport has started but nothing happens: after 40 s the player is free, but only if there is
-- no newer teleport
send({ anna }, true, { difficulty = 1 })
Mock.Wait(20)
check(not api.stayed.Anna, "still waiting")
Mock.Wait(20)
check(api.stayed.Anna ~= nil, "free after 40 seconds")
send({ anna }, true, { difficulty = 1 })
Mock.Wait(30)
send({ anna }, true, { difficulty = 1 })
Mock.Wait(10)
check(not api.stayed.Anna, "the newer teleport is not disturbed")

-- 9. everybody has left
Mock.RemovePlayer(boris)
go, tries = send({ boris }, true, { difficulty = 1 })
check(#tries == 0 and go == nil, "nobody to move")

ok = Mock.Summary() and ok
print(if ok then "ALL OK" else "FAILED")
process.exit(if ok then 0 else 1)
