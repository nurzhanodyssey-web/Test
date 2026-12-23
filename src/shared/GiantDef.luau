--!nonstrict
-- The Giant (TITAN-01): a steel skeleton in bone-white armour, a skull with one amber lens, ribs
-- around a glowing core, long arms with claws. It sleeps on one knee under a thick layer of dirt.
-- Built from parts on a bone rig (see Rig), so in the finale it stands up and the team climbs into
-- its head and fights.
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
	metal = { dusty = Color3.fromRGB(104, 90, 74), clean = Color3.fromRGB(84, 92, 99), material = M.CorrodedMetal, cleanMaterial = M.Metal },
	plate = { dusty = Color3.fromRGB(134, 124, 104), clean = Color3.fromRGB(206, 200, 184), material = M.Concrete, cleanMaterial = M.Metal },
	dark = { dusty = Color3.fromRGB(78, 70, 60), clean = Color3.fromRGB(42, 47, 52), material = M.CorrodedMetal, cleanMaterial = M.Metal },
	gold = { dusty = Color3.fromRGB(118, 92, 52), clean = Color3.fromRGB(206, 144, 48), material = M.CorrodedMetal, cleanMaterial = M.Metal },
	accent = { dusty = Color3.fromRGB(52, 48, 44), clean = Color3.fromRGB(255, 180, 92), material = M.SmoothPlastic, cleanMaterial = M.Neon },
	eye = { dusty = Color3.fromRGB(48, 34, 22), clean = Color3.fromRGB(255, 190, 104), material = M.Glass, cleanMaterial = M.Neon },
	socket = { dusty = Color3.fromRGB(150, 34, 24), clean = Color3.fromRGB(255, 180, 92), material = M.Neon },
	core = { dusty = Color3.fromRGB(255, 180, 92), clean = Color3.fromRGB(255, 180, 92), material = M.Neon },
	cell = { dusty = Color3.fromRGB(255, 196, 116), clean = Color3.fromRGB(255, 196, 116), material = M.Neon },
	gearT = { dusty = Color3.fromRGB(206, 144, 48), clean = Color3.fromRGB(206, 144, 48), material = M.Metal },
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
--   eye    = lights up when the giant wakes up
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

-- a tapered steel bone from a to b, made of n rods (d0, d1 = diameters)
local function limb(bone, tone, a: Vector3, b: Vector3, d0: number, d1: number, n: number, extra)
	local x = (b - a).Unit
	local z = x:Cross(if math.abs(x.Y) > 0.95 then V(0, 0, 1) else V(0, 1, 0)).Unit
	for i = 1, n do
		local p, q = a:Lerp(b, (i - 1) / n), a:Lerp(b, i / n)
		local d = d0 + (d1 - d0) * ((i - 0.5) / n)
		local spec = add(bone, "detail", tone, "Cylinder", V((q - p).Magnitude + 0.25, d, d), V(0, 0, 0), nil, extra)
		spec.cf = CFrame.fromMatrix((p + q) / 2, x, z:Cross(x), z)
	end
end

-- Pelvis ------------------------------------------------------------
box("Pelvis", "armor", "metal", V(24, 9, 14), V(0, 0, 0))
box("Pelvis", "detail", "gold", V(26, 2, 15.4), V(0, 4.6, 0))
box("Pelvis", "armor", "plate", V(10, 14, 3), V(0, -3, 8.4), R(-6, 0, 0))
box("Pelvis", "accent", "accent", V(3, 1.4, 0.6), V(0, 2, 10.4), R(-6, 0, 0), { zone = 4 })
box("Pelvis", "armor", "plate", V(10, 13, 3), V(0, -3, -8.4), R(6, 0, 0), { zone = 7 })
for _, s in { -1, 1 } do
	box("Pelvis", "armor", "plate", V(8.6, 12, 2.4), V(s * 10, -2.4, 7.6), R(-8, s * 10, s * 6))
	box("Pelvis", "armor", "plate", V(8.6, 12, 2.4), V(s * 10, -2.4, -7.6), R(8, s * -10, s * 6), { zone = 7 })
	box("Pelvis", "armor", "plate", V(2.4, 11, 11), V(s * 15.4, -3.4, 0), R(0, 0, s * 9))
	ball("Pelvis", "detail", "dark", 11, V(s * 11, -4, 0))
end

