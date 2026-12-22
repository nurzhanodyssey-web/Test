--!nonstrict
-- The Giant: a fallen knight robot. It kneels on one knee, its right hand on a sword planted in the
-- ground, its left hand resting on a rock, head bowed. Built from parts on a bone rig (see Rig),
-- so in the finale it stands up, pulls the sword out and fights.
-- Faces +Z. Side sign s: -1 = left (x < 0), +1 = right (x > 0).
local Rig = require(script.Parent.Rig)

local GiantDef = {}

local V = Vector3.new
local R = Rig.Rot

------------------------------------------------------------------------
-- Looks: every part has a tone; it starts dusty and turns clean when its zone is washed.
------------------------------------------------------------------------
local M = Enum.Material
GiantDef.Tones = {
	metal = { dusty = Color3.fromRGB(138, 134, 126), clean = Color3.fromRGB(186, 194, 206), material = M.Metal },
	plate = { dusty = Color3.fromRGB(160, 153, 141), clean = Color3.fromRGB(228, 232, 238), material = M.Metal },
	dark = { dusty = Color3.fromRGB(76, 73, 70), clean = Color3.fromRGB(44, 50, 62), material = M.Metal },
	gold = { dusty = Color3.fromRGB(128, 108, 70), clean = Color3.fromRGB(238, 184, 60), material = M.Metal },
	steel = { dusty = Color3.fromRGB(124, 84, 58), clean = Color3.fromRGB(214, 224, 236), material = M.Metal },
	cloth = { dusty = Color3.fromRGB(92, 50, 42), clean = Color3.fromRGB(168, 34, 46), material = M.Fabric },
	accent = { dusty = Color3.fromRGB(56, 58, 62), clean = Color3.fromRGB(60, 225, 255), material = M.SmoothPlastic, cleanMaterial = M.Neon },
	eye = { dusty = Color3.fromRGB(26, 30, 36), clean = Color3.fromRGB(120, 245, 255), material = M.Glass, cleanMaterial = M.Neon },
	socket = { dusty = Color3.fromRGB(170, 26, 26), clean = Color3.fromRGB(50, 255, 140), material = M.Neon },
	core = { dusty = Color3.fromRGB(60, 225, 255), clean = Color3.fromRGB(60, 225, 255), material = M.Neon },
	cell = { dusty = Color3.fromRGB(70, 255, 130), clean = Color3.fromRGB(70, 255, 130), material = M.Neon },
	gearT = { dusty = Color3.fromRGB(230, 178, 60), clean = Color3.fromRGB(230, 178, 60), material = M.Metal },
}

------------------------------------------------------------------------
-- Bones (rest pose = standing straight, arms down)
------------------------------------------------------------------------
GiantDef.bones = {
	{ name = "Pelvis", joint = CFrame.identity },
	{ name = "Torso", parent = "Pelvis", joint = CFrame.new(0, 5, 0) },
	{ name = "Head", parent = "Torso", joint = CFrame.new(0, 31, 1) },
	{ name = "UpperArmL", parent = "Torso", joint = CFrame.new(-25, 25, 0) },
	{ name = "ForearmL", parent = "UpperArmL", joint = CFrame.new(0, -24, 0) },
	{ name = "HandL", parent = "ForearmL", joint = CFrame.new(0, -22, 0) },
	{ name = "UpperArmR", parent = "Torso", joint = CFrame.new(25, 25, 0) },
	{ name = "ForearmR", parent = "UpperArmR", joint = CFrame.new(0, -24, 0) },
	{ name = "HandR", parent = "ForearmR", joint = CFrame.new(0, -22, 0) },
	{ name = "Sword", parent = "HandR", joint = CFrame.new(0, -4, 0) },
	{ name = "ThighL", parent = "Pelvis", joint = CFrame.new(-11, -4, 0) },
	{ name = "ShinL", parent = "ThighL", joint = CFrame.new(0, -24, 0) },
	{ name = "FootL", parent = "ShinL", joint = CFrame.new(0, -24, 0) },
	{ name = "ThighR", parent = "Pelvis", joint = CFrame.new(11, -4, 0) },
	{ name = "ShinR", parent = "ThighR", joint = CFrame.new(0, -24, 0) },
	{ name = "FootR", parent = "ShinR", joint = CFrame.new(0, -24, 0) },
}

