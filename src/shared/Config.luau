--!nonstrict
-- All game balance and texts live here: tweak numbers without touching logic.

local Config = {}

Config.GameName = "Clean The Giant Robot"

-- Cleaning tools, in shop order. power = damage per hit, range = studs, cooldown = seconds between hits.
Config.Tools = {
	{ id = "Sponge", name = "Sponge", price = 0, power = 1, range = 12, cooldown = 0.35, color = { 255, 230, 80 }, size = { 1, 0.6, 1.4 } },
	{ id = "Brush", name = "Scrub Brush", price = 120, power = 2, range = 13, cooldown = 0.33, color = { 170, 110, 60 }, size = { 0.8, 0.8, 2.2 } },
	{ id = "Mop", name = "Super Mop", price = 700, power = 5, range = 15, cooldown = 0.3, color = { 90, 170, 255 }, size = { 0.5, 0.5, 4 } },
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
Config.CleanCelebrationSeconds = 20
Config.CleanBonusPerLevel = 150 -- bonus coins to everyone online

-- Rebirth
Config.RebirthBaseCost = 250000
Config.RebirthMultStep = 0.5 -- +50% coins per rebirth

Config.AutosaveSeconds = 60

function Config.GetTool(id: string)
	for _, t in Config.Tools do
		if t.id == id then
			return t
		end
	end
	return nil
end

function Config.RebirthCost(rebirths: number): number
	return Config.RebirthBaseCost * (rebirths + 1)
end

function Config.CoinMultiplier(rebirths: number): number
	return 1 + Config.RebirthMultStep * rebirths
end

function Config.FormatNumber(n: number): string
	n = math.floor(n)
	if n >= 1e9 then
		return string.format("%.2fB", n / 1e9)
	elseif n >= 1e6 then
		return string.format("%.2fM", n / 1e6)
	elseif n >= 1e4 then
		return string.format("%.1fK", n / 1e3)
	end
	return tostring(n)
end

return Config
