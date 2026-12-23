-- Exports the real models of the game (the giant in every pose with its dust, the three monsters, the
-- lifts, the tools and the city) to build/view/promo.json. tools/view/promo.html makes the icon, the
-- pictures of the game page and the store icons from it.
--   lune run tools/view/promo
--   lune run tools/view/export lobby      (the street of the lobby, for the picture with friends)
local fs = require("@lune/fs")
local serde = require("@lune/serde")
local Mock = require("../test/mock")

Mock.Setup({ world = true })
Mock.Run(Mock.TestScript([[
	local server = game:GetService("ServerScriptService").Server
	local world = require(server.WorldBuilder).Build(1)
	local zones = require(game:GetService("ReplicatedStorage").Shared.GiantDef).Zones
	for i, z in zones do
		require(server.Lifts).Create(workspace, i, z.lift, Color3.fromRGB(255, 180, 92))
	end
]]))
Mock.Wait(0.2)
local GiantDef = Mock.RequireShared("GiantDef")
local Monsters = Mock.RequireShared("Monsters")
local Rig = Mock.RequireShared("Rig")
local ToolModels = Mock.RequireShared("ToolModels")
local CFrame = Mock.G.CFrame

local SHAPES = { Block = 0, Ball = 1, Oval = 1, Cylinder = 2, Wedge = 3 }
local function r(n: number): number
	return math.floor(n * 1000 + 0.5) / 1000
end
local function numbers(cf)
	local list = {}
	for _, c in { cf:GetComponents() } do
		table.insert(list, r(c))
	end
	return list
end
local function colour(c)
	return { math.floor(c.R * 255 + 0.5), math.floor(c.G * 255 + 0.5), math.floor(c.B * 255 + 0.5) }
end
local function size(v)
	return { r(v.X), r(v.Y), r(v.Z) }
end
-- { shape, material, colour, transparency, size, cframe }
local function row(p, cf)
	local shape = if p:FindFirstChildOfClass("SpecialMesh") then 1 elseif p:IsA("WedgePart") then 3 elseif p:IsA("Part") then SHAPES[p.Shape.Name] or 0 else 0
	return { s = shape, m = p.Material.Name, c = colour(p.Color), t = r(p.Transparency), z = size(p.Size), f = numbers(cf or p.CFrame) }
end

local out = { giant = {}, giantPoses = {}, dirt = {}, moss = {}, monsters = {}, tools = {}, lifts = {}, city = {} }
local world = Mock.workspace:FindFirstChild("World")

-- the giant: every part with its dirty and its clean look
local kneel = Rig.Solve(GiantDef, GiantDef.Poses.Kneel)
local home = {}
for i, spec in GiantDef.parts do
	local tone = GiantDef.Tones[spec.tone]
	home[i] = kneel[spec.bone] * spec.cf
	out.giant[i] = {
		s = SHAPES[spec.shape] or 0,
		z = size(spec.size),
		kind = spec.kind,
		tone = spec.tone,
		bone = spec.bone,
		zone = GiantDef.PartZone(spec),
		dirty = { c = colour(tone.dusty), m = tone.material.Name },
		clean = { c = colour(tone.clean), m = (tone.cleanMaterial or tone.material).Name },
	}
end
for name, pose in GiantDef.Poses do
	local bones = Rig.Solve(GiantDef, pose)
	out.giantPoses[name] = {}
	for i, spec in GiantDef.parts do
		out.giantPoses[name][i] = numbers(bones[spec.bone] * spec.cf)
	end
end
-- dust sticks to its part, so it can follow the giant into every pose
for _, d in world:FindFirstChild("Dirt"):GetChildren() do
	local index = d:GetAttribute("PartIndex")
	local back = home[index]:Inverse()
	local slabs = { row(d, back * d.CFrame) }
	for _, c in d:GetChildren() do
		if c:IsA("BasePart") then
			table.insert(slabs, row(c, back * c.CFrame))
		end
	end
	local at, n = d.CFrame.Position, d.CFrame.RightVector
	local tile = d.CFrame * CFrame.new(-d.Size.X / 2 + 0.05, 0, 0)
	table.insert(out.dirt, {
		p = index - 1, -- JavaScript counts from 0
		zone = d:GetAttribute("Zone"),
		at = { r(at.X), r(at.Y), r(at.Z) },
		n = { r(n.X), r(n.Y), r(n.Z) },
		slabs = slabs,
		tile = { z = { 0.14, r(d.Size.Y * 0.965), r(d.Size.Z * 0.965) }, f = numbers(back * tile) },
	})