------------------------------------------------------------------------
-- Parts. kind:
--   armor  = gets dirt          detail = no dirt        accent = glowing seam, lights up when its zone is clean
--   eye    = lights up when the giant wakes up          cloth  = torn cloth
--   socket = broken spot (red), repaired at the end of its zone; fixed = the new part, hidden until repaired
------------------------------------------------------------------------
local parts = {}
GiantDef.parts = parts

local function add(bone, kind, tone, shape, size, pos, rot, extra)
	local spec = {
		bone = bone,
		kind = kind,
		tone = tone,
		shape = shape,
		size = size,
		cf = CFrame.new(pos) * (rot or CFrame.identity),
	}
	if extra then
		for k, v in extra do
			spec[k] = v
		end
	end
	table.insert(parts, spec)
	return spec
end
local function box(bone, kind, tone, size, pos, rot, extra)
	return add(bone, kind, tone, "Block", size, pos, rot, extra)
end
local function ball(bone, kind, tone, d, pos, extra)
	return add(bone, kind, tone, "Ball", V(d, d, d), pos, nil, extra)
end
local function cyl(bone, kind, tone, length, d, pos, rot, extra)
	return add(bone, kind, tone, "Cylinder", V(length, d, d), pos, rot, extra)
end
local VERTICAL = R(0, 0, 90) -- cylinder axis along Y
local FORWARD = R(0, 90, 0) -- cylinder axis along Z

-- small bolts near the corners of a plate's front (+Z) face
local function bolts(bone, size: Vector3, pos: Vector3, rot: CFrame?, zSign: number)
	local base = CFrame.new(pos) * (rot or CFrame.identity)
	for _, sx in { -1, 1 } do
		for _, sy in { -1, 1 } do
			local c = base * CFrame.new(sx * (size.X / 2 - 1), sy * (size.Y / 2 - 1), zSign * (size.Z / 2 + 0.15))
			add(bone, "detail", "dark", "Ball", V(0.9, 0.9, 0.9), c.Position, nil, { name = "Bolt" })
		end
	end
end

-- Pelvis ------------------------------------------------------------
box("Pelvis", "armor", "dark", V(28, 10, 16), V(0, 0, 0))
box("Pelvis", "detail", "gold", V(30, 3, 17), V(0, 4, 0))
box("Pelvis", "detail", "gold", V(7, 5, 1.2), V(0, 3.5, 8.9))
box("Pelvis", "accent", "accent", V(3, 2, 0.6), V(0, 3.5, 9.6), nil, { zone = 4 })
for _, s in { -1, 1 } do
	box("Pelvis", "armor", "plate", V(11, 12, 1.6), V(s * 7, -5.5, 9), R(-10, 0, 0))
	box("Pelvis", "armor", "plate", V(11, 12, 1.6), V(s * 7, -5.5, -9), R(10, 0, 0), { zone = 7 })
	box("Pelvis", "armor", "plate", V(1.6, 12, 12), V(s * 15.5, -5.5, 0), R(0, 0, s * 8))
	ball("Pelvis", "detail", "dark", 11, V(s * 11, -4, 0))
end
box("Pelvis", "cloth", "cloth", V(9, 16, 0.6), V(0, -9, 9.6), R(-6, 0, 0))

-- Torso -------------------------------------------------------------
box("Torso", "armor", "dark", V(22, 11, 14), V(0, 5, 0))
for i = 0, 2 do
	box("Torso", "detail", "metal", V(18, 2.2, 1), V(0, 2 + i * 3.2, 7.4))
