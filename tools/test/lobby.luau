-- The lobby on the fake Roblox: party pads, countdowns, teleports, workshop, gifts, purchases.
--   lune run tools/test/lobby [-v]
local process = require("@lune/process")
local roblox = require("@lune/roblox")
local Mock = require("./mock")
local V3 = roblox.Vector3

Mock.verbose = table.find(process.args, "-v") ~= nil
Mock.Setup({})
local storage = Mock.game:GetService("ReplicatedStorage")
local ok = true
local function check(cond, text: string)
	if not cond then
		ok = false
		print("FAIL " .. text)
	end
end

local Config = Mock.RequireShared("Config")
local L = Mock.RequireShared("LobbyLayout")
local Products = Mock.RequireShared("Products")
-- pretend the products exist (the server has its own copy of the module, so patch the source too)
local real = os.clock()

local bots = {}
local remotes
local function join(name: string, saved, joinData)
	local id = 7000 + #bots
	if saved then
		Mock.data["CleanRobot_v1"] = Mock.data["CleanRobot_v1"] or {}
		Mock.data["CleanRobot_v1"]["u_" .. id] = saved
	end
	local p, ctx = Mock.AddPlayer(name, { id = id, joinData = joinData })
	local bot = { player = p, ctx = ctx, notes = {} }
	table.insert(bots, bot)
	Mock.As(ctx, function()
		remotes = storage:WaitForChild("Remotes")
		remotes:WaitForChild("PartyState").OnClientEvent:Connect(function(list)
			bot.parties = list
		end)
		remotes:WaitForChild("Profile").OnClientEvent:Connect(function(profile)
			bot.profile = profile
		end)
		remotes:WaitForChild("Teleporting").OnClientEvent:Connect(function(info)
			bot.teleporting = info
		end)
		remotes:WaitForChild("Notify").OnClientEvent:Connect(function(text)
			table.insert(bot.notes, text)
		end)
		remotes:WaitForChild("Ready"):FireServer()
	end)
	return bot
end
local function send(bot, name: string, ...)
	local args = table.pack(...)
	Mock.As(bot.ctx, function()
		remotes[name]:FireServer(table.unpack(args, 1, args.n))
	end)
end
local function padPos(id: number)
	local row = math.ceil(id / 2)
	return V3.new(if id % 2 == 1 then -L.PadX else L.PadX, 3.4, L.PadZ[row])
end
local function enter(bot, id: number, dx: number?)
	Mock.Put(bot.player, padPos(id) + V3.new(dx or 0, 0, 0))
end
local function away(bot)
	Mock.Put(bot.player, V3.new(0, 4, 40))
end
local function heard(bot, part: string): boolean
	for _, n in bot.notes do
		if string.find(n, part, 1, true) then
			return true
		end
	end
	return false
end

-- somebody joins before the map is ready
local anna = join("Anna", { gears = 40, wins = 1, runs = 2, cleaned = 450, xp = 3000, workshop = {}, dailyDay = 0 })
for _, s in Mock.serverFolder:GetChildren() do
	if s:IsA("Script") then
		Mock.Run(s)
	end
end
Mock.Wait(1)
check(Mock.Attr("Mode") == "Lobby", "mode is Lobby")
check(anna.player.Character ~= nil, "Anna spawned")
if anna.player.Character then
	local p = anna.player.Character.HumanoidRootPart.CFrame.Position
	check(math.abs(p.X) < 15 and math.abs(p.Z - L.Spawn.Z) < 15, "she stands on the spawn: " .. tostring(p))