end
for _, p in world.Giant:FindFirstChild("Moss"):GetChildren() do
	local best, bestD = nil, math.huge
	for i, spec in GiantDef.parts do
		if spec.kind == "armor" then
			local d = (home[i].Position - p.CFrame.Position).Magnitude
			if d < bestD then
				best, bestD = i, d
			end
		end
	end
	local t = row(p, home[best]:Inverse() * p.CFrame)
	t.p, t.at = best - 1, { r(p.CFrame.X), r(p.CFrame.Y), r(p.CFrame.Z) }
	table.insert(out.moss, t)
end

-- the monsters
for index = 1, 3 do
	local def = Monsters.Get(index)
	local m = { name = def.name, line = def.line, color = colour(def.color), scale = def.Boss, height = def.RootHeight, parts = {}, poses = {} }
	for i, spec in def.parts do
		m.parts[i] = {
			s = SHAPES[spec.shape or "Block"] or 0,
			z = size(spec.size),
			c = colour(spec.color),
			m = (spec.material or Mock.G.Enum.Material.Metal).Name,
			t = spec.transparency or 0,
			bone = spec.bone,
			eye = spec.name == "Eye",
		}
	end
	local root = CFrame.new(0, def.RootHeight, 0)
	local function pose(name: string, p)
		local bones = Rig.Solve(def, p)
		m.poses[name] = {}
		for i, spec in def.parts do
			m.poses[name][i] = numbers(bones[spec.bone] * spec.cf)
		end
	end
	for name in def.poses do
		pose(name, def.Pose(name, root))
	end
	for i = 0, 7 do
		pose("Run" .. i, Rig.Offset(def.Pose("Stand", root), def.RunOffsets(i / 8 * math.pi * 2)))
	end
	out.monsters[def.id] = m
end

for id, model in ToolModels do
	if type(model) == "table" and model.tip then
		local list = {}
		for _, p in model do
			if type(p) == "table" then
				table.insert(list, { s = SHAPES[p[1]] or 0, m = p[5].Name, c = colour(p[4]), t = p[6] or 0, z = size(p[2]), f = numbers(p[3]) })
			end
		end
		out.tools[id] = { tip = model.tip, parts = list }
	end
end

-- the lifts: what stands still and what rides (the platform is in its lowest place)
local lifts = {}
for i, z in GiantDef.Zones do
	local model = Mock.workspace:FindFirstChild("Lift" .. i)
	lifts[model] = true
	local l = { x = z.lift.x, z = z.lift.z, sx = z.lift.sx, sz = z.lift.sz, h = z.lift.h, still = {}, rides = {} }
	for _, d in model:GetDescendants() do
		local base = d:IsA("BasePart") and d:GetAttribute("BaseTransparency") -- the lift is still fading in
		if base and base < 0.98 then
			local part = row(d)
			part.t = r(base)
			table.insert(if d:GetAttribute("LiftId") then l.rides else l.still, part)
		end
	end
	out.lifts[i] = l
end

-- the city, without the giant and the lifts
local function collect(parent)
	for _, d in parent:GetChildren() do
		if not lifts[d] and not (parent == world and (d.Name == "Giant" or d.Name == "Dirt")) then
			if d:IsA("BasePart") and d.ClassName ~= "Terrain" and d.Transparency < 0.98 then
				table.insert(out.city, row(d))
			end
			collect(d)
		end
	end
end
collect(Mock.workspace)

fs.writeDir("build/view")
fs.writeFile("build/view/promo.json", serde.encode("json", out))
print(string.format("promo.json: giant %d parts, %d patches of dust, %d moss, city %d parts", #out.giant, #out.dirt, #out.moss, #out.city))
Mock.Summary()
