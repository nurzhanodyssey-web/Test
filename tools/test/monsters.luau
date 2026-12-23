-- Offline checks of the three monsters: every pose works, feet on the ground, all fields of the fight are there.
-- Run: lune run tools/test/monsters
local Loader = require("./loader")
local roblox = require("@lune/roblox")
local CFrame = roblox.CFrame

local Rig = Loader.Shared("Rig")
local Monsters = Loader.Shared("Monsters")

local failures = 0
local function check(cond, text: string)
	if not cond then
		failures += 1
		print("FAIL " .. text)
	end
end
for i = 1, 3 do
	local def = Monsters.Get(i)
	local bones = {}
	for _, b in def.bones do
		bones[b.name] = true
	end
	for _, spec in def.parts do
		check(bones[spec.bone], def.id .. ": no bone " .. tostring(spec.bone))
	end
	for _, foot in def.Feet do
		check(bones[foot], def.id .. ": no foot " .. foot)
	end
	check(bones[def.Eye[1]] and bones[def.Chest[1]] and bones.Head and bones.Torso, def.id .. ": eye and chest")
	check(def.Boss > 1 and def.Step > 0, def.id .. ": Boss and Step")
	check(def.Style.Swipe and def.Style.Stomp and def.Style.Beam, def.id .. ": Style")
	local function range(pose, scale: number)
		local solved = Rig.Solve(def, pose, scale)
		local low, high = math.huge, -math.huge
		for _, spec in def.parts do
			local cf = solved[spec.bone] * (spec.cf + spec.cf.Position * (scale - 1))
			local half = (math.abs(cf.RightVector.Y) * spec.size.X + math.abs(cf.UpVector.Y) * spec.size.Y + math.abs(cf.LookVector.Y) * spec.size.Z) / 2 * scale
			low, high = math.min(low, cf.Position.Y - half), math.max(high, cf.Position.Y + half)
		end
		return low, high
	end
	for _, scale in { 1, def.Boss } do
		local root = CFrame.new(0, def.RootHeight * scale, 0)
		for _, name in { "Stand", "Roar", "Stomp", "Beam", "SwipeA", "SwipeB" } do
			local low, high = range(def.Pose(name, root, scale), scale)
			print(string.format("%-12s x%.1f %-6s lowest %6.1f highest %6.1f", def.id, scale, name, low, high))
			if name == "Stand" then
				check(math.abs(low) < 1.5 * scale, def.id .. ": the feet are on the ground, lowest " .. low)
			end
			check(low > -9 * scale, def.id .. " " .. name .. ": not in the ground")
		end
	end
	local line = {}
	for k = 0, 7 do
		local low = range(Rig.Offset(def.Pose("Stand", CFrame.new(0, def.RootHeight, 0)), def.RunOffsets(k * math.pi / 4)), 1)
		table.insert(line, string.format("%.1f", low))
	end
	print("  run cycle, lowest: " .. table.concat(line, " "))
end
print(if failures == 0 then "ALL OK" else failures .. " FAILURES")
