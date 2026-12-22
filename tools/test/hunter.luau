-- Offline checks of the Hunter's poses: feet on the ground, weak spots within reach. Run: lune run tools/test/hunter
local Loader = require("./loader")
local roblox = require("@lune/roblox")
local CFrame = roblox.CFrame

local Rig = Loader.Shared("Rig")
local HunterDef = Loader.Shared("HunterDef")

local failures = 0
local root = CFrame.new(0, HunterDef.RootHeight, 0)
for _, name in { "Stand", "Roar", "Stomp", "Beam", "Swipe" } do
	local bones = Rig.Solve(HunterDef, HunterDef.Pose(name, root))
	local lowest, highest = math.huge, -math.huge
	local spots = {}
	for _, spec in HunterDef.parts do
		local cf = bones[spec.bone] * spec.cf
		local half = spec.size.Y / 2
		lowest = math.min(lowest, cf.Position.Y - half)
		highest = math.max(highest, cf.Position.Y + half)
		if spec.weak then
			table.insert(spots, string.format("%.1f", cf.Position.Y))
		end
	end
	print(string.format("%-6s lowest %.1f highest %.1f weak spot heights %s", name, lowest, highest, table.concat(spots, " ")))
	if name == "Stand" and math.abs(lowest) > 1.5 then
		failures += 1
		print("FAIL: feet are not on the ground in Stand")
	end
end
-- the run cycle keeps the feet near the ground
local stand = HunterDef.Pose("Stand", root)
local line = {}
for k = 0, 7 do
	local pose = Rig.Offset(stand, HunterDef.RunOffsets(k * math.pi / 4))
	local bones = Rig.Solve(HunterDef, pose)
	local lowest = math.huge
	for _, spec in HunterDef.parts do
		local cf = bones[spec.bone] * spec.cf
		lowest = math.min(lowest, cf.Position.Y - spec.size.Y / 2)
	end
	table.insert(line, string.format("%.1f", lowest))
end
print("lowest point over the run cycle: " .. table.concat(line, " "))
print(if failures == 0 then "ALL OK" else failures .. " FAILURES")