-- Torso: a steel spine, ribs around the core, broken armour above them ---------
cyl("Torso", "detail", "dark", 34, 6, V(0, 12, -5), VERTICAL)
for i = 0, 4 do
	cyl("Torso", "detail", "metal", 2.2, 9.6 - i * 0.3, V(0, -1 + i * 3.7, -4.6), VERTICAL)
end
for _, s in { -1, 1 } do
	for i = 0, 3 do -- ribs, open in front
		local y, w = 1.5 + i * 4, 10.5 + i * 1.7
		limb("Torso", "metal", V(s * 1.5, y + 2, -6.5), V(s * w, y + 1.4, -2.5), 2, 2, 1)
		limb("Torso", "metal", V(s * w, y + 1.4, -2.5), V(s * w * 0.94, y + 0.4, 5.4), 2, 1.8, 1)
		limb("Torso", "metal", V(s * w * 0.94, y + 0.4, 5.4), V(s * 4.6, y - 1.2, 9.6), 1.8, 1.2, 1)
		ball("Torso", "detail", "metal", 2.2, V(s * w, y + 1.4, -2.5))
		ball("Torso", "detail", "metal", 2, V(s * w * 0.94, y + 0.4, 5.4))
	end
end
ball("Torso", "socket", "socket", 6, V(0, 9, 3), { zone = 4, name = "Socket" })
ball("Torso", "fixed", "core", 10.5, V(0, 9, 2.4), { zone = 4, name = "Core" })
box("Torso", "detail", "dark", V(32, 13, 13), V(0, 23.5, -1))
for _, s in { -1, 1 } do
	local tilt = R(-10, s * 12, s * -5)
	box("Torso", "armor", "plate", V(17.5, 16, 8), V(s * 10, 23.6, 6.6), tilt)
	box("Torso", "detail", "dark", V(11, 5.4, 1), V(s * 9.4, 24.6, 10.9), tilt)
	box("Torso", "accent", "accent", V(8, 0.7, 0.6), V(s * 9.4, 24.6, 11.6), tilt, { zone = 4 })
	box("Torso", "detail", "gold", V(15, 2.4, 3), V(s * 10.4, 15.2, 9.4), R(-10, s * 12, s * -9))
	box("Torso", "armor", "plate", V(3, 14, 13), V(s * 18.6, 22, -0.5), R(0, 0, s * -5))
	box("Torso", "armor", "plate", V(13.5, 19, 5), V(s * 10.6, 21, -9.6), R(8, s * -8, 0), { zone = 7 })
	limb("Torso", "dark", V(s * 8, 26, -13), V(s * 11.4, 45, -19), 4.4, 3.6, 2) -- exhaust pipes
	cyl("Torso", "detail", "metal", 1.6, 4.8, V(s * 11.3, 44.4, -18.8), VERTICAL * R(0, 0, 0))
end
box("Torso", "armor", "plate", V(27, 6.4, 15), V(0, 31.6, -2), nil, { zone = 8 }) -- collar
box("Torso", "armor", "metal", V(9.5, 26, 6), V(0, 17, -13), nil, { zone = 7 }) -- power pack
for i = 0, 2 do
	box("Torso", "detail", "dark", V(7, 1.1, 0.8), V(0, 8 + i * 2.8, -16.2))
end
box("Torso", "socket", "socket", V(6.4, 7, 0.8), V(0, 24, -16.1), nil, { zone = 7, name = "Socket" })
box("Torso", "fixed", "cell", V(5.6, 6, 2), V(0, 24, -16.8), nil, { zone = 7, name = "Cell" })