end
box("Torso", "armor", "metal", V(36, 18, 20), V(0, 19.5, 0))
for _, s in { -1, 1 } do
	box("Torso", "armor", "plate", V(15, 11, 2.2), V(s * 8.5, 22.5, 11), R(0, s * 10, 0))
	bolts("Torso", V(15, 11, 2.2), V(s * 8.5, 22.5, 11), R(0, s * 10, 0), 1)
	box("Torso", "armor", "plate", V(2, 14, 14), V(s * 19, 18, 0))
	box("Torso", "accent", "accent", V(0.5, 14, 0.5), V(s * 18.3, 19.5, 10.3), nil, { zone = 4 })
	cyl("Torso", "detail", "dark", 14, 3, V(s * 9, 30, -15), VERTICAL)
	cyl("Torso", "detail", "metal", 1, 3.6, V(s * 9, 37.5, -15), VERTICAL)
end
cyl("Torso", "detail", "dark", 1.6, 11, V(0, 15, 10.8), FORWARD)
cyl("Torso", "socket", "socket", 1.8, 8, V(0, 15, 11), FORWARD, { zone = 4, name = "Socket" })
cyl("Torso", "fixed", "core", 2.4, 7, V(0, 15, 11.4), FORWARD, { zone = 4, name = "Core" })
box("Torso", "armor", "plate", V(30, 6, 18), V(0, 30.5, -1), nil, { zone = 8 }) -- collar
box("Torso", "armor", "dark", V(26, 20, 8), V(0, 19, -13.5), nil, { zone = 7 }) -- power pack
for i = 0, 2 do
	box("Torso", "detail", "metal", V(18, 1, 0.6), V(0, 11 + i * 2.6, -17.8))
end
box("Torso", "socket", "socket", V(10, 8, 0.8), V(0, 24, -17.9), nil, { zone = 7, name = "Socket" })
box("Torso", "fixed", "cell", V(8, 6, 2), V(0, 24, -18.6), nil, { zone = 7, name = "Cell" })
for _, s in { -1, 1 } do
	box("Torso", "accent", "accent", V(0.6, 16, 0.6), V(s * 12.6, 19, -17.6), nil, { zone = 7 })
end

-- Head --------------------------------------------------------------
cyl("Head", "detail", "dark", 7, 7, V(0, 1.5, 0), VERTICAL)
box("Head", "armor", "plate", V(16, 13, 15), V(0, 9, 1))
box("Head", "armor", "metal", V(12, 5, 3), V(0, 4.5, 9.5))
box("Head", "detail", "dark", V(14, 3.4, 1), V(0, 10, 8.9))
for _, s in { -1, 1 } do
	box("Head", "eye", "eye", V(4.4, 1.8, 0.6), V(s * 3.3, 10, 9.6), nil, { name = "Eye" })
	cyl("Head", "detail", "dark", 3, 8, V(s * 9.3, 9, 0))
	box("Head", "detail", "gold", V(1, 7, 1), V(s * 6.5, 18, -3), R(-15, 0, s * -25))
	box("Head", "accent", "accent", V(0.5, 4, 0.5), V(s * 6.6, 6, 8.7), nil, { zone = 8 })
end
box("Head", "armor", "gold", V(2.4, 6, 15), V(0, 18, 0.5)) -- crest
box("Head", "detail", "gold", V(2.4, 4, 4), V(0, 17, 9), R(-30, 0, 0))
box("Head", "socket", "socket", V(1.2, 2.5, 6), V(-1.8, 18.5, 1), nil, { zone = 8, name = "Socket" })
box("Head", "fixed", "core", V(1, 2, 5), V(-2.5, 18.5, 1), nil, { zone = 8, name = "Brain" })

