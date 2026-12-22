--!nonstrict
-- The Hunter: a tall, thin black robot on reverse knees with one red eye and blade arms.
-- It chases the team at the start of a world and comes back for the final fight.
-- Built on the same bone rig as the giant, so clients can animate its run and attacks.
-- Faces +Z in its own frame.
local Rig = require(script.Parent.Rig)

local HunterDef = {}

local V = Vector3.new
local R = Rig.Rot
local M = Enum.Material

local BLACK = Color3.fromRGB(58, 62, 77)
local BLACK2 = Color3.fromRGB(94, 102, 125)
local STEEL = Color3.fromRGB(200, 204, 212)
local RED = Color3.fromRGB(255, 34, 34)
local DARKRED = Color3.fromRGB(120, 10, 14)

HunterDef.bones = {
	{ name = "Pelvis", joint = CFrame.identity },
	{ name = "Torso", parent = "Pelvis", joint = CFrame.new(0, 3, 0) },
	{ name = "Head", parent = "Torso", joint = CFrame.new(0, 16, 5) },
	{ name = "ArmL", parent = "Torso", joint = CFrame.new(-8.5, 12, 3) },
	{ name = "ForearmL", parent = "ArmL", joint = CFrame.new(0, -12, 0) },
	{ name = "ArmR", parent = "Torso", joint = CFrame.new(8.5, 12, 3) },
	{ name = "ForearmR", parent = "ArmR", joint = CFrame.new(0, -12, 0) },
	{ name = "ThighL", parent = "Pelvis", joint = CFrame.new(-6, -2, 0) },
	{ name = "ShinL", parent = "ThighL", joint = CFrame.new(0, -18, 0) },
	{ name = "FootL", parent = "ShinL", joint = CFrame.new(0, -20, 0) },
	{ name = "ThighR", parent = "Pelvis", joint = CFrame.new(6, -2, 0) },
	{ name = "ShinR", parent = "ThighR", joint = CFrame.new(0, -18, 0) },
	{ name = "FootR", parent = "ShinR", joint = CFrame.new(0, -20, 0) },
}

local parts = {}
HunterDef.parts = parts

local function add(bone, shape, size, pos, rot, color, material, extra)
	local spec = {
		bone = bone,
		shape = shape,
		size = size,
		cf = CFrame.new(pos) * (rot or CFrame.identity),
		color = color,
		material = material or M.Metal,
	}
	if extra then
		for k, v in extra do
			spec[k] = v
		end
	end
	table.insert(parts, spec)
	return spec
end
local function box(bone, size, pos, rot, color, material, extra)
	return add(bone, "Block", size, pos, rot, color, material, extra)
end
local function ball(bone, d, pos, color, material, extra)
	return add(bone, "Ball", V(d, d, d), pos, nil, color, material, extra)
end

-- Pelvis
box("Pelvis", V(11, 5, 7), V(0, 0, 0), nil, BLACK2)
for _, s in { -1, 1 } do
	ball("Pelvis", 4.4, V(s * 6, -2, 0), BLACK)
end
-- Torso: spine, hunched chest, back spikes, red slits
box("Torso", V(5, 8, 5), V(0, 4, -0.5), R(14, 0, 0), BLACK)
box("Torso", V(15, 10, 10), V(0, 12, 2.5), R(20, 0, 0), BLACK)
box("Torso", V(12, 6, 8), V(0, 17, 3.8), R(30, 0, 0), BLACK2)
for i = 0, 4 do
	add("Torso", "Block", V(1.2, 3.5 - i * 0.3, 2.4), V(0, 18 - i * 3, -2.6 - i * 0.2), R(-35, 0, 0), BLACK2, M.Metal)
end
for _, s in { -1, 1 } do
	box("Torso", V(0.6, 6, 1.2), V(s * 7.6, 12, 4.5), R(20, 0, 0), RED, M.Neon)
	box("Torso", V(4, 1.2, 6), V(s * 7, 16.5, 3), R(0, 0, s * 20), BLACK2)
end
-- burning core behind the ribs, plated shoulders with spikes
ball("Torso", 5.2, V(0, 11.6, 6.2), RED, M.Neon)
for i = 0, 2 do
	box("Torso", V(11 - i * 1.4, 0.9, 1.4), V(0, 14.4 - i * 2.4, 8.3 - i * 0.7), R(20, 0, 0), BLACK2)
