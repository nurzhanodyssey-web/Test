--!nonstrict
-- All game balance and texts live here: tweak numbers without touching logic.

local Config = {}

Config.GameName = "Clean The Giant Robot"

-- Cleaning tools, in shop order. power = damage per hit, range = studs, cooldown = seconds between hits.
Config.Tools = {
	{ id = "Sponge", name = "Sponge", price = 0, power = 1, range = 15, cooldown = 0.35, color = { 255, 230, 80 }, size = { 1, 0.6, 1.4 } },
	{ id = "Brush", name = "Scrub Brush", price = 120, power = 2, range = 16, cooldown = 0.33, color = { 170, 110, 60 }, size = { 0.8, 0.8, 2.2 } },
	{ id = "Mop", name = "Super Mop", price = 700, power = 5, range = 17, cooldown = 0.3, color = { 90, 170, 255 }, size = { 0.5, 0.5, 4 } },
	{ id = "Hose", name = "Water Hose", price = 3500, power = 12, range = 20, cooldown = 0.28, color = { 60, 200, 90 }, size = { 0.8, 0.8, 3 } },
	{ id = "Washer", name = "Pressure Washer", price = 18000, power = 30, range = 26, cooldown = 0.25, color = { 255, 140, 30 }, size = { 1.2, 1.2, 3.4 } },
	{ id = "Laser", name = "Laser Cleaner", price = 90000, power = 80, range = 34, cooldown = 0.22, color = { 255, 60, 90 }, size = { 0.9, 0.9, 3.8 } },
	{ id = "Nano", name = "Nano Bots", price = 450000, power = 220, range = 45, cooldown = 0.2, color = { 180, 90, 255 }, size = { 1.4, 1.4, 1.4 } },
}

-- Dirt
Config.DirtBaseHP = 6 -- hits for the sponge at ground level on robot #1
Config.DirtBaseValue = 5 -- coins for a patch at ground level
Config.HeightHPBonus = 1 / 50 -- +2% HP per stud of height
Config.HeightValueBonus = 1 / 30 -- +3.3% coins per stud of height
Config.LevelHPMult = 1.5 -- each new robot is dirtier
Config.LevelValueMult = 1.4 -- ... and pays more

-- Robot fully clean
Config.CleanCelebrationSeconds = 12
Config.CleanBonusPerLevel = 150 -- bonus coins to everyone in the world

-- One run (a "world"): clean this many robots in a row, each dirtier than the last.
Config.RunRobots = 3
Config.TeamHPPerExtraPlayer = 0.8 -- dirt HP x(1 + 0.8 per extra teammate): 4 players are not 4x faster
Config.ReturnToLobbySeconds = 20

-- Gears: permanent currency, earned in a world, spent in the lobby workshop.
Config.GearsForPlaying = 3
Config.PatchesPerGear = 12 -- +1 gear for every 12 patches you clean yourself
Config.GearsForWin = 6

-- Lobby portals: index = max team size.
Config.PortalWaitSeconds = 12 -- countdown once someone steps in
Config.PortalFullSeconds = 4 -- countdown once the portal is full

Config.AutosaveSeconds = 60

-- In-run upgrades, bought with coins, reset every world.
Config.Upgrades = {
	{ id = "Power", name = "Muscle", desc = "+20% cleaning power", base = 40, mult = 1.5, max = 25 },
	{ id = "Speed", name = "Fast Hands", desc = "-5% time between scrubs", base = 60, mult = 1.7, max = 10 },
	{ id = "Range", name = "Long Arms", desc = "+2 studs reach", base = 50, mult = 1.6, max = 10 },
	{ id = "Greed", name = "Greed", desc = "+15% coins", base = 80, mult = 1.55, max = 25 },
	{ id = "Crit", name = "Lucky Scrub", desc = "+4% chance of a x4 scrub", base = 150, mult = 1.75, max = 10 },
	{ id = "Drones", name = "Cleaning Drone", desc = "+1 drone that cleans for you", base = 200, mult = 2.0, max = 8 },
}

-- Workshop upgrades, bought with gears, kept forever. cost[i] = price of level i.
Config.Workshop = {
	{ id = "StartTool", name = "Head Start", desc = "Start every world with a better tool", cost = { 5, 15, 40 } },
	{ id = "Power", name = "Strong Arms", desc = "+10% cleaning power", cost = { 3, 6, 10, 15, 25 } },
	{ id = "Coins", name = "Coin Magnet", desc = "+10% coins", cost = { 3, 6, 10, 15, 25 } },
	{ id = "Run", name = "Sneakers", desc = "Run faster", cost = { 2, 4, 7, 11, 16 } },
}
-- Final fight: once the giant is clean it wakes up and the Hunter attacks.
Config.BossBaseHP = 6000 -- x the same team multiplier as the dirt
Config.BossTimeLimit = 180 -- seconds to beat it, or the world is lost
Config.BossWalkInSeconds = 6
Config.BossShockEvery = 7 -- a red shockwave on the ground: jump over it
Config.ShockDamage = 35
Config.GiantAttackEvery = 5 -- your giant's eye laser
Config.GiantBaseDamage = 100
Config.GiantPowerShare = 4 -- laser damage += 4 x everyone's cleaning power: upgrades make your giant stronger
Config.BossSpotCoinShare = 0.3 -- coins per hit on a weak spot = 30% of the damage

Config.DroneInterval = 2 -- seconds between drone scrubs
Config.DronePowerShare = 0.5 -- a drone scrubs at half your power
Config.CritMult = 4

function Config.GetTool(id: string)
	for _, t in Config.Tools do
		if t.id == id then
			return t
		end
	end
	return nil
end

local function find(list, id)
	for _, u in list do
		if u.id == id then
			return u
		end
	end
	return nil
end

function Config.GetUpgrade(id: string)
	return find(Config.Upgrades, id)
end

function Config.GetWorkshop(id: string)
	return find(Config.Workshop, id)
end

function Config.UpgradeCost(def, level: number): number
	return math.floor(def.base * def.mult ^ level)
end

-- Everything that decides how hard you clean, from the run state and the permanent workshop levels.
function Config.Stats(run, workshop)
	local up = run.upgrades or {}
	local ws = workshop or {}
	local def = Config.GetTool(run.equipped) or Config.Tools[1]
	local power = def.power * (1 + 0.2 * (up.Power or 0)) * (1 + 0.1 * (ws.Power or 0))
	return {
		power = power,
		cooldown = def.cooldown * (1 - 0.05 * (up.Speed or 0)),
		range = def.range + 2 * (up.Range or 0),
		coinMult = (1 + 0.15 * (up.Greed or 0)) * (1 + 0.1 * (ws.Coins or 0)),
		crit = 0.04 * (up.Crit or 0),
		drones = up.Drones or 0,
		dronePower = power * Config.DronePowerShare,
		walkSpeed = 16 + 2 * (ws.Run or 0),
	}
end

function Config.FormatNumber(n: number): string
	n = math.floor(n)
	if n >= 1e12 then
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

return Config