-- Arms --------------------------------------------------------------
for _, s in { -1, 1 } do
	local side = if s < 0 then "L" else "R"
	local zone = if s < 0 then 5 else 6
	local up, fore, hand = "UpperArm" .. side, "Forearm" .. side, "Hand" .. side

	ball(up, "detail", "dark", 12, V(0, 0, 0))
	box(up, "armor", "plate", V(17, 7, 19), V(s * 2.5, 4.5, 0), R(0, 0, s * -18), { zone = zone })
	box(up, "detail", "gold", V(17.6, 1.4, 19.6), V(s * 2.4, 1.2, 0), R(0, 0, s * -18))
	box(up, "armor", "plate", V(13, 5, 16), V(s * 5.5, -1.5, 0), R(0, 0, s * -32), { zone = zone })
	box(up, "armor", "metal", V(9, 19, 10), V(0, -12.5, 0), nil, { zone = zone })
	box(up, "armor", "plate", V(1.4, 12, 7.5), V(s * 5.1, -12, 0), nil, { zone = zone })
	box(up, "accent", "accent", V(0.5, 10, 0.5), V(s * 4.8, -12, 5.2), nil, { zone = zone })
	ball(up, "detail", "dark", 8.5, V(0, -24, 0))

	local foreZone = if s < 0 then 5 else 3
	box(fore, "armor", "plate", V(10, 17, 11), V(0, -10.5, 0), nil, { zone = foreZone })
	box(fore, "detail", "gold", V(11, 3.5, 12), V(0, -19.5, 0))
	box(fore, "detail", "dark", V(1.2, 11, 5), V(s * 5.6, -9, -2.5))
	cyl(fore, "detail", "dark", 12, 2.2, V(-s * 3.6, -9, -6), VERTICAL)

	box(hand, "armor", "dark", V(8, 7, 9), V(0, -4, 0.5), nil, { zone = foreZone })
	box(hand, "detail", "metal", V(8.4, 2.4, 9.4), V(0, -6.8, 0.5))
	for i = 0, 3 do
		box(hand, "detail", "metal", V(1.7, 5, 2.2), V(-2.7 + i * 1.8, -9.5, 2.5), R(-15, 0, 0))
	end
	box(hand, "detail", "metal", V(2, 4.5, 2.4), V(-s * 4.5, -5, 3.5), R(0, 0, -s * 25))
end
-- repair spots on the arms
box("UpperArmR", "socket", "socket", V(1, 4, 5), V(5.4, -4, 0), nil, { zone = 6, name = "Socket" })
box("UpperArmR", "fixed", "cell", V(1.2, 3.2, 4.2), V(5.9, -4, 0), nil, { zone = 6, name = "Battery" })
box("ForearmL", "socket", "socket", V(1, 4, 4), V(-5.6, -15, 2.5), nil, { zone = 5, name = "Socket" })
box("ForearmL", "fixed", "cell", V(1.2, 3.2, 3.2), V(-6.1, -15, 2.5), nil, { zone = 5, name = "Servo" })

-- Sword -------------------------------------------------------------
cyl("Sword", "detail", "cloth", 9, 2.4, V(0, 1, 0), VERTICAL)
ball("Sword", "detail", "gold", 3.6, V(0, 6.6, 0))
box("Sword", "armor", "gold", V(18, 2.6, 3.4), V(0, -4.8, 0), nil, { name = "Guard" })
box("Sword", "accent", "accent", V(2.4, 2.4, 3.8), V(0, -4.8, 0), R(0, 0, 45), { zone = 3 })
box("Sword", "armor", "steel", V(6, 46, 1.4), V(0, -29.1, 0), nil, { name = "Blade", tile = 3.4 })
box("Sword", "armor", "steel", V(4.2, 4.2, 1.4), V(0, -52.1, 0), R(0, 0, 45), { name = "Blade", tile = 3.4 })
box("Sword", "socket", "socket", V(3, 1.6, 0.6), V(0, -4.8, 1.95), nil, { zone = 3, name = "Socket" })
for _, s in { -1, 1 } do
	box("Sword", "fixed", "core", V(0.4, 34, 0.3), V(s * 2.1, -28, -0.85), nil, { zone = 3, name = "Rune" })
end