end
for _, s in { -1, 1 } do
	box("Torso", V(7, 1.4, 8.5), V(s * 9.6, 18.6, 2.6), R(8, 0, s * 26), BLACK)
	box("Torso", V(7.2, 0.5, 8.7), V(s * 9.3, 17.8, 2.6), R(8, 0, s * 26), DARKRED, M.Neon)
	for k = 0, 2 do
		box("Torso", V(0.9, 4.6 - k * 0.7, 0.9), V(s * (8 + k * 2.1), 21.6 - k * 1.1, 1 + k * 0.6), R(-14, 0, s * (14 + k * 9)), STEEL)
	end
	-- exhaust pipes on the back
	add("Torso", "Cylinder", V(9, 2, 2), V(s * 4, 17, -4.6), R(0, 0, 90) * R(0, -24, 0), BLACK2, M.CorrodedMetal)
	ball("Torso", 1.5, V(s * 4, 21.4, -6.4), Color3.fromRGB(255, 120, 40), M.Neon)
end
-- Head with the red eye
box("Head", V(6.5, 5, 8), V(0, 2, 2.5), nil, BLACK)
box("Head", V(5.5, 2.4, 4), V(0, -0.6, 5.5), R(10, 0, 0), BLACK2)
box("Head", V(5, 2.2, 0.6), V(0, 2.4, 6.6), nil, Color3.fromRGB(10, 10, 12), M.Glass)
ball("Head", 2.4, V(0, 2.4, 6.9), RED, M.Neon, { name = "Eye" })
for _, s in { -1, 1 } do
	box("Head", V(0.8, 0.8, 7), V(s * 2.4, 5.2, -1.5), R(-25, s * 10, 0), BLACK2)
	box("Head", V(1, 1.2, 6.4), V(s * 3.4, 5, -0.4), R(34, s * -16, 0), STEEL)
	box("Head", V(1.2, 3.4, 5), V(s * 3.4, 1.2, 3), nil, BLACK2)
end
-- jaw with steel teeth
box("Head", V(5, 1.1, 4.4), V(0, -2.4, 5), R(16, 0, 0), BLACK)
for i = -2, 2 do
	box("Head", V(0.7, 1.4, 0.6), V(i * 1.05, -1.5, 7), R(16, 0, 0), STEEL)
end
-- Arms ending in blades
for _, s in { -1, 1 } do
	local side = if s < 0 then "L" else "R"
	local arm, fore = "Arm" .. side, "Forearm" .. side
	ball(arm, 3.4, V(0, 0, 0), BLACK2)
	box(arm, V(2.6, 12, 2.6), V(0, -6, 0), nil, BLACK)
	box(arm, V(3.6, 4, 3.6), V(0, -1.5, 0), R(0, 0, s * -15), BLACK2)
	ball(fore, 2.8, V(0, 0, 0), BLACK2)
	box(fore, V(2.2, 10, 2.2), V(0, -5, 0), nil, BLACK)
	box(fore, V(0.5, 3.2, 15), V(0, -10, 6), R(-8, 0, 0), STEEL, M.Metal, { name = "Blade" })
	box(fore, V(0.7, 1, 13), V(0, -11.3, 6.2), R(-8, 0, 0), DARKRED, M.Neon)
end
-- Reverse-knee legs with weak spots (red glowing joints the players attack)
for _, s in { -1, 1 } do
	local side = if s < 0 then "L" else "R"
	local thigh, shin, foot = "Thigh" .. side, "Shin" .. side, "Foot" .. side
	box(thigh, V(3.6, 18, 3.6), V(0, -9, 0), nil, BLACK)
	box(thigh, V(4.4, 8, 4.4), V(0, -5, 0.4), nil, BLACK2)
	box(shin, V(3, 20, 3), V(0, -10, 0), nil, BLACK)
	box(shin, V(1, 14, 1), V(0, -10, 2), nil, RED, M.Neon)
	ball(shin, 3.4, V(0, 0, 0), DARKRED, M.Neon, { name = "WeakSpot", weak = true })
	ball(shin, 2.8, V(0, -9, -1.8), DARKRED, M.Neon, { name = "WeakSpot", weak = true })
	ball(foot, 3, V(0, 0, 0), DARKRED, M.Neon, { name = "WeakSpot", weak = true })
	box(thigh, V(0.7, 9, 0.7), V(s * 2.3, -6, 1.6), nil, DARKRED, M.Neon)
	box(shin, V(2.4, 5.4, 1), V(0, 0.4, 2.6), R(-28, 0, 0), STEEL)
	for _, a in { -24, 0, 24 } do
		box(foot, V(1.4, 1.6, 8), V(math.sin(math.rad(a)) * 3, -2, math.cos(math.rad(a)) * 3.5), R(0, a, 0), BLACK2)
	end
	box(foot, V(1.4, 1.6, 5), V(0, -2, -2.8), nil, BLACK2)