-- Head: a steel skull with one lens ----------------------------------------
cyl("Head", "detail", "dark", 9, 8, V(0, 1, -1), VERTICAL)
box("Head", "armor", "plate", V(16, 11, 15.4), V(0, 12.4, -0.6), nil, { tile = 3.2 })
add("Head", "detail", "plate", "Oval", V(16.6, 13, 16.4), V(0, 17, -0.6))
box("Head", "armor", "plate", V(16.6, 4.6, 6), V(0, 15.4, 7.4), R(16, 0, 0), { tile = 2.8 }) -- brow
box("Head", "detail", "dark", V(11, 10, 4), V(0, 8.6, 6.6))
cyl("Head", "detail", "dark", 4, 9.4, V(0, 9.6, 8.6), FORWARD)
cyl("Head", "detail", "gold", 1.4, 8.4, V(0, 9.6, 10.6), FORWARD)
cyl("Head", "eye", "eye", 1.2, 6, V(0, 9.6, 11), FORWARD, { name = "Eye", light = { kind = "PointLight", color = Color3.fromRGB(255, 180, 92), range = 40, brightness = 0 } })
box("Head", "detail", "dark", V(9, 3.4, 4), V(0, 2.6, 7.4))
box("Head", "armor", "plate", V(11.6, 4.4, 9), V(0, -1.6, 5.4), R(10, 0, 0), { tile = 2.9 }) -- jaw
for i = 0, 6 do -- teeth
	local x = -4.2 + i * 1.4
	limb("Head", "metal", V(x, 3.6, 9.4), V(x, 0.9, 9.6), 1.1, 0.35, 2)
	if i < 6 then
		limb("Head", "metal", V(x + 0.7, 0, 9.4), V(x + 0.7, 2.5, 9.8), 1, 0.35, 2)
	end
end
for _, s in { -1, 1 } do
	box("Head", "armor", "plate", V(4, 10, 7.6), V(s * 7, 7.4, 6), R(-6, s * 12, s * 7), { tile = 2.8 })
	limb("Head", "metal", V(s * 7.2, 4, 3), V(s * 6.4, -2, 5), 1.6, 1.4, 1)
	limb("Head", "metal", V(s * 7.6, 15, -2), V(s * 10.4, 23, -5), 2.6, 1.9, 1) -- horns
	limb("Head", "metal", V(s * 10.4, 23, -5), V(s * 11.6, 33, -10.5), 1.8, 0.3, 3)
	box("Head", "accent", "accent", V(0.6, 5, 0.6), V(s * 8.4, 7.6, 10), R(-6, s * 12, s * 7), { zone = 8 })
	limb("Head", "dark", V(s * 4, 4, -5), V(s * 9, -1.5, -8), 1.5, 1.5, 1)
end
box("Head", "socket", "socket", V(5, 2.6, 1), V(0, 14.8, 10.3), R(16, 0, 0), { zone = 8, name = "Socket" })
box("Head", "fixed", "core", V(4.4, 1.6, 1.4), V(0, 14.8, 10.5), R(16, 0, 0), { zone = 8, name = "Brain" })

-- Arms --------------------------------------------------------------
for _, s in { -1, 1 } do
	local side = if s < 0 then "L" else "R"
	local zone = if s < 0 then 5 else 6
	local up, fore, hand = "UpperArm" .. side, "Forearm" .. side, "Hand" .. side

	ball(up, "detail", "dark", 12, V(0, 0, 0))
	box(up, "armor", "plate", V(18, 11.5, 18), V(s * 3, 5, 0), R(0, 0, s * -17), { zone = zone })
	box(up, "detail", "gold", V(15, 2.6, 15), V(s * 4.6, -2.2, 0), R(0, 0, s * -20))
	for i = 0, 2 do -- spikes
		local x = 0.5 + i * 4
		limb(up, "metal", V(s * x, 10.5 - i * 1.3, -3.4), V(s * (x + 2.6 + i), 20 - i * 2.4, -6.4), 3, 0.3, 3)
	end
	limb(up, "dark", V(0, -3, 0), V(0, -24, 0), 7.4, 6, 1)
	box(up, "armor", "metal", V(8.6, 13, 9), V(0, -13.4, 0), nil, { zone = zone })
	limb(up, "metal", V(s * -3.4, -5, -4.6), V(s * -3, -22, -4), 1.6, 1.6, 1)
	box(up, "accent", "accent", V(0.6, 9, 0.6), V(s * 4.5, -13.4, 3.2), nil, { zone = zone })
	ball(up, "detail", "dark", 8.8, V(0, -24, 0))

	local foreZone = if s < 0 then 5 else 3
	limb(fore, "dark", V(0, 0, 0), V(0, -22, 0), 6, 5.4, 1)
	box(fore, "armor", "plate", V(12, 17.5, 12), V(0, -10.6, 0), nil, { zone = foreZone, tile = if s > 0 then 4.4 else nil })
	box(fore, "detail", "gold", V(12.8, 2.4, 12.8), V(0, -16.6, 0))
	box(fore, "accent", "accent", V(0.6, 10, 0.6), V(s * 5.9, -9, 5.9), nil, { zone = foreZone })
	limb(fore, "metal", V(-s * 3.6, 0, -6.6), V(-s * 3.6, -17, -6.6), 2, 2, 1)

	box(hand, "armor", "metal", V(9.4, 7.4, 8), V(0, -3.6, 0), nil, { zone = foreZone, tile = if s > 0 then 4 else nil })
	box(hand, "detail", "dark", V(10, 2, 8.6), V(0, -0.6, 0))
	for i = 0, 3 do -- fingers with claws
		local x = -3.6 + i * 2.4
		limb(hand, "metal", V(x, -7, 1), V(x * 1.25, -12.4, 3.6), 2.2, 1.9, 1, { claw = true })
		limb(hand, "metal", V(x * 1.25, -12.4, 3.6), V(x * 1.1, -18.6, 1.8), 1.8, 0.3, 3, { claw = true })
	end
	limb(hand, "metal", V(-s * 4.6, -3, 1.6), V(-s * 8, -9, 4.4), 2.4, 1.9, 1, { claw = true })
	limb(hand, "metal", V(-s * 8, -9, 4.4), V(-s * 6.8, -14, 5.4), 1.8, 0.4, 2, { claw = true })