end
local boris = join("Boris")
local clara = join("Clara")
local denis = join("Denis")
Mock.Wait(1.5)
check(anna.profile and anna.profile.gears == 40, "profile was loaded")
check(boris.parties and #boris.parties == 6, "six pads")

-- 1. a team of two: setup -> open -> full -> teleport
enter(anna, 1)
Mock.Wait(0.4)
check(anna.parties[1].state == "setup" and anna.parties[1].leader == anna.player.UserId, "Anna leads party 1")
send(anna, "PartyAction", "Create", { max = 2, difficulty = 3, friends = false })
Mock.Wait(0.4)
check(anna.parties[1].state == "open" and anna.parties[1].max == 2, "party is open for 2")
check(anna.parties[1].difficulty == 2, "difficulty is limited by the wins, got " .. anna.parties[1].difficulty)
Mock.Wait(3)
enter(boris, 1, 3)
Mock.Wait(0.3)
check(#anna.parties[1].members == 2, "Boris joined")
enter(clara, 1, -3)
Mock.Wait(0.3)
check(#anna.parties[1].members == 2 and heard(clara, "full"), "Clara is refused: full")
away(clara)
local t0 = Mock.now
Mock.Until(function()
	return #Mock.teleports == 1
end, 15, 0.1)
check(#Mock.teleports == 1, "the full party is teleported")
print(string.format("  full party starts %.1f s after it is full", Mock.now - t0))
local tp = Mock.teleports[1]
if tp then
	check(#tp.players == 2 and tp.data.team == 2 and tp.data.difficulty == 2, "teleport data")
	check(tp.world ~= nil and tp.code == nil, "the team gets its own server")
	check(anna.teleporting and anna.teleporting.to == "World", "the loading screen is shown")
end
Mock.Wait(4)
check(clara.parties[1].state == "idle", "pad 1 is free again")
Mock.RemovePlayer(anna.player)
Mock.RemovePlayer(boris.player)
check(Mock.data["CleanRobot_v1"]["u_7000"].gears == 40, "Anna's save is intact")

-- 2. solo party: very fast
enter(clara, 4)
Mock.Wait(0.3)
send(clara, "PartyAction", "Create", { max = 1, difficulty = 1 })
t0 = Mock.now
Mock.Until(function()
	return #Mock.teleports == 2
end, 10, 0.1)
check(#Mock.teleports == 2, "solo party is teleported")
check(tp and Mock.teleports[2] and Mock.teleports[2].world ~= tp.world, "every party gets another server")
print(string.format("  solo party starts %.1f s after CREATE", Mock.now - t0))
check(Mock.now - t0 < 4, "solo start is fast")
Mock.RemovePlayer(clara.player)

-- 3. leaving, leadership, friends only
local eva = join("Eva")
Mock.Wait(0.5)
enter(denis, 2)
Mock.Wait(0.2)
enter(eva, 2, 2)
Mock.Wait(0.3)
check(denis.parties[2].leader == denis.player.UserId and #denis.parties[2].members == 2, "Denis leads, Eva waits")
send(denis, "PartyAction", "Leave")
Mock.Wait(0.4)
check(denis.parties[2].leader == eva.player.UserId, "Eva is the new leader")
local dp = denis.player.Character.HumanoidRootPart.CFrame.Position
check(math.abs(dp.X - L.PadX) > L.PadHalf, "Denis was moved off the pad")
Mock.friends = false
send(eva, "PartyAction", "Create", { max = 4, difficulty = 1, friends = true })
Mock.Wait(0.3)
enter(denis, 2, -2)
Mock.Wait(0.6)
check(#denis.parties[2].members == 1 and heard(denis, "friends"), "Denis is not a friend: refused")
away(denis)
Mock.Wait(0.3)
send(eva, "PartyAction", "Leave")
Mock.Wait(0.3)
check(denis.parties[2].state == "idle", "empty party disappears")

-- 4. server list: host, join, start now
send(eva, "PartyAction", "Host")
Mock.Wait(0.4)
local mine = nil
for _, p in eva.parties do
	if p.leader == eva.player.UserId then
		mine = p
	end
end
check(mine and mine.state == "setup", "HOST puts Eva on a free pad")
if mine then
	send(eva, "PartyAction", "Create", { max = 4, difficulty = 1 })
	Mock.Wait(0.3)
	send(denis, "PartyAction", "Join", mine.id)
	Mock.Wait(0.4)
	check(#eva.parties[mine.id].members == 2, "JOIN brings Denis to the pad")
	send(eva, "PartyAction", "Start")
	-- the first two tries fail: the lobby must retry by itself
	Mock.teleportFails = 2
	Mock.Until(function()
		return #Mock.teleports == 3
	end, 15, 0.1)
	check(#Mock.teleports == 3 and #Mock.teleports[3].players == 2, "START works and survives teleport errors")
	-- Roblox could not move Denis: retry, then give up
	local options = roblox.Instance.new("TeleportOptions")
	for _ = 1, 3 do
		Mock.Fire(Mock.game:GetService("TeleportService"), "TeleportInitFailed", denis.player, roblox.Enum.TeleportResult.Failure, "test", 1, options)
		Mock.Wait(3)
	end
	check(denis.teleporting and denis.teleporting.to == "", "the loading screen goes away after a failure")
end

-- 5. solo button without a pad, nobody presses CREATE
send(denis, "PartyAction", "Solo", 1)
Mock.Wait(2)
check(Mock.teleports[#Mock.teleports].data.team == 1, "SOLO goes straight into a world")
local finn = join("Finn", { gears = 40, wins = 0, runs = 0, cleaned = 450, xp = 0, workshop = {}, dailyDay = 0 })
Mock.Wait(0.5)
enter(finn, 5)
Mock.Wait(Config.Party.setupSeconds + 1)
check(finn.parties[5].state == "open", "the party opens by itself")
away(finn)
Mock.Wait(0.5)

-- 6. meta: workshop, gift, goals, trails, settings
send(finn, "Meta", "Workshop", "Run")
Mock.Wait(0.3)
check(finn.profile.workshop.Run == 1 and finn.profile.gears == 40 - Config.GetWorkshop("Run").cost[1], "workshop level bought")
check(finn.player.Character.Humanoid.WalkSpeed == 18, "faster shoes work at once")
local g = finn.profile.gears
check(finn.profile.dailyReady, "gift is ready")
send(finn, "Meta", "Daily")
Mock.Wait(0.3)
check(finn.profile.gears == g + Config.Daily[1] and not finn.profile.dailyReady, "gift of day 1")
send(finn, "Meta", "Daily")
Mock.Wait(0.3)
check(finn.profile.gears == g + Config.Daily[1], "only one gift a day")
Mock.timeShift = 86400
send(finn, "Meta", "Daily")
Mock.Wait(0.3)
check(finn.profile.dailyStreak == 2, "day 2 of the streak")
g = finn.profile.gears
send(finn, "Meta", "Goal", "cleaned")
Mock.Wait(0.3)
send(finn, "Meta", "Goal", "cleaned")
Mock.Wait(0.3)
send(finn, "Meta", "Goal", "cleaned")
Mock.Wait(0.3)
check(finn.profile.goals.cleaned == 2 and finn.profile.gears == g + 15, "two goal tiers claimed, got " .. tostring(finn.profile.goals.cleaned))
g = finn.profile.gears
send(finn, "Meta", "BuyTrail", "Soap")
Mock.Wait(0.3)
check(finn.profile.trail == "Soap" and finn.profile.gears == g - 10, "trail bought")
check(finn.player.Character.HumanoidRootPart:FindFirstChildOfClass("Trail") ~= nil, "trail is on the character")
send(finn, "Meta", "Trail", "Royal")
Mock.Wait(0.3)
check(finn.profile.trail == "Soap", "VIP trail needs the pass")
send(finn, "Meta", "Setting", "music", 0.4)
Mock.Wait(0.3)
check(finn.profile.settings.music == 0.4, "setting saved")
for _, bad in { { "Workshop", "Nope" }, { "Goal", "" }, { "BuyTrail", "Royal" }, { "Setting", "hack", 1 }, { "Trail", 5 } } do
	send(finn, "Meta", bad[1], bad[2], bad[3])
	Mock.Wait(0.2)
end

-- 7. a purchase of gears (ids are 0 in the repository, so use the receipt handler directly)
g = finn.profile.gears
local result
Mock.As(Mock.server, function()
	result = Mock.receiptHandler({ PlayerId = finn.player.UserId, ProductId = 12345, PurchaseId = "p1", CurrencySpent = 25, PlaceIdWherePurchased = 1 })
end)
Mock.Wait(0.5)
check(result == roblox.Enum.ProductPurchaseDecision.NotProcessedYet, "unknown product is not granted")
for _, item in Products.Items do
	check(item.price > 0 and item.name ~= "", "product " .. item.key .. " has a price and a name")
end

Mock.RemovePlayer(finn.player)
Mock.Wait(0.5)
local saved = Mock.data["CleanRobot_v1"]["u_" .. finn.player.UserId]
check(saved and saved.trail == "Soap" and saved.settings.music == 0.4, "profile was saved on leave")

-- 8. people who come back from a world are welcome; but if Roblox brought somebody here instead of a new
-- world, the next team is sent in the old way
local greta = join("Greta", nil, { TeleportData = { from = "World" } })
Mock.Wait(0.5)
send(greta, "PartyAction", "Solo", 1)
Mock.Wait(3)
check(not heard(greta, "wrong server") and Mock.teleports[#Mock.teleports].world ~= nil, "Greta is back and plays again")
Mock.RemovePlayer(greta.player)
local hugo = join("Hugo", nil, { TeleportData = { team = 1, difficulty = 1 } })
Mock.Wait(0.5)
check(heard(hugo, "wrong server"), "Hugo knows why he is in the lobby")
send(hugo, "PartyAction", "Solo", 1)
Mock.Wait(3)
local last = Mock.teleports[#Mock.teleports]
check(last.players[1] == hugo.player and last.code ~= nil and not last.world, "Hugo gets his world in the old way")

if table.find(process.args, "-r") then
	for k, n in Mock.remoteLog do
		print("  " .. k .. " " .. n)
	end
end
ok = Mock.Summary() and ok
print(string.format("%s  (%.0f s of real time)", if ok then "ALL OK" else "FAILED", os.clock() - real))
process.exit(if ok then 0 else 1)