end

------------------------------------------------------------------------
-- Poses (root = pelvis; the feet touch the ground with the root at y = 33.8)
------------------------------------------------------------------------
HunterDef.RootHeight = 33.8

local function legs(extra)
	local a = {
		ThighL = { -35, 0, 0 },
		ShinL = { 80, 0, 0 },
		FootL = { -45, 0, 0 },
		ThighR = { -35, 0, 0 },
		ShinR = { 80, 0, 0 },
		FootR = { -45, 0, 0 },
	}
	for k, v in extra or {} do
		a[k] = v
	end
	return a
end

function HunterDef.Pose(name: string, root: CFrame)
	if name == "Roar" then
		return Rig.MakePose(
			HunterDef,
			root,
			legs({
				Torso = { -18, 0, 0 },
				Head = { -30, 0, 0 },
				ArmL = { -30, 0, -70 },
				ArmR = { -30, 0, 70 },
				ForearmL = { -40, 0, 0 },
				ForearmR = { -40, 0, 0 },
			})
		)
	elseif name == "Stomp" then
		return Rig.MakePose(
			HunterDef,
			root * CFrame.new(0, -1.5, 0),
			legs({
				Torso = { 25, 0, 0 },
				Head = { 10, 0, 0 },
				ThighR = { -80, 0, 0 },
				ShinR = { 70, 0, 0 },
				FootR = { 10, 0, 0 },
				ArmL = { -20, 0, -30 },
				ArmR = { -20, 0, 30 },
			})
		)
	elseif name == "Beam" then
		return Rig.MakePose(
			HunterDef,
			root,
			legs({
				Torso = { -6, 0, 0 },
				Head = { -12, 0, 0 },
				ArmL = { -60, 0, -20 },
				ArmR = { -60, 0, 20 },
				ForearmL = { -30, 0, 0 },
				ForearmR = { -30, 0, 0 },
			})
		)
	elseif name == "Swipe" then
		return Rig.MakePose(
			HunterDef,
			root * CFrame.new(0, -2, 0),
			legs({
				Torso = { 35, 30, 0 },
				Head = { -20, 0, 0 },
				ArmL = { -100, 0, -40 },
				ArmR = { -10, 0, 80 },
				ForearmL = { -10, 0, 0 },
				ThighL = { -45, 0, -10 },
				ShinL = { 88, 0, 0 },
				ThighR = { -28, 0, 10 },
				ShinR = { 70, 0, 0 },
			})
		)
	end
	-- "Stand": hunched, blades forward
	return Rig.MakePose(
		HunterDef,
		root,
		legs({
			Torso = { 12, 0, 0 },
			Head = { -8, 0, 0 },
			ArmL = { -25, 0, -12 },
			ArmR = { -25, 0, 12 },
			ForearmL = { -35, 0, 0 },
			ForearmR = { -35, 0, 0 },
		})
	)
end

-- Running: the stand pose plus a swing that depends on the phase (radians).
function HunterDef.RunOffsets(phase: number)
	local sin, cos = math.sin(phase), math.cos(phase)
	return {
		ThighL = R(sin * 32, 0, 0),
		ShinL = R(math.max(0, -cos) * 35, 0, 0),
		ThighR = R(-sin * 32, 0, 0),
		ShinR = R(math.max(0, cos) * 35, 0, 0),
		ArmL = R(-sin * 25, 0, 0),
		ArmR = R(sin * 25, 0, 0),
		Torso = R(10 + math.abs(sin) * 4, sin * 6, 0),
		Head = R(-math.abs(sin) * 6, -sin * 4, 0),
	}
end

return HunterDef