-- Legs --------------------------------------------------------------
for _, s in { -1, 1 } do
	local side = if s < 0 then "L" else "R"
	local thigh, shin, foot = "Thigh" .. side, "Shin" .. side, "Foot" .. side

	box(thigh, "armor", "metal", V(12, 21, 13), V(0, -12.5, 0))
	box(thigh, "armor", "plate", V(10, 14, 1.6), V(0, -11, 7.2))
	bolts(thigh, V(10, 14, 1.6), V(0, -11, 7.2), nil, 1)
	box(thigh, "armor", "plate", V(1.6, 12, 9), V(s * 6.8, -12, 0))
	box(thigh, "accent", "accent", V(0.5, 12, 0.5), V(s * 6.3, -12, 6.8))
	ball(thigh, "detail", "dark", 10, V(0, -24, 0))

	box(shin, "armor", "plate", V(9, 7, 3.2), V(0, -1, 6.2))
	box(shin, "armor", "plate", V(11, 20, 12), V(0, -13, 0))
	box(shin, "armor", "metal", V(9, 15, 2), V(0, -12.5, 6.9))
	cyl(shin, "detail", "dark", 13, 3, V(0, -11, -7.2), VERTICAL)
	box(shin, "accent", "accent", V(0.5, 14, 0.5), V(s * 5.7, -13, 6.3))
	ball(shin, "detail", "dark", 7.5, V(0, -24, 0))

	box(foot, "armor", "dark", V(12, 5, 17), V(0, -2.5, 3))
	box(foot, "armor", "metal", V(12.4, 3, 5), V(0, -3, 12))
	box(foot, "detail", "metal", V(9, 4, 4), V(0, -3, -6))
	box(foot, "detail", "plate", V(10, 4, 6), V(0, 1, 4))
end
-- knee gear (left leg) and hydraulics (right leg)
cyl("ShinL", "socket", "socket", 1, 6, V(-5.9, -1, 0), nil, { zone = 1, name = "Socket" })
cyl("ShinL", "fixed", "gearT", 1.4, 6.2, V(-6.6, -1, 0), nil, { zone = 1, name = "Gear" })
for k = 0, 7 do
	local a = k * math.pi / 4
	box("ShinL", "fixed", "gearT", V(1.4, 1.5, 1.5), V(-6.6, -1 + math.sin(a) * 3.5, math.cos(a) * 3.5), R(math.deg(a), 0, 0), { zone = 1, name = "Gear" })
end
box("ShinR", "socket", "socket", V(1, 6, 4), V(6, -12, 0), nil, { zone = 2, name = "Socket" })
box("ShinR", "fixed", "core", V(1.2, 5, 3.2), V(6.6, -12, 0), nil, { zone = 2, name = "Hydraulic" })

------------------------------------------------------------------------
-- Poses
------------------------------------------------------------------------
local poses = {}
GiantDef.Poses = poses

poses.Kneel = Rig.MakePose(GiantDef, CFrame.new(0, 34, 0), {
	Torso = { 14, 0, 0 },
	Head = { 18, 0, 0 },
	ThighL = { -8, 0, 0 },
	ShinL = { 98, 0, 0 },
	FootL = { -20, 0, 0 },
	ThighR = { -86, 0, 0 },
	ShinR = { 86, 0, 0 },
	UpperArmL = { -16, 0, -6 },
	ForearmL = { -6, 0, 0 },
	HandL = { 10, 0, 0 },
	UpperArmR = { -59, 0, 12 },
	ForearmR = { -14, 0, -23 },
}, { Sword = { 0, 0, 0 } })

-- halfway up: one knee still bent, sword pulled out
poses.Rise = Rig.MakePose(GiantDef, CFrame.new(0, 47, 2), {
	Torso = { 22, 0, 0 },
	Head = { 0, 0, 0 },
	ThighL = { -30, 0, -4 },
	ShinL = { 60, 0, 0 },
	FootL = { -25, 0, 0 },
	ThighR = { -60, 0, 4 },
	ShinR = { 62, 0, 0 },
	UpperArmL = { -10, 0, -14 },
	ForearmL = { -20, 0, 0 },
	UpperArmR = { -40, 0, 18 },
	ForearmR = { -30, 0, 0 },
}, { Sword = { -150, 0, 0 } })

