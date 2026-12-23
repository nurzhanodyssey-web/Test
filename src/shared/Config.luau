--!nonstrict
-- All game balance and texts live here: tweak numbers without touching logic.

local Config = {}

Config.GameName = "Clean The Giant Robot"

------------------------------------------------------------------------
-- Cleaning tools (bought with coins inside a world, in shop order).
-- power = damage per scrub, range = reach in studs, cooldown = seconds between scrubs,
-- splash = extra patches hit next to the one you scrub (at half power).
------------------------------------------------------------------------
Config.Tools = {
	{ id = "Sponge", name = "Soap Sponge", price = 0, power = 1, range = 20, cooldown = 0.34, splash = 0, fx = "bubbles", color = { 255, 226, 80 } },
	{ id = "Brush", name = "Scrub Brush", price = 35, power = 2.2, range = 20, cooldown = 0.32, splash = 0, fx = "bubbles", color = { 200, 120, 60 } },
	{ id = "Mop", name = "Super Mop", price = 220, power = 5, range = 21, cooldown = 0.3, splash = 0, fx = "water", color = { 90, 170, 255 } },
	{ id = "Hose", name = "Water Hose", price = 1200, power = 11, range = 23, cooldown = 0.27, splash = 1, fx = "water", color = { 60, 200, 110 } },
	{ id = "Washer", name = "Pressure Washer", price = 6500, power = 25, range = 25, cooldown = 0.25, splash = 1, fx = "water", color = { 255, 150, 40 } },
	{ id = "Steam", name = "Steam Blaster", price = 35000, power = 58, range = 27, cooldown = 0.23, splash = 2, fx = "steam", color = { 225, 235, 250 } },
	{ id = "Laser", name = "Laser Cleaner", price = 180000, power = 135, range = 30, cooldown = 0.21, splash = 2, fx = "laser", color = { 255, 60, 110 } },
	{ id = "Nano", name = "Nano Swarm", price = 950000, power = 320, range = 34, cooldown = 0.19, splash = 3, fx = "nano", color = { 170, 100, 255 } },
}

