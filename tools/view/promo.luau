-- Exports the real models of the game (giant in every pose, its dirt, the Hunter, the tools, the city)
-- to build/view/promo.json. tools/view/promo.html makes the icon, the thumbnails and the store icons from it.
--   lune run tools/view/promo
local fs = require("@lune/fs")
local serde = require("@lune/serde")
local Mock = require("../test/mock")

Mock.Setup({ world = true })
Mock.Run(Mock.TestScript([[
	local world = require(game:GetService("ServerScriptService").Server.WorldBuilder).Build(1)
	world.folder:SetAttribute("Ready", true)
]]))
Mock.Wait(0.2)
local GiantDef = Mock.RequireShared("GiantDef")
local HunterDef = Mock.RequireShared("Monsters").Get(1)
local Rig = Mock.RequireShared("Rig")
local ToolModels = Mock.RequireShared("ToolModels")
local CFrame = Mock.G.CFrame

local SHAPES = { Block = 0, Ball = 1, Cylinder = 2, Wedge = 3 }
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
	local shape = if p:IsA("WedgePart") then 3 elseif p:IsA("Part") then SHAPES[p.Shape.Name] or 0 else 0
	return { s = shape, m = p.Material.Name, c = colour(p.Color), t = r(p.Transparency), z = size(p.Size), f = numbers(cf or p.CFrame) }
end

local out = { giant = {}, giantPoses = {}, dirt = {}, moss = {}, hunter = {}, hunterPoses = {}, tools = {}, city = {} }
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
		bone = spec.bone,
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
-- dirt sticks to its part, so it can follow the giant into every pose
local dirt = world:FindFirstChild("Dirt")
for _, d in dirt:GetChildren() do
	local index = d:GetAttribute("PartIndex")
	if home[index] then
		local back = home[index]:Inverse()
		local list = { d }
		for _, c in d:GetChildren() do
			if c:IsA("BasePart") then
				table.insert(list, c)
			end
		end
		for _, p in list do
			local t = row(p, back * p.CFrame)
			t.p = index
			table.insert(out.dirt, t)
		end
	end
end
local moss = world.Giant:FindFirstChild("Moss")
for _, p in moss:GetChildren() do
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
	t.p = best
	table.insert(out.moss, t)
end

-- the Hunter
for i, spec in HunterDef.parts do
	out.hunter[i] = { s = SHAPES[spec.shape or "Block"] or 0, z = size(spec.size), c = colour(spec.color), m = (spec.material or Mock.G.Enum.Material.Metal).Name }
end
local root = CFrame.new(0, HunterDef.RootHeight, 0)
local function hunterPose(name: string, pose)
	local bones = Rig.Solve(HunterDef, pose)
	out.hunterPoses[name] = {}
	for i, spec in HunterDef.parts do
		out.hunterPoses[name][i] = numbers(bones[spec.bone] * spec.cf)
	end
end
for _, name in { "Roar", "Stomp", "Beam", "SwipeB", "Stand" } do
	hunterPose(name, HunterDef.Pose(name, root))
end
for i = 0, 7 do
	hunterPose("Run" .. i, Rig.Offset(HunterDef.Pose("Stand", root), HunterDef.RunOffsets(i / 8 * math.pi * 2)))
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

-- the city, without the robots
for _, d in Mock.workspace:GetDescendants() do
	if d:IsA("BasePart") and d.ClassName ~= "Terrain" and d.Transparency < 0.98 and not d:IsDescendantOf(world.Giant) and not d:IsDescendantOf(dirt) and not d:IsDescendantOf(world.Hunter) then
		table.insert(out.city, row(d))
	end
end

fs.writeDir("build/view")
fs.writeFile("build/view/promo.json", serde.encode("json", out))
print(string.format("promo.json: giant %d, dirt %d, moss %d, hunter %d, city %d parts", #out.giant, #out.dirt, #out.moss, #out.hunter, #out.city))
Mock.Summary()
