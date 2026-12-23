-- Runs a whole world on the fake Roblox: wait for the team, chase, 8 zones, repair, boss, rewards.
-- Bots talk to the server exactly like the client does (remotes only).
--   lune run tools/test/world            one player
--   lune run tools/test/world 3          three players
--   lune run tools/test/world 1 lose     let the Hunter win
--   lune run tools/test/world 2 hard     the second difficulty, then vote to play again
--   lune run tools/test/world 1 win buy  the items for Robux that work inside a world
local process = require("@lune/process")
local Mock = require("./mock")
local roblox = require("@lune/roblox")
local V3 = roblox.Vector3

local team = tonumber(process.args[1]) or 1
local lose = table.find(process.args, "lose") ~= nil
local hard = table.find(process.args, "hard") ~= nil
Mock.verbose = table.find(process.args, "-v") ~= nil

Mock.Setup({ world = true })
local storage = Mock.game:GetService("ReplicatedStorage")
local ok = true
local function check(cond, text: string)
	if not cond then
		ok = false
		print("FAIL " .. text)
	end
end

local real = os.clock()
Mock.Players.CharacterAutoLoads = false
Mock.Run(Mock.TestScript([[
	local Net = require(game:GetService("ReplicatedStorage").Shared.Net)
	Net.Create(Net.Names)
	require(game:GetService("ServerScriptService").Server.WorldServer).Start()
]]))
print(string.format("world built in %.1f s of real time, %d instances", os.clock() - real, #Mock.workspace:GetDescendants()))

local remotes = storage:FindFirstChild("Remotes")
local bots = {}
local seen = {}
local results = {}
for i = 1, team do
	local id = 9000 + i
	if hard then
		Mock.data["CleanRobot_v1"] = Mock.data["CleanRobot_v1"] or {}
		Mock.data["CleanRobot_v1"]["u_" .. id] = { wins = 1, workshop = { Power = 3, Coins = 2, StartTool = 1 }, xp = 2000 }
	end
	local p, ctx = Mock.AddPlayer("Bot" .. i, { id = id, joinData = { TeleportData = { team = team, difficulty = if hard then 3 else 1 } } })
	local bot = { player = p, ctx = ctx, coins = 0, nextScrub = 0, owned = {}, upgrades = {}, stats = nil }
	table.insert(bots, bot)
	Mock.As(ctx, function()
		remotes.RunUpdate.OnClientEvent:Connect(function(r)
			bot.coins, bot.owned, bot.upgrades, bot.stats, bot.equipped, bot.giant = r.coins, r.owned, r.upgrades, r.stats, r.equipped, r.giant
			bot.dust = r.dust
		end)
		remotes.Hit.OnClientEvent:Connect(function(h)
			bot.coins = h.total
			bot.hits = (bot.hits or 0) + 1
			bot.dust = h.dust or bot.dust
		end)
		remotes.EndScreen.OnClientEvent:Connect(function(e)
			bot.ending = e
		end)
		remotes.Effect.OnClientEvent:Connect(function(name, d)
			seen[name] = (seen[name] or 0) + 1
			if name == "Attack" then
				bot.attack = { kind = d.kind, at = Mock.now, hit = Mock.now + d.time }
			elseif name == "GiantHit" then
				results[d.result] = (results[d.result] or 0) + 1
			end
		end)
		remotes.Notify.OnClientEvent:Connect(function(text)
			bot.lastNotify = text
			bot.notes = (bot.notes or 0) + 1
		end)
		remotes.Ready:FireServer()
	end)
end

local Config = Mock.RequireShared("Config")
local GiantDef = Mock.RequireShared("GiantDef")
local world = Mock.workspace:FindFirstChild("World")
check(world ~= nil, "the world folder exists")

local function buy(bot)
	-- the best tool it can afford, then the cheapest upgrade
	Mock.As(bot.ctx, function()
		for i = #Config.Tools, 1, -1 do
			local t = Config.Tools[i]
			if not bot.owned[t.id] and bot.coins >= t.price then
				remotes.Shop:FireServer("BuyTool", t.id)
				return
			end
		end
		local best, cost = nil, math.huge
		for _, u in Config.Upgrades do
			local lv = bot.upgrades[u.id] or 0
			if lv < u.max then
				local c = Config.UpgradeCost(u, lv)
				if c < cost then
					best, cost = u, c
				end
			end
		end
		if best and bot.coins >= cost * 1.5 then
			remotes.Shop:FireServer("Upgrade", best.id)
		end
	end)
end

local function patches(zone)
	local out = {}
	for _, d in world.Dirt:GetChildren() do
		if d:GetAttribute("Zone") == zone then
			table.insert(out, d)
		end
	end
	return out
end

-- "buy": every item once at its moment, and one at a moment when it cannot be used
-- the station next to the lift, where the dust is sold
local function station(def)
	local x = if def.pylon == "+X" then 1 elseif def.pylon == "-X" then -1 else 0
	local z = if x ~= 0 then 0 elseif def.pylon == "-Z" then -1 else 1
	local half = (if x ~= 0 then def.sx else def.sz) / 2 + 9
	return V3.new(def.x + x * half + z * 4, 3.2, def.z + z * half - x * 4)
end

local buying = table.find(process.args, "buy") ~= nil
local Products = Mock.RequireShared("Products")
local bought, foamAt, foamTime = {}, nil, nil
local function purchase(key: string, name: string)
	if not buying or bought[name] then
		return
	end
	bought[name] = "waiting"
	local d = Mock.data["CleanRobot_v1"] and Mock.data["CleanRobot_v1"].u_9001
	bought[name .. "Gears"] = d and d.gears or 0
	Mock.As(Mock.server, function()
		local r = Mock.receiptHandler({ PlayerId = 9001, ProductId = Products.Item(key).id, PurchaseId = name, CurrencySpent = 1, PlaceIdWherePurchased = 1 })
		bought[name] = r.Name
		bought[name .. "Gave"] = Mock.data["CleanRobot_v1"].u_9001.gears - bought[name .. "Gears"]
	end)
end

local marks = {}
local lastPhase = ""
local lastBuy = 0
local boost = tonumber(process.args[3]) or 1
local function step()
	local phase = Mock.Attr("Phase")
	if phase ~= lastPhase then
		table.insert(marks, string.format("%s at %.0f s", phase, Mock.now))
		lastPhase = phase
		for _, b in bots do
			Mock.WalkTo(b.player, nil)
		end
	end
	if phase == "Chase" then
		purchase("CleanZone", "early")
		for i, b in bots do
			Mock.WalkTo(b.player, V3.new(i * 3 - 6, 0, 80))
		end
	elseif phase == "Clean" then
		local zone = Mock.Attr("Zone")
		local state = Mock.Attr("ZoneState")
		local lift = GiantDef.Zones[zone].lift
		if buying and zone == 1 and state == "dirty" then
			foamAt = foamAt or Mock.now
			purchase("CleanZone", "foam")
			return -- nobody scrubs: only the foam cleans this zone
		elseif buying and foamAt and not foamTime then
			foamTime = Mock.now - foamAt
		end
		if zone == 2 then
			purchase("CoinBoost", "boost")
		end
		if state == "dirty" then
			if Mock.now - lastBuy > 1 then
				lastBuy = Mock.now
				for _, b in bots do
					if b.stats then
						buy(b)
					end
				end
			end
			local list = patches(zone)
			for i, b in bots do
				if b.stats and (b.dust or 0) >= b.stats.tank - 0.01 then
					Mock.Put(b.player, station(lift))
					b.trips = (b.trips or 0) + 1
				elseif b.stats and Mock.now >= b.nextScrub and #list > 0 then
					b.nextScrub = Mock.now + b.stats.cooldown
					local target = list[(i * 7) % #list + 1]
					local c = Mock.characters[b.player]
					if c then
						-- stand on the lift next to the target
						-- (the real client test rides it; here the bot just appears there)
						local at = target.CFrame.Position
						local x = math.clamp(at.X, lift.x - lift.sx / 2 + 1, lift.x + lift.sx / 2 - 1)
						local z = math.clamp(at.Z, lift.z - lift.sz / 2 + 1, lift.z + lift.sz / 2 - 1)
						Mock.Put(b.player, V3.new(x, math.clamp(at.Y, 4, lift.h), z))
					end
					Mock.As(b.ctx, function()
						for _ = 1, boost do
							remotes.Scrub:FireServer(target)
						end
					end)
				end
			end
		elseif state == "repair" then
			for _, d in world.Giant:GetDescendants() do
				if d:IsA("ProximityPrompt") and not d:GetAttribute("Used") then
					d:SetAttribute("Used", true)
					Mock.Fire(d, "Triggered", bots[1].player)
				end
			end
		end
	elseif phase == "Prep" then
		if Mock.now - (Mock.Attr("PhaseEnd") or 0) > -12 then
			for _, b in bots do
				if not b.player:GetAttribute("Cockpit") then
					Mock.Put(b.player, V3.new(0, 3.2, 38))
				end
			end
		end
		if Mock.now - lastBuy > 0.4 then
			lastBuy = Mock.now
			for i, b in bots do
				Mock.As(b.ctx, function()
					local u = Config.GiantUpgrades[math.floor(Mock.now * 2 + i) % #Config.GiantUpgrades + 1]
					if not lose then
						remotes.Shop:FireServer("Giant", u.id)
					end
				end)
			end
		end
	elseif phase == "Victory" and hard then
		for i, b in bots do
			if b.ending and not b.voted then
				b.voted = true
				check(b.ending.difficulty == 2, "difficulty is capped at 2 for one win")
				Mock.As(b.ctx, function()
					remotes.EndChoice:FireServer(if i == 1 then "Harder" else "Again")
				end)
			end
		end
	elseif phase == "Boss" and not lose then
		purchase("RepairGiant", "repair")
		for _, b in bots do
			if Mock.now >= b.nextScrub then
				b.nextScrub = Mock.now + 0.1
				check(b.player:GetAttribute("Cockpit"), "everybody sits in the cockpit")
				local a = b.attack
				local soon = a and Mock.now < a.hit + 0.4
				Mock.As(b.ctx, function()
					local block = soon and a.kind == "Swipe" and Mock.now > a.hit - 0.25
					remotes.Pilot:FireServer("Block", block == true)
					remotes.Pilot:FireServer("Move", if soon and a.kind == "Beam" then 1 else 0, if soon and a.kind == "Stomp" then -1 elseif soon then 0 else 1)
					remotes.Pilot:FireServer("Punch")
					remotes.Pilot:FireServer("Laser")
				end)
			end
		end
	end
end

local ended = Mock.Until(function()
	return #Mock.teleports > 0
end, tonumber(process.args[4]) or 2600, 0.1, step)

if not ended then
	for _, b in bots do
		print("  last note:", b.lastNotify, "stats:", b.stats ~= nil, "hits:", b.hits, "coins:", b.coins)
	end
	for k, n in Mock.remoteLog do
		print("  " .. k .. " " .. n)
	end
end
if hard then
	local tp = Mock.teleports[1]
	check(tp and tp.data and tp.data.team == team and tp.data.difficulty == 2, "the team goes to a new world together")
	check(tp and tp.world ~= nil, "a new server is used")
else
	check(Mock.teleports[1] and not Mock.teleports[1].world and not Mock.teleports[1].code, "back to the lobby")
end
for _, m in marks do
	print("  " .. m)
end
check(ended, "the run ends and the team goes back to the lobby (phase " .. tostring(Mock.Attr("Phase")) .. ", zone " .. tostring(Mock.Attr("Zone")) .. ")")
check(Mock.Attr("ZonesDone") == 8, "all 8 zones are done, got " .. tostring(Mock.Attr("ZonesDone")))
check(Mock.Attr("Phase") == (if lose then "Defeat" else "Victory"), "phase is " .. tostring(Mock.Attr("Phase")))
check(#world.Dirt:GetChildren() == 0, "no dirt left: " .. #world.Dirt:GetChildren())
for _, name in { "Cinematic", "Cleaned", "ZoneStart", "Repaired", "ZoneDone", "GateBreak", "Sold", "Attack", "GiantHit" } do
	check(seen[name], "effect " .. name .. " was sent")
end
if not lose then
	for _, name in { "Punch", "Laser", "BossHit" } do
		check(seen[name], "effect " .. name .. " was sent")
	end
	local line = {}
	for k, n in results do
		table.insert(line, k .. " " .. n / team)
	end
	print("  blows of the monster: " .. table.concat(line, ", "))
end
if buying then
	for _, name in { "early", "foam", "boost", "repair" } do
		check(bought[name] == "PurchaseGranted", name .. " is granted, got " .. tostring(bought[name]))
		-- gears of the same price only for the early one (a few more can come from a new level)
		local gave, price = bought[name .. "Gave"] or -1, 25
		check(if name == "early" then gave >= Products.Item("CleanZone").price else gave >= 0 and gave < price, string.format("%s: %d gears instead of the item", name, gave))
	end
	check(foamTime and foamTime < 8, "the foam cleans the whole zone, seconds: " .. tostring(foamTime))
	check((Mock.Attr("BoostEnd") or 0) > 0, "the coin boost runs")
	check(seen.FoamBomb and seen.GiantHeal, "the foam and the repair are shown")
end
for _, b in bots do
	local e = b.ending
	check(e ~= nil, b.player.Name .. " got the end screen")
	if e then
		print(
			string.format(
				"  %s: won=%s gears=%d xp=%d level %d->%d cleaned=%d coins=%s boss=%s time=%.0f s",
				b.player.Name,
				tostring(e.won),
				e.gears,
				e.xp,
				e.levelBefore,
				e.levelAfter,
				e.cleaned,
				Config.FormatNumber(e.coins),
				Config.FormatNumber(e.bossDamage),
				e.seconds
			)
		)
	end
	local saved = Mock.data["CleanRobot_v1"] and Mock.data["CleanRobot_v1"]["u_" .. b.player.UserId]
	check(saved and saved.gears and saved.gears > 0, "gears were saved")
end
if table.find(process.args, "-r") then
	for k, n in Mock.remoteLog do
		print("  " .. k .. " " .. n)
	end
end
ok = Mock.Summary() and ok
print(string.format("%s  (%.0f s of real time)", if ok then "ALL OK" else "FAILED", os.clock() - real))
process.exit(if ok then 0 else 1)