end
-- repair spots on the arms
box("UpperArmR", "socket", "socket", V(1, 5, 5), V(4.6, -13, 0), nil, { zone = 6, name = "Socket" })
box("UpperArmR", "fixed", "cell", V(1.4, 4, 4.2), V(5, -13, 0), nil, { zone = 6, name = "Battery" })
box("ForearmL", "socket", "socket", V(1, 4, 4), V(-6.2, -7, 1), nil, { zone = 5, name = "Socket" })
box("ForearmL", "fixed", "cell", V(1.4, 3.2, 3.2), V(-6.6, -7, 1), nil, { zone = 5, name = "Servo" })
box("ForearmR", "socket", "socket", V(4.4, 4.4, 1), V(0, -8, 6.2), nil, { zone = 3, name = "Socket" })
box("ForearmR", "fixed", "core", V(3.6, 3.6, 1.4), V(0, -8, 6.6), nil, { zone = 3, name = "Piston" })

-- Legs --------------------------------------------------------------
for _, s in { -1, 1 } do
	local side = if s < 0 then "L" else "R"
	local thigh, shin, foot = "Thigh" .. side, "Shin" .. side, "Foot" .. side

	limb(thigh, "dark", V(0, -2, 0), V(0, -24, 0), 7.6, 6.4, 1)
	box(thigh, "armor", "plate", V(13, 17, 13), V(0, -11.4, 0.6))
	box(thigh, "detail", "gold", V(13.6, 2, 13.6), V(0, -17.6, 0.6))
	box(thigh, "accent", "accent", V(0.6, 10, 0.6), V(s * 6.4, -10.4, 7))
	limb(thigh, "metal", V(-s * 4, -4, -7), V(-s * 4, -21, -5.4), 2.2, 2.2, 1)
	ball(thigh, "detail", "dark", 10, V(0, -24, 0))

	box(shin, "armor", "gold", V(9.4, 8, 5), V(0, -0.6, 5.6), R(-6, 0, 0)) -- knee
	limb(shin, "dark", V(0, 0, 0), V(0, -24, 0), 6.4, 5.4, 1)
	box(shin, "armor", "plate", V(12, 17.6, 12), V(0, -13, 0.6))
	box(shin, "accent", "accent", V(0.6, 10, 0.6), V(s * 5.9, -13, 6.6))
	limb(shin, "metal", V(s * 3.4, -3, -6.4), V(s * 3.4, -22, -5), 2, 2, 1)
	ball(shin, "detail", "dark", 7.5, V(0, -24, 0))

	box(foot, "armor", "metal", V(12, 5, 15), V(0, -2.5, 1))
	box(foot, "detail", "dark", V(9, 4, 5), V(0, -3, -7.4))
	for i = -1, 1 do -- toes
		box(foot, "detail", "dark", V(3.4, 3.8, 6.4), V(i * 4.2, -3.1, 11), R(0, i * 8, 0))
		limb(foot, "metal", V(i * 4.6, -3, 14), V(i * 5.2, -4.4, 18), 2.4, 0.5, 2)
	end