------------------------------------------------------------------------
-- The giant is cleaned zone by zone. Each zone has its own crane lift that appears
-- next to it and goes away when the zone is clean. Later zones are dirtier and pay more.
------------------------------------------------------------------------
-- Order = the order they are cleaned in. Must match GiantDef.Zones.
Config.Zones = {
	{ id = "LeftLeg", name = "Left Leg", icon = "🦿", repair = "Install the knee gear", repaired = "Knee gear installed!" },
	{ id = "RightLeg", name = "Right Leg", icon = "🦵", repair = "Pump the hydraulics", repaired = "Hydraulics online!" },
	{ id = "Claw", name = "Right Claw", icon = "🖐️", repair = "Fix the claw piston", repaired = "The claws move again!" },
	{ id = "Chest", name = "Chest", icon = "🛡️", repair = "Insert the reactor core", repaired = "Reactor core online!" },
	{ id = "LeftArm", name = "Left Arm", icon = "💪", repair = "Fix the wrist servo", repaired = "Left arm works!" },
	{ id = "RightArm", name = "Right Arm", icon = "🦾", repair = "Charge the shoulder battery", repaired = "Right arm charged!" },
	{ id = "Back", name = "Back", icon = "🔋", repair = "Install the power cell", repaired = "Power cell installed!" },
	{ id = "Head", name = "Head", icon = "🤖", repair = "Reboot the brain", repaired = "Brain online... it moves!" },
}
-- Whole-zone budgets for a solo player (split between the zone's patches).
Config.ZoneBaseHP = 150 -- dirt HP of the first zone
Config.ZoneHPMult = 3.7 -- each next zone is this much tougher
Config.ZoneBaseValue = 140 -- coins in the first zone
Config.ZoneValueMult = 2.8 -- ... and this much richer
Config.ZoneClearBonus = 40 -- coins to everyone when a zone is done (x the zone value multiplier)
Config.TeamHPPerExtraPlayer = 0.8 -- dirt HP x(1 + 0.8 per extra teammate): 4 players are not 4x faster
Config.RepairHoldSeconds = 1.6
-- The dust goes into a tank on your back. A full tank is sold at the station next to the lift.
Config.Tank = {
	base = 100, -- how much fits at the start
	perLevel = 50, -- ... and more with every "Big Tank" upgrade
	perPlate = 10, -- dust on one plate
	plateBonus = 0.15, -- extra for a plate that is completely clean (share of its value)
	dropShare = 0.7, -- the price when the dust is thrown down from the lift
	sellRadius = 11,
	autoFinish = 0.05, -- the last crumbs of a zone fall off by themselves
}

------------------------------------------------------------------------
-- In-run upgrades (coins, reset every world).
------------------------------------------------------------------------
Config.Upgrades = {
	{ id = "Power", name = "Muscle", desc = "+25% cleaning power", icon = "💪", base = 15, mult = 1.42, max = 40 },
	{ id = "Tank", name = "Big Tank", desc = "+50 dust in the tank", icon = "🛢️", base = 25, mult = 1.6, max = 16 },
	{ id = "Speed", name = "Fast Hands", desc = "Scrub 6% faster", icon = "⚡", base = 45, mult = 2.0, max = 10 },
	{ id = "Range", name = "Long Arms", desc = "+2 studs reach", icon = "📏", base = 40, mult = 1.7, max = 8 },
	{ id = "Greed", name = "Greed", desc = "+20% coins", icon = "💰", base = 40, mult = 1.45, max = 40 },
	{ id = "Crit", name = "Lucky Scrub", desc = "+4% chance of a x4 scrub", icon = "🍀", base = 120, mult = 1.95, max = 10 },
	{ id = "Splash", name = "Big Splash", desc = "Each scrub hits 1 more patch nearby", icon = "💦", base = 400, mult = 4.5, max = 4 },
	{ id = "Combo", name = "Combo Master", desc = "Non-stop scrubbing: up to +10% coins per level", icon = "🔥", base = 150, mult = 2.0, max = 10 },
	{ id = "Drones", name = "Cleaning Drone", desc = "+1 drone that cleans for you", icon = "🤖", base = 250, mult = 2.6, max = 8 },
}

-- Giant upgrades (coins, shared by the whole team): they decide the final fight.
-- Anyone can buy them at any time in a world; levels are shared by the team.
Config.GiantUpgrades = {
	{ id = "Laser", name = "Eye Laser", desc = "+15% laser damage, charges faster", icon = "👁️", base = 1500, mult = 1.75, max = 15 },
	{ id = "Armor", name = "Armor Plating", desc = "-8% damage from the monster", icon = "🛡️", base = 2500, mult = 1.8, max = 8 },
	{ id = "Fist", name = "Steel Fists", desc = "+12% punch damage", icon = "👊", base = 1200, mult = 1.8, max = 12 },
	{ id = "Shield", name = "Energy Shield", desc = "Takes one hit for you every 20s", icon = "🔵", base = 12000, mult = 2.4, max = 3 },
	{ id = "Repair", name = "Repair Bots", desc = "Heals the giant during the fight", icon = "🔧", base = 4000, mult = 1.9, max = 6 },
}

-- Workshop (gears, kept forever). cost[i] = price of level i.
Config.Workshop = {
	{ id = "StartTool", name = "Head Start", desc = "Start with a better tool", icon = "🧽", cost = { 5, 15, 40, 90 } },
	{ id = "Power", name = "Strong Arms", desc = "+10% cleaning power", icon = "💪", cost = { 3, 6, 10, 15, 25, 40, 60 } },
	{ id = "Coins", name = "Coin Magnet", desc = "+10% coins", icon = "💰", cost = { 3, 6, 10, 15, 25, 40, 60 } },
	{ id = "Run", name = "Sneakers", desc = "Run faster", icon = "👟", cost = { 2, 4, 7, 11, 16 } },
	{ id = "Drone", name = "Drone Pilot", desc = "Start with a cleaning drone", icon = "🤖", cost = { 20, 60 } },
	{ id = "Luck", name = "Lucky Charm", desc = "+3% crit chance", icon = "🍀", cost = { 4, 8, 14, 22, 35 } },
	{ id = "Core", name = "Giant Core", desc = "+15% giant laser damage", icon = "⚛️", cost = { 5, 10, 18, 30, 50 } },
	{ id = "Gears", name = "Gear Hunter", desc = "+15% gears from worlds", icon = "⚙️", cost = { 8, 16, 30, 50 } },
}

------------------------------------------------------------------------
-- Player level (saved forever)
------------------------------------------------------------------------
Config.XPPerPatch = 1 -- x zone number
Config.XPPerZone = 20
Config.XPForWin = 120
Config.XPForPlaying = 30
Config.GearsPerLevel = 2

function Config.XPForLevel(level: number): number
	return math.floor(60 * level ^ 1.6)
end

-- Gears at the end of a world
Config.GearsForPlaying = 3
Config.GearsPerZone = 1
Config.GearsForWin = 8

------------------------------------------------------------------------
-- Run flow
------------------------------------------------------------------------
Config.Chase = {
	waitForTeam = 20, -- seconds to wait for teammates after the first one arrives
	runBoost = 1.35, -- everybody sprints during the chase
	hunterSpeed = 18.5, -- players run at 21+
	startGap = 70, -- the monster starts this far behind the team
	monsterScale = 1.15,
	catchDistance = 10,
	knockAhead = 45, -- caught players get thrown this far ahead
	maxSeconds = 55,
}
Config.PrepSeconds = 30 -- after the giant wakes up: time to buy giant upgrades
Config.ReturnToLobbySeconds = 25
Config.DroneInterval = 2
Config.DronePowerShare = 0.5
Config.CritMult = 4
Config.ComboWindow = 1.2 -- seconds between scrubs to keep the combo
Config.ComboMax = 50

-- The final fight: the team sits in the giant's head and drives it.
Config.Boss = {
	baseHP = 2000000, -- x the team multiplier
	timeLimit = 240,
	giantMaxHP = 1000,
	-- the giant
	walkSpeed = 24,
	arena = 58, -- how far from the middle it may go
	punchEvery = 0.85, -- every pilot has their own fists
	punchReach = 80, -- from centre to centre
	closest = 56, -- no closer than this
	punchDamage = 6000,
	laserDamage = 45000,
	laserPerPunch = 7, -- the charge goes from 0 to 100
	laserPerSecond = 2.5,
	blockLeft = 0.15, -- what is left of a claw hit behind a block
	blockPart = 0.5, -- ... of a beam or a stomp
	perfect = 0.55, -- a block raised this many seconds before the hit stuns the monster
	stun = 2.4,
	stunDamage = 1.6,
	shieldEvery = 20,
	repairPerLevel = 1.5, -- giant HP per second per level
	droneDamage = 500,
	coinShare = 0.03, -- coins per point of damage
	-- the monster
	distance = 66, -- it likes to stand this far away
	monsterSpeed = 15,
	attackEvery = 4.8, -- shorter on harder levels, see Difficulties
	Swipe = { damage = 75, warn = 1.2, reach = 88 }, -- block it
	Beam = { damage = 95, warn = 1.4, width = 13 }, -- step aside
	Stomp = { damage = 70, warn = 1.25, reach = 80 }, -- step back
}

------------------------------------------------------------------------
-- Lobby parties
------------------------------------------------------------------------
Config.Party = {
	maxPlayers = 4,
	setupSeconds = 25, -- no CREATE pressed: opens with the usual options
	waitSeconds = 30, -- countdown for a team party
	fullSeconds = 4, -- ... once it is full
	soloSeconds = 2, -- a party of 1 goes almost at once
	startNowSeconds = 3, -- the leader pressed START
}

-- Picked by the party leader. wins = how many victories unlock it.
-- Every level has its own monster (see Monsters.luau, the same order).
-- dirt = dirt HP, coins = coins in the dirt, boss = monster HP, damage = its damage, pace = its speed in
-- the fight, gears / xp = rewards.
Config.Difficulties = {
	{ name = "NORMAL", monster = "Rust Mother", color = { 214, 208, 190 }, wins = 0, dirt = 1, coins = 1, boss = 1, damage = 1, pace = 1, gears = 1, xp = 1 },
	{ name = "HARD", monster = "The Lamplighter", color = { 255, 180, 92 }, wins = 1, dirt = 1.8, coins = 1.4, boss = 1.8, damage = 1.25, pace = 1.18, gears = 1.75, xp = 1.5 },
	{ name = "NIGHTMARE", monster = "The Janitor", color = { 232, 84, 62 }, wins = 3, dirt = 3, coins = 2, boss = 3, damage = 1.55, pace = 1.35, gears = 3, xp = 2.5 },
}

------------------------------------------------------------------------
-- Things to come back for
------------------------------------------------------------------------
-- Gears for each day in a row; after the last day it starts again.
Config.Daily = { 3, 4, 5, 6, 8, 10, 20 }

-- Lifetime goals. id = the counter in the profile, tiers = { how much, gears }.
Config.Goals = {
	{ id = "cleaned", name = "Scrubber", desc = "Clean %s dirt patches", tiers = { { 100, 5 }, { 400, 10 }, { 1500, 25 }, { 5000, 60 }, { 20000, 150 } } },
	{ id = "repairs", name = "Mechanic", desc = "Repair %s robot parts", tiers = { { 3, 4 }, { 15, 10 }, { 50, 25 }, { 200, 70 } } },
	{ id = "wins", name = "Champion", desc = "Defeat the monsters %s times", tiers = { { 1, 8 }, { 5, 20 }, { 15, 50 }, { 50, 140 } } },
	{ id = "level", name = "Veteran", desc = "Reach level %s", tiers = { { 5, 6 }, { 10, 12 }, { 20, 30 }, { 35, 70 }, { 50, 120 } } },
	{ id = "coop", name = "Team Player", desc = "Finish %s worlds in a team", tiers = { { 1, 5 }, { 5, 15 }, { 20, 40 }, { 60, 100 } } },
}

-- Trails behind the player, bought with gears (cost 0 = comes with VIP).
Config.Trails = {
	{ id = "Soap", name = "Soap Bubbles", cost = 10, colors = { { 214, 244, 255 }, { 120, 214, 255 } } },
	{ id = "Mint", name = "Fresh Mint", cost = 25, colors = { { 150, 255, 206 }, { 40, 200, 150 } } },
	{ id = "Neon", name = "Neon City", cost = 50, colors = { { 255, 70, 190 }, { 70, 220, 255 } } },
	{ id = "Fire", name = "Afterburner", cost = 90, colors = { { 255, 226, 110 }, { 255, 70, 30 } } },
	{ id = "Galaxy", name = "Galaxy", cost = 150, colors = { { 196, 120, 255 }, { 60, 60, 220 } } },
	{ id = "Gold", name = "Golden", cost = 250, colors = { { 255, 240, 170 }, { 255, 178, 30 } } },
	{ id = "Royal", name = "VIP Royal", cost = 0, vip = true, colors = { { 255, 214, 90 }, { 190, 70, 255 } } },
}

-- What the game passes give (see Products.luau).
Config.Perks = {
	vipCoins = 0.2, -- VIP: +20% coins
	vipGears = 0.2, -- ... and +20% gears
	drones = 2, -- Drone Squad pass
	boostSeconds = 600, -- team coin boost
}

Config.AutosaveSeconds = 60

------------------------------------------------------------------------
-- Helpers
------------------------------------------------------------------------
local function find(list, id)
	for _, u in list do
		if u.id == id then
			return u
		end
	end
	return nil
end

function Config.GetTool(id: string)
	return find(Config.Tools, id)
end

function Config.ToolIndex(id: string): number
	for i, t in Config.Tools do
		if t.id == id then
			return i
		end
	end
	return 1
end

function Config.GetUpgrade(id: string)
	return find(Config.Upgrades, id)
end

function Config.GetGiantUpgrade(id: string)
	return find(Config.GiantUpgrades, id)
end

function Config.GetWorkshop(id: string)
	return find(Config.Workshop, id)
end

function Config.GetZone(id: string)
	return find(Config.Zones, id)
end

function Config.UpgradeCost(def, level: number): number
	return math.floor(def.base * def.mult ^ level)
end

function Config.TeamMult(teamSize: number): number
	return 1 + Config.TeamHPPerExtraPlayer * (math.max(1, teamSize) - 1)
end

-- Total dirt HP / coins of a zone for one player (multiply by TeamMult for a team).
function Config.ZoneTotalHP(zoneIndex: number): number
	return Config.ZoneBaseHP * Config.ZoneHPMult ^ (zoneIndex - 1)
end

function Config.ZoneTotalValue(zoneIndex: number): number
	return Config.ZoneBaseValue * Config.ZoneValueMult ^ (zoneIndex - 1)
end

function Config.Difficulty(index: number?)
	return Config.Difficulties[math.clamp(math.floor(index or 1), 1, #Config.Difficulties)]
end

-- The hardest difficulty a player with this many wins may start.
function Config.MaxDifficulty(wins: number): number
	local best = 1
	for i, d in Config.Difficulties do
		if wins >= d.wins then
			best = i
		end
	end
	return best
end

function Config.GetTrail(id: string)
	return find(Config.Trails, id)
end

function Config.GetGoal(id: string)
	return find(Config.Goals, id)
end

-- The current tier of a goal: { tier, need, gears, ready } or nil when everything is claimed.
function Config.GoalState(goal, claimed: number, value: number)
	local t = goal.tiers[claimed + 1]
	if not t then
		return nil
	end
	return { tier = claimed + 1, need = t[1], gears = t[2], ready = value >= t[1] }
end

-- Everything that decides how hard you clean: the run state, the permanent workshop levels and
-- the game passes (perks = { VIP = true, ... }).
function Config.Stats(run, workshop, perks)
	local up = run.upgrades or {}
	local ws = workshop or {}
	local pass = perks or {}
	local def = Config.GetTool(run.equipped) or Config.Tools[1]
	local power = def.power * (1 + 0.25 * (up.Power or 0)) * (1 + 0.1 * (ws.Power or 0))
	return {
		tool = def.id,
		power = power,
		cooldown = def.cooldown * (1 - 0.06 * (up.Speed or 0)),
		range = def.range + 2 * (up.Range or 0),
		coinMult = (1 + 0.2 * (up.Greed or 0)) * (1 + 0.1 * (ws.Coins or 0)) * (if pass.DoubleCoins then 2 else 1) * (if pass.VIP then 1 + Config.Perks.vipCoins else 1) * (if run.boosted then 2 else 1),
		crit = 0.04 * (up.Crit or 0) + 0.03 * (ws.Luck or 0),
		splash = def.splash + (up.Splash or 0),
		combo = 0.1 * (up.Combo or 0), -- max extra coin multiplier at a full combo
		tank = Config.Tank.base + Config.Tank.perLevel * (up.Tank or 0),
		drones = (up.Drones or 0) + (ws.Drone or 0) + (if pass.DroneSquad then Config.Perks.drones else 0),
		auto = pass.AutoClean == true,
		dronePower = power * Config.DronePowerShare,
		walkSpeed = 16 + 2 * (ws.Run or 0),
	}
end

-- Level from total XP: returns level, xp into this level, xp needed for the next one.
function Config.LevelFromXP(totalXP: number): (number, number, number)
	local level = 1
	local left = totalXP
	while left >= Config.XPForLevel(level) do
		left -= Config.XPForLevel(level)
		level += 1
		if level > 999 then
			break
		end
	end
	return level, left, Config.XPForLevel(level)
end

function Config.FormatNumber(n: number): string
	n = math.floor(n)
	if n >= 1e15 then
		return string.format("%.2fQ", n / 1e15)
	elseif n >= 1e12 then
		return string.format("%.2fT", n / 1e12)
	elseif n >= 1e9 then
		return string.format("%.2fB", n / 1e9)
	elseif n >= 1e6 then
		return string.format("%.2fM", n / 1e6)
	elseif n >= 1e4 then
		return string.format("%.1fK", n / 1e3)
	end
	return tostring(n)
end

function Config.FormatTime(seconds: number): string
	seconds = math.max(0, math.floor(seconds))
	return string.format("%d:%02d", seconds // 60, seconds % 60)
end

-- The person the game belongs to: only they see the trailer mode.
function Config.IsOwner(player: Player): boolean
	return game.CreatorType == Enum.CreatorType.User and game.CreatorId == player.UserId
end

return Config