poses.Stand = Rig.MakePose(GiantDef, CFrame.new(0, 57, 0), {
	Head = { -6, 0, 0 },
	ThighL = { 0, 0, -5 },
	ShinL = { 0, 0, 5 },
	ThighR = { 0, 0, 5 },
	ShinR = { 0, 0, -5 },
	UpperArmL = { 0, 0, -10 },
	ForearmL = { -12, 0, 0 },
	UpperArmR = { -20, 0, 14 },
	ForearmR = { -35, 0, 0 },
}, { Sword = { -165, 0, 0 } })

-- sword raised behind the head ...
poses.Windup = Rig.MakePose(GiantDef, CFrame.new(0, 56, -1), {
	Torso = { -8, 0, 0 },
	Head = { -4, 0, 0 },
	ThighL = { 6, 0, -6 },
	ShinL = { -4, 0, 6 },
	ThighR = { -10, 0, 6 },
	ShinR = { 8, 0, -6 },
	UpperArmL = { -20, 0, -20 },
	ForearmL = { -30, 0, 0 },
	UpperArmR = { -170, 0, 10 },
	ForearmR = { -20, 0, 0 },
}, { Sword = { 150, 0, 0 } })

-- ... and swung down in front
poses.Slash = Rig.MakePose(GiantDef, CFrame.new(0, 53, 4), {
	Torso = { 26, 0, 0 },
	Head = { 8, 0, 0 },
	ThighL = { 12, 0, -6 },
	ShinL = { 10, 0, 6 },
	ThighR = { -36, 0, 6 },
	ShinR = { 30, 0, -6 },
	UpperArmL = { -10, 0, -25 },
	UpperArmR = { -70, 0, 8 },
	ForearmR = { -10, 0, 0 },
}, { Sword = { -95, 0, 0 } })

-- left arm thrown forward (rocket fist)
poses.Punch = Rig.MakePose(GiantDef, CFrame.new(0, 56, 1), {
	Torso = { 6, -14, 0 },
	ThighL = { -6, 0, -5 },
	ShinL = { 6, 0, 5 },
	ThighR = { 4, 0, 5 },
	ShinR = { -4, 0, -5 },
	UpperArmL = { -88, 0, 4 },
	ForearmL = { -4, 0, 0 },
	UpperArmR = { -20, 0, 14 },
	ForearmR = { -35, 0, 0 },
}, { Sword = { -165, 0, 0 } })

------------------------------------------------------------------------
-- Zones: cleaned one after another. Each has a lift next to it (platform centre x/z, size,
-- top height, and the side its pylon stands on) and a repair spot (socket) at the end.
------------------------------------------------------------------------
GiantDef.Zones = {
	{ id = "LeftLeg", lift = { x = -26, z = -12, sx = 8, sz = 16, h = 24, pylon = "-X" }, dirt = "Dust" },
	{ id = "RightLeg", lift = { x = 25, z = 8, sx = 8, sz = 20, h = 30, pylon = "+X" }, dirt = "Mud" },
	{ id = "Sword", lift = { x = 25, z = 57, sx = 18, sz = 7, h = 30, pylon = "+Z" }, dirt = "Rust" },
	{ id = "Chest", lift = { x = -7, z = 23.5, sx = 18, sz = 7, h = 56, pylon = "+Z" }, dirt = "Moss" },
	{ id = "LeftArm", lift = { x = -44, z = 7, sx = 8, sz = 18, h = 62, pylon = "-X" }, dirt = "Oil" },
	{ id = "RightArm", lift = { x = 45, z = 8, sx = 8, sz = 20, h = 62, pylon = "+X" }, dirt = "Soot" },
	{ id = "Back", lift = { x = 6, z = -20.5, sx = 20, sz = 7, h = 60, pylon = "-Z" }, dirt = "Leaves" },
	{ id = "Head", lift = { x = -7, z = 33, sx = 22, sz = 7, h = 80, pylon = "+Z" }, dirt = "Crust" },
}