end
-- knee gear (left leg) and hydraulics (right leg)
cyl("ShinL", "socket", "socket", 1, 6, V(-5.4, -1, 0), nil, { zone = 1, name = "Socket" })
cyl("ShinL", "fixed", "gearT", 1.4, 6.2, V(-6, -1, 0), nil, { zone = 1, name = "Gear" })
for k = 0, 7 do
	local a = k * math.pi / 4
	box("ShinL", "fixed", "gearT", V(1.4, 1.5, 1.5), V(-6, -1 + math.sin(a) * 3.5, math.cos(a) * 3.5), R(math.deg(a), 0, 0), { zone = 1, name = "Gear" })
end
box("ShinR", "socket", "socket", V(1, 6, 4), V(6.2, -12, 0), nil, { zone = 2, name = "Socket" })
box("ShinR", "fixed", "core", V(1.2, 5, 3.2), V(6.8, -12, 0), nil, { zone = 2, name = "Hydraulic" })

------------------------------------------------------------------------
-- Poses
------------------------------------------------------------------------
local poses = {}
GiantDef.Poses = poses
local function pose(name: string, root: CFrame, angles)
	poses[name] = Rig.MakePose(GiantDef, root, angles)
end

-- asleep: on one knee, the right arm on the other knee, the left hand on a rock
pose("Kneel", CFrame.new(0, 34, 0), {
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
	UpperArmR = { -46, 0, 14 },
	ForearmR = { -56, 0, -12 },
	HandR = { 40, 0, 0 },
})

-- halfway up: one knee still bent
pose("Rise", CFrame.new(0, 47, 2), {
	Torso = { 22, 0, 0 },
	ThighL = { -30, 0, -4 },
	ShinL = { 60, 0, 0 },
	FootL = { -25, 0, 0 },
	ThighR = { -60, 0, 4 },
	ShinR = { 62, 0, 0 },
	UpperArmL = { -10, 0, -14 },
	ForearmL = { -20, 0, 0 },
	UpperArmR = { -24, 0, 18 },
	ForearmR = { -30, 0, 0 },
})

pose("Stand", CFrame.new(0, 57, 0), {
	Torso = { 4, 0, 0 },
	Head = { -2, 0, 0 },
	ThighL = { 0, 0, -5 },
	ShinL = { 0, 0, 5 },
	ThighR = { 0, 0, 5 },
	ShinR = { 0, 0, -5 },
	UpperArmL = { -4, 0, -13 },
	ForearmL = { -16, 0, 4 },
	UpperArmR = { -4, 0, 13 },
	ForearmR = { -16, 0, -4 },
})

-- both arms thrown up and open: the roar of the awakened giant
pose("Roar", CFrame.new(0, 56, -1), {
	Torso = { -14, 0, 0 },
	Head = { -16, 0, 0 },
	ThighL = { 6, 0, -8 },
	ShinL = { -2, 0, 8 },
	ThighR = { 6, 0, 8 },
	ShinR = { -2, 0, -8 },
	UpperArmL = { -40, 0, -62 },
	ForearmL = { -70, 0, 0 },
	UpperArmR = { -40, 0, 62 },
	ForearmR = { -70, 0, 0 },
})

-- the fight, seen from inside the head: fists up in front
local LEGS = {
	ThighL = { -14, 0, -7 },
	ShinL = { 18, 0, 7 },
	FootL = { -6, 0, 0 },
	ThighR = { 6, 0, 7 },
	ShinR = { 10, 0, -7 },
	FootR = { -14, 0, 0 },
}
local function fight(name: string, root: CFrame, angles)
	for k, v in LEGS do
		angles[k] = angles[k] or v
	end
	pose(name, root, angles)
