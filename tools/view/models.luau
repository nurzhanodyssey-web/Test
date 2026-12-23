-- Saves the giant and the monsters in their poses as build/view/<name>.json, on an empty floor.
--   lune run tools/view/models mother Stand Roar run:1.5 ...     (mother | lamplighter | janitor | giant)
--   lune run tools/view/models giant Kneel Stand clean
local fs = require("@lune/fs")
local process = require("@lune/process")
local serde = require("@lune/serde")
local Loader = require("../test/loader")
local roblox = require("@lune/roblox")
local CFrame = require("../test/cframe")

local Rig = Loader.Shared("Rig")
local who = process.args[1] or "mother"
local list = {}
local clean = false
for i = 2, #process.args do
	if process.args[i] == "clean" then
		clean = true
	else
		table.insert(list, process.args[i])
	end
end

local materials, index, rows, lights = {}, {}, {}, {}
local SHAPES = { Block = 0, Ball = 1, Oval = 1, Cylinder = 2, Wedge = 3 }
local function row(shape, material, color, transparency, size, cf)
	local m = material.Name
	if not index[m] then
		table.insert(materials, m)
		index[m] = #materials - 1
	end
	local out = { SHAPES[shape], index[m], math.floor(color.R * 255 + 0.5), math.floor(color.G * 255 + 0.5), math.floor(color.B * 255 + 0.5), transparency, size.X, size.Y, size.Z }
	for _, c in { cf:GetComponents() } do
		table.insert(out, math.floor(c * 1000 + 0.5) / 1000)
	end
	table.insert(rows, out)
end
local V = roblox.Vector3.new
row("Block", roblox.Enum.Material.Asphalt, roblox.Color3.fromRGB(70, 74, 76), 0, V(900, 1, 500), CFrame.new(0, -0.5, 0))

local gap = 62
local function show(def, pose, scale, paint)
	local bones = Rig.Solve(def, pose, scale)
	for _, spec in def.parts do
		local look = paint(spec)
		if look then
			local cf = spec.cf + spec.cf.Position * (scale - 1)
			local at = bones[spec.bone] * cf
			row(spec.shape or "Block", look[2], look[1], spec.transparency or 0, spec.size * scale, at)
			if spec.light then
				local p, c = at.Position, spec.light.color
				table.insert(lights, { p.X, p.Y, p.Z, c:ToHex(), spec.light.range, spec.light.brightness })
			end
		end
	end
end
if who == "giant" then
	local Giant = Loader.Shared("GiantDef")
	gap = 90
	for i, name in list do
		local at = CFrame.new((i - (#list + 1) / 2) * gap, 0, 0)
		local pose = Giant.Poses[name]
		show(Giant, { root = at * pose.root, rot = pose.rot }, 1, function(spec)
			if (spec.kind == "fixed" and not clean) or (spec.kind == "socket" and clean) then
				return nil
			end
			local tone = Giant.Tones[spec.tone]
			return if clean then { tone.clean, tone.cleanMaterial or tone.material } else { tone.dusty, tone.material }
		end)
		if name == "Kneel" then
			for _, z in if clean then {} else Giant.Zones do
				local l = z.lift
				row("Block", roblox.Enum.Material.Neon, roblox.Color3.fromRGB(255, 170, 70), 0.6, V(l.sx, 0.6, l.sz), at * CFrame.new(l.x, l.h, l.z))
			end
		end
	end
else
	local Monsters = Loader.Shared("Monsters")
	local def
	for _, m in Monsters do
		if type(m) == "table" and string.lower(m.id) == who then
			def = m
		end
	end
	print(who, #def.parts, "parts", #def.bones, "bones")
	for i, name in list do
		local root = CFrame.new((i - (#list + 1) / 2) * gap, def.RootHeight, 0)
		local phase = string.match(name, "^run:(.+)")
		local pose = def.Pose(if phase then "Stand" else name, root)
		if phase then
			pose = Rig.Offset(pose, def.RunOffsets(tonumber(phase)))
		elseif name == "Fall" then
			pose = Rig.Offset(def.Pose("Stand", root * CFrame.new(0, -def.RootHeight * 0.76, -20) * Rig.Rot(-(def.FallTilt or 78), 0, 6)), def.FallOffsets(1, 1))
		end
		show(def, pose, 1, function(spec)
			return { spec.color, spec.material }
		end)
	end
end
fs.writeDir("build/view")
fs.writeFile("build/view/model-" .. who .. ".json", serde.encode("json", { materials = materials, parts = rows, lights = lights, texts = {}, beams = {}, mood = { clock = 14, density = 0.3, haze = "8d979a", ambient = "a9b3b8" } }))
print("saved build/view/model-" .. who .. ".json")