-- What each kind of dirt looks like
GiantDef.DirtLooks = {
	Dust = { material = M.Sand, colors = { Color3.fromRGB(214, 200, 172), Color3.fromRGB(198, 182, 150), Color3.fromRGB(226, 214, 190) } },
	Mud = { material = M.Mud, colors = { Color3.fromRGB(112, 82, 52), Color3.fromRGB(96, 70, 44), Color3.fromRGB(128, 96, 60) } },
	Rust = { material = M.CorrodedMetal, colors = { Color3.fromRGB(156, 78, 34), Color3.fromRGB(132, 62, 28), Color3.fromRGB(172, 96, 44) } },
	Moss = { material = M.Grass, colors = { Color3.fromRGB(92, 124, 52), Color3.fromRGB(74, 106, 44), Color3.fromRGB(110, 140, 62) } },
	Oil = { material = M.Slate, colors = { Color3.fromRGB(40, 38, 46), Color3.fromRGB(30, 30, 36), Color3.fromRGB(52, 48, 60) } },
	Soot = { material = M.Basalt, colors = { Color3.fromRGB(58, 58, 62), Color3.fromRGB(46, 46, 50), Color3.fromRGB(72, 70, 72) } },
	Leaves = { material = M.LeafyGrass, colors = { Color3.fromRGB(118, 142, 58), Color3.fromRGB(150, 128, 52), Color3.fromRGB(96, 124, 48) } },
	Crust = { material = M.Salt, colors = { Color3.fromRGB(226, 226, 214), Color3.fromRGB(206, 210, 200), Color3.fromRGB(236, 232, 220) } },
}

-- Rocks and other solid things next to the giant (they block reach like robot parts do).
GiantDef.Props = {
	{ name = "HandRock", cf = CFrame.new(-30, 3, 11) * R(0, 20, 0), size = V(13, 8, 13), color = Color3.fromRGB(112, 106, 98), material = M.Slate },
}

local BONE_ZONE = {
	ThighL = 1,
	ShinL = 1,
	FootL = 1,
	ThighR = 2,
	ShinR = 2,
	FootR = 2,
	ForearmR = 3,
	HandR = 3,
	Sword = 3,
	UpperArmL = 5,
	ForearmL = 5,
	HandL = 5,
	UpperArmR = 6,
	Head = 8,
}

-- Zone of a part face (torso and pelvis: front = chest, back = back).
function GiantDef.ZoneOf(spec, normal: Vector3?): number
	if spec.zone then
		return spec.zone
	end
	local z = BONE_ZONE[spec.bone]
	if z then
		return z
	end
	if normal and normal.Z < -0.3 then
		return 7
	end
	return 4
end

-- Zone whose cleaning restores a part's colour (one zone per part, unlike dirt which goes by face).
function GiantDef.PartZone(spec): number
	if spec.zone then
		return spec.zone
	end
	local z = BONE_ZONE[spec.bone]
	if z then
		return z
	end
	return if spec.cf.Position.Z < -6 then 7 else 4
end

-- Solid boxes/balls/cylinders in a pose, for reach and visibility checks.
function GiantDef.Solids(pose)
	local bones = Rig.Solve(GiantDef, pose)
	local solids = {}
	for i, spec in parts do
		if spec.kind ~= "fixed" then
			table.insert(solids, {
				index = i,
				cf = bones[spec.bone] * spec.cf,
				size = spec.size,
				shape = spec.shape,
				spec = spec,
			})
		end
	end
	for k, prop in GiantDef.Props do
		table.insert(solids, { index = -k, cf = prop.cf, size = prop.size, shape = "Block" })
	end
	return solids, bones
end

return GiantDef
