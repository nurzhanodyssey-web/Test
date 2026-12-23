-- Simulates a solo run with a greedy shopper to check pacing. Run: lune run tools/test/economy [teamSize]
local Loader = require("./loader")
local process = require("@lune/process")
local Config = Loader.Shared("Config")

local team = tonumber(process.args[1]) or 1
local EFFICIENCY = 0.55 -- share of time actually scrubbing (aiming, walking, riding lifts)
local TRIP = 9 -- seconds to ride down to the station, sell the dust and come back
local ZONE_OVERHEAD = 12 -- seconds per zone: walk to the lift, ride, repair

local run = { equipped = "Sponge", upgrades = {} }
local coins = 0
local t = 0
local log = {}

local function level(id)
	return run.upgrades[id] or 0
end

local function tryBuy(): boolean
	-- next tool first
	local idx = Config.ToolIndex(run.equipped)
	local nextTool = Config.Tools[idx + 1]
	if nextTool and coins >= nextTool.price then
		coins -= nextTool.price
		run.equipped = nextTool.id
		table.insert(log, string.format("%6.0fs  buy %s", t, nextTool.name))
		return true
	end
	-- save up for the next tool if it is close
	if nextTool and coins >= nextTool.price * 0.6 then
		return false
	end
	local best, bestCost = nil, math.huge
	for _, u in Config.Upgrades do
		local lv = level(u.id)
		if lv < u.max then
			local cost = Config.UpgradeCost(u, lv)
			local weight = if u.id == "Power" or u.id == "Greed" then 1 elseif u.id == "Speed" or u.id == "Splash" then 1.3 else 2
			if cost * weight < bestCost and cost <= coins then
				best, bestCost = u, cost * weight
			end
		end
	end
	if best then
		coins -= Config.UpgradeCost(best, level(best.id))
		run.upgrades[best.id] = level(best.id) + 1
		return true
	end
	return false
end

local plates = {}
for _, d in Loader.Shared("DirtData") do
	plates[d[1]] = (plates[d[1]] or 0) + 1
end
local teamMult = Config.TeamMult(team)
local total = 0
for zi in Config.Zones do
	local hp = Config.ZoneTotalHP(zi) * teamMult / team -- this player's share
	local value = Config.ZoneTotalValue(zi) * teamMult / team
	local perHP = value / hp
	local start = t
	local dustPerHP = plates[zi] * Config.Tank.perPlate / team / hp
	local dust, worth, trips = 0, 0, 0
	while hp > 0 do
		local s = Config.Stats(run, {})
		local hitsPerSec = 1 / s.cooldown * EFFICIENCY
		local critMult = 1 + s.crit * (Config.CritMult - 1)
		local splashMult = 1 + 0.5 * s.splash * 0.6
		local dps = s.power * hitsPerSec * critMult * splashMult + s.drones * s.dronePower / Config.DroneInterval
		local dmg = math.min(hp, dps)
		hp -= dmg
		worth += dmg * perHP * s.coinMult * (1 + s.combo * 0.6)
		dust += dmg * dustPerHP
		t += 1
		if dust >= s.tank or hp <= 0 then
			coins += worth
			dust, worth = 0, 0
			trips += 1
			t += if hp > 0 then TRIP else 0
		end
		while tryBuy() do
		end
	end
	t += ZONE_OVERHEAD
	coins += Config.ZoneClearBonus * Config.ZoneValueMult ^ (zi - 1)
	total += t - start
	local s = Config.Stats(run, {})
	print(string.format("zone %d %-9s %4.0fs  power %7.1f  tool %-7s trips %d coins left %8s", zi, Config.Zones[zi].id, t - start, s.power, run.equipped, trips, Config.FormatNumber(coins)))
end
print(string.format("total cleaning: %.1f min (team %d)", total / 60, team))
local ups = {}
for id, lv in run.upgrades do
	table.insert(ups, id .. "=" .. lv)
end
table.sort(ups)
print("upgrades: " .. table.concat(ups, " "))
for _, line in log do
	print(line)
end