end
fight("Guard", CFrame.new(0, 55, 0), {
	Torso = { 6, 0, 0 },
	Head = { -6, 0, 0 },
	UpperArmL = { -72, 0, -4 },
	ForearmL = { -66, 0, 14 },
	HandL = { 6, 0, 0 },
	UpperArmR = { -72, 0, 4 },
	ForearmR = { -66, 0, -14 },
	HandR = { 6, 0, 0 },
})
fight("Block", CFrame.new(0, 54, -1), {
	Torso = { 2, 0, 0 },
	Head = { -2, 0, 0 },
	UpperArmL = { -88, 0, 12 },
	ForearmL = { -58, 0, 46 },
	UpperArmR = { -80, 0, -12 },
	ForearmR = { -58, 0, -46 },
})
fight("PunchL", CFrame.new(0, 54, 5), {
	Torso = { 10, 26, 0 },
	Head = { -10, -26, 0 },
	UpperArmL = { -100, 0, 2 },
	ForearmL = { -4, 0, 6 },
	HandL = { -8, 0, 0 },
	UpperArmR = { -60, 0, 8 },
	ForearmR = { -86, 0, -10 },
})
fight("PunchR", CFrame.new(0, 54, 5), {
	Torso = { 10, -26, 0 },
	Head = { -10, 26, 0 },
	UpperArmR = { -100, 0, -2 },
	ForearmR = { -4, 0, -6 },
	HandR = { -8, 0, 0 },
	UpperArmL = { -60, 0, -8 },
	ForearmL = { -86, 0, 10 },
})
-- leaning into the laser
fight("Laser", CFrame.new(0, 54, 1), {
	Torso = { 16, 0, 0 },
	Head = { -12, 0, 0 },
	UpperArmL = { -10, 0, -40 },
	ForearmL = { -40, 0, 0 },
	UpperArmR = { -10, 0, 40 },
	ForearmR = { -40, 0, 0 },
})

------------------------------------------------------------------------
-- Zones: cleaned one after another. Each has a lift next to it (platform centre x/z, size,
-- top height, and the side its pylon stands on) and a repair spot (socket) at the end.
------------------------------------------------------------------------
GiantDef.Zones = {
	{ id = "LeftLeg", lift = { x = -26, z = -12, sx = 8, sz = 16, h = 24, pylon = "-X" }, dirt = "Dust" },
	{ id = "RightLeg", lift = { x = 25, z = 8, sx = 8, sz = 20, h = 25, pylon = "+X" }, dirt = "Mud" },
	{ id = "Claw", lift = { x = 47, z = 30, sx = 8, sz = 20, h = 44, pylon = "+X" }, dirt = "Rust" },
	{ id = "Chest", lift = { x = -7, z = 23.5, sx = 18, sz = 7, h = 56, pylon = "+Z" }, dirt = "Moss" },
	{ id = "LeftArm", lift = { x = -44, z = 7, sx = 8, sz = 18, h = 62, pylon = "-X" }, dirt = "Oil" },
	{ id = "RightArm", lift = { x = 45, z = 8, sx = 8, sz = 20, h = 62, pylon = "+X" }, dirt = "Soot" },
	{ id = "Back", lift = { x = 6, z = -20.5, sx = 20, sz = 7, h = 60, pylon = "-Z" }, dirt = "Leaves" },
	{ id = "Head", lift = { x = -7, z = 33, sx = 22, sz = 7, h = 80, pylon = "+Z" }, dirt = "Crust" },
}

-- What each kind of dirt looks like
GiantDef.DirtLooks = {
	Dust = { material = M.Sand, colors = { Color3.fromRGB(150, 134, 108), Color3.fromRGB(138, 122, 97), Color3.fromRGB(160, 145, 119) } },
	Mud = { material = M.Mud, colors = { Color3.fromRGB(106, 82, 56), Color3.fromRGB(94, 72, 49), Color3.fromRGB(118, 92, 63) } },
	Rust = { material = M.CorrodedMetal, colors = { Color3.fromRGB(134, 78, 44), Color3.fromRGB(118, 66, 38), Color3.fromRGB(146, 90, 52) } },
	Moss = { material = M.Grass, colors = { Color3.fromRGB(88, 100, 56), Color3.fromRGB(76, 88, 48), Color3.fromRGB(100, 110, 66) } },
	Oil = { material = M.Slate, colors = { Color3.fromRGB(40, 38, 46), Color3.fromRGB(30, 30, 36), Color3.fromRGB(52, 48, 60) } },
	Soot = { material = M.Basalt, colors = { Color3.fromRGB(58, 58, 62), Color3.fromRGB(46, 46, 50), Color3.fromRGB(72, 70, 72) } },
	Leaves = { material = M.LeafyGrass, colors = { Color3.fromRGB(110, 104, 58), Color3.fromRGB(124, 98, 52), Color3.fromRGB(92, 94, 50) } },
	Crust = { material = M.Salt, colors = { Color3.fromRGB(176, 168, 150), Color3.fromRGB(162, 154, 137), Color3.fromRGB(188, 180, 162) } },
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
