--!nonstrict
-- The three monsters of the city, one per difficulty: Rust Mother, the Lamplighter, the Janitor.
-- Every monster hunts the team at the start of a world and comes back, grown, for the final fight.
-- They stand on the same bone rig as the giant. The rest pose is the drawing itself (feet on y = 0,
-- about 44 high, facing +Z): bones only have positions, poses are turns away from the drawing.
--
-- A monster offers: name, line, color, bones, parts, RootHeight, Step (studs per step), Feet,
-- Eye / Chest = { bone, point }, Pose(name, root, scale), RunOffsets(phase).
local Rig = require(script.Parent.Rig)

local Monsters = {}

local V = Vector3.new
local R = Rig.Rot
local rgb = Color3.fromRGB
local M = Enum.Material

-- the server and the clients must build the same list of parts: own random numbers
local function dice(seed: number)
	return function(a: number, b: number): number
		seed = (seed * 16807) % 2147483647
		return a + (b - a) * (seed / 2147483647)
	end
end

-- frame of a part whose X axis runs from a to b
local function along(a: Vector3, b: Vector3): CFrame
	local x = (b - a).Unit
	local z = x:Cross(if math.abs(x.Y) > 0.95 then V(0, 0, 1) else V(0, 1, 0)).Unit
	return CFrame.fromMatrix((a + b) / 2, x, z:Cross(x), z)
end

------------------------------------------------------------------------
-- A small drawing kit. All points are places in the drawing (or in the current group, see kit.group).
------------------------------------------------------------------------
local function newKit(def)
	def.bones, def.parts = {}, {}
	local at = {} -- [bone] = its place in the drawing
	local group = CFrame.identity
	local kit = {}

	function kit.bone(name: string, parent: string?, pos: Vector3)
		at[name] = pos
		table.insert(def.bones, { name = name, parent = parent, joint = if parent then CFrame.new(pos - at[parent]) else CFrame.identity })
		if not parent then
			def.RootHeight = pos.Y
			def.root = pos
		end
	end
	function kit.group(cf: CFrame?)
		group = cf or CFrame.identity
	end
	function kit.add(bone: string, shape: string, size: Vector3, cf: CFrame, color: Color3, material, extra)
		local spec = { bone = bone, shape = shape, size = size, cf = CFrame.new(-at[bone]) * group * cf, color = color, material = material or M.Metal }
		for k, v in extra or {} do
			spec[k] = v
		end
		table.insert(def.parts, spec)
		return spec
	end
	function kit.box(bone, size, pos, color, material, rot, extra)
		return kit.add(bone, "Block", size, CFrame.new(pos) * (rot or CFrame.identity), color, material, extra)
	end
	function kit.ball(bone, r, pos, color, material, extra)
		return kit.add(bone, "Ball", V(r * 2, r * 2, r * 2), CFrame.new(pos), color, material, extra)
	end
	function kit.oval(bone, size, pos, color, material, rot, extra)
		return kit.add(bone, "Oval", size, CFrame.new(pos) * (rot or CFrame.identity), color, material, extra)
	end
	-- a round disc or rod with its axis along `axis`
	function kit.disc(bone, r, length, pos, axis: Vector3, color, material, extra)
		return kit.add(bone, "Cylinder", V(length, r * 2, r * 2), along(pos - axis.Unit * 0.5, pos + axis.Unit * 0.5), color, material, extra)
	end
	-- a tapered bone from a to b, made of n rods, with a joint at the end
	function kit.limb(bone, a: Vector3, b: Vector3, r0: number, r1: number, color, material, n: number?, joint: Color3?)
		local count = n or 2
		for i = 1, count do
			local p, q = a:Lerp(b, (i - 1) / count), a:Lerp(b, i / count)
			local r = r0 + (r1 - r0) * ((i - 0.5) / count)
			local length = (q - p).Magnitude + 0.12
			kit.add(bone, "Cylinder", V(length, r * 2, r * 2), along(p, q), color, material)
		end
		if joint then
			kit.ball(bone, r1 * 1.25, b, joint, material)
		end
	end
	-- a thin bent cable through points
	function kit.cable(bone, points, r: number, color, material)
		for i = 1, #points - 1 do
			kit.add(bone, "Cylinder", V((points[i + 1] - points[i]).Magnitude + r, r * 2, r * 2), along(points[i], points[i + 1]), color, material)
		end
	end
	-- fingers with claws, spread sideways, reaching along dir
	function kit.claws(bone, pos: Vector3, dir: Vector3, k: number, color, count: number)
		for i = 0, count - 1 do
			local a = (i / (count - 1) - 0.5) * 1.1
			local p = pos + V(a * 2.6 * k, dir.Y * 3.4 * k, dir.Z * 3.4 * k + 0.4)
			local q = pos + V(a * 4 * k, dir.Y * 8 * k, dir.Z * 8 * k)
			kit.limb(bone, pos, p, 0.46 * k, 0.4 * k, color, M.SmoothPlastic, 1)
			kit.limb(bone, p, q, 0.38 * k, 0.05, color, M.SmoothPlastic, 2)
		end
	end
	return kit
end

-- poses = { [name] = { move = Vector3?, [bone] = { x, y, z } } }
local function finish(def, poses)
	def.poses = poses
	function def.Pose(name: string, root: CFrame, scale: number?)
		local p = poses[name] or poses.Stand
		local angles = {}
		for bone, a in p do
			if bone ~= "move" then
				angles[bone] = a
			end
		end
		return Rig.MakePose(def, if p.move then root * CFrame.new(p.move * (scale or 1)) else root, angles)
	end
	table.insert(Monsters, def)
end

local HOLE = rgb(8, 6, 6)

------------------------------------------------------------------------
-- 1. Rust Mother: a porcelain face on a spider made of rebar and pipes
------------------------------------------------------------------------
do
	local def = {
		id = "Mother",
		name = "RUST MOTHER",
		line = "she collects broken things",
		short = "Rust Mother",
		color = rgb(255, 78, 44),
		beam = rgb(255, 70, 36),
		Step = 13,
		Front = 16, -- her face is far in front of her middle: she keeps this much more distance
		Boss = 2.85, -- how much it has grown for the final fight
		Style = { Swipe = 3, Stomp = 4, Beam = 2 },
		Eye = { "Head", V(0, 3.6, 5) },
		Chest = { "Torso", V(0, 5, 3) },
	}
	local kit = newKit(def)
	local rnd = dice(77)
	local RUST, RUST2, DARK, WHITE = rgb(116, 64, 38), rgb(142, 82, 46), rgb(44, 36, 33), rgb(236, 230, 218)

	kit.bone("Pelvis", nil, V(0, 21, -5))
	kit.bone("Torso", "Pelvis", V(0, 22, -2))
	kit.bone("Head", "Torso", V(0, 31, 2.4))
	for _, s in { -1, 1 } do
		local side = if s < 0 then "L" else "R"
		kit.bone("Arm" .. side, "Torso", V(s * 1.6, 30, 1.6))
		kit.bone("Forearm" .. side, "Arm" .. side, V(s * 6, 26, 6))
	end
	def.Feet = {}
	-- the belly: a rusty boiler with hoops
	kit.oval("Pelvis", V(10.8, 9.2, 17), V(0, 21, -7), RUST, M.CorrodedMetal)
	for i = 0, 6 do
		kit.disc("Pelvis", 4.75 - math.abs(i - 3) * 0.5, 0.7, V(0, 21, -13 + i * 2), V(0, 0, 1), DARK, M.CorrodedMetal)
	end
	kit.oval("Pelvis", V(5, 5, 1.6), V(0, 20.4, 1), DARK, M.CorrodedMetal)
	kit.ball("Pelvis", 1.5, V(0, 20.4, 1), rgb(255, 96, 40), M.Neon, { light = { kind = "PointLight", color = rgb(255, 90, 40), range = 26, brightness = 1.6 } })
	for i = 0, 5 do -- broken things stuck to her back
		local a = rnd(-1, 1)
		kit.box("Pelvis", V(rnd(1.4, 3), rnd(1.2, 2.4), rnd(1.4, 3.4)), V(math.sin(a) * 4.2, 21 + math.cos(a) * 4, -13 + i * 2.2), if i % 2 == 0 then RUST2 else rgb(88, 92, 92), M.CorrodedMetal, R(rnd(-40, 40), rnd(0, 90), rnd(-40, 40)))
	end
	-- neck and ribs
	kit.limb("Torso", V(0, 22, -2), V(0, 31, 2), 2, 1.3, DARK, M.CorrodedMetal, 2)
	for i = 0, 5 do
		kit.disc("Torso", 2.7 - i * 0.2, 0.5, V(0, 23.4 + i * 1.4, -1.2 + i * 0.6), V(0, 0.92, 0.4), if i % 2 == 0 then RUST2 else RUST, M.CorrodedMetal)
	end
	-- eight legs
	for _, s in { -1, 1 } do
		local side = if s < 0 then "L" else "R"
		for i = 0, 3 do
			local z = 1 - i * 4
			local hip = V(s * 3.4, 21, z)
			local knee = V(s * (13 + (i % 2) * 2.4), 32 - i * 1.6, z + (i - 1.2) * -4.4)
			local foot = V(s * (18 + (i % 2) * 4), 0, z + (i - 1.2) * -7.5)
			local leg, shin = "Leg" .. (i + 1) .. side, "Shin" .. (i + 1) .. side
			kit.bone(leg, "Pelvis", hip)
			kit.bone(shin, leg, knee)
			kit.bone("Foot" .. (i + 1) .. side, shin, foot)
			table.insert(def.Feet, "Foot" .. (i + 1) .. side)
			kit.limb(leg, hip, knee, 1.05, 0.75, RUST, M.CorrodedMetal, 2)
			kit.ball(leg, 1.25, knee, DARK, M.CorrodedMetal)
			kit.cable(leg, { hip + V(0, 1.4, 0), hip:Lerp(knee, 0.5) + V(0, 2, 0), knee }, 0.2, DARK, M.Metal)
			kit.limb(shin, knee, foot, 0.82, 0.12, DARK, M.CorrodedMetal, 4)
			kit.disc(shin, 1.05, 0.7, knee:Lerp(foot, 0.3), foot - knee, RUST2, M.CorrodedMetal)
		end
	end
	-- the face
	kit.group(CFrame.new(0, 34.4, 4.2) * R(4, 0, -15))
	kit.ball("Head", 3.8, V(0, 0.4, -0.8), DARK, M.SmoothPlastic)
	kit.oval("Head", V(6.8, 8.9, 6.1), V(0, 0, 0.2), WHITE, M.SmoothPlastic)
	for _, s in { -1, 1 } do
		kit.oval("Head", V(1.95, 2.1, 0.8), V(s * 1.35, 0.7, 2.76), HOLE, M.SmoothPlastic, R(-6, s * 24, 0))
		kit.ball("Head", 0.3, V(s * 1.3, 0.62, 3.12), rgb(255, 58, 34), M.Neon, { name = "Eye" })
		kit.oval("Head", V(1.4, 1.1, 0.4), V(s * 1.95, -1.1, 2.42), rgb(176, 74, 62), M.SmoothPlastic, R(14, s * 34, 0))
	end
	kit.oval("Head", V(1.4, 2.2, 0.8), V(0, -2.3, 2.42), HOLE, M.SmoothPlastic, R(24, 0, 0))
	for i = 0, 4 do
		kit.box("Head", V(0.13, 0.55, 0.13), V(-0.42 + i * 0.21, -1.6, 2.86), WHITE, M.SmoothPlastic, R(20, 0, 0))
	end
	kit.cable("Head", { V(0.6, 4.1, 1.5), V(1, 2.6, 2.75), V(0.5, 1.6, 3.12), V(1.55, -0.4, 2.98), V(2.1, -2, 2.2) }, 0.07, HOLE, M.SmoothPlastic)
	kit.cable("Head", { V(1, 2.6, 2.75), V(2.1, 2.3, 2.3), V(2.8, 1.3, 1.6) }, 0.06, HOLE, M.SmoothPlastic)
	for i = 0, 25 do -- hair of torn cables
		local a = -1.9 + i / 25 * 3.8
		local x, z = math.sin(a) * 3.5, -1 - math.cos(a) * 2
		local l = rnd(9, 19)
		kit.cable("Head", { V(x * 0.5, 4.3, z * 0.3), V(x * 1.12, 2, z), V(x * 1.3 + rnd(-1, 1), -l * 0.5, z - rnd(0, 1)), V(x * 1.5 + rnd(-2, 2), -l, z - rnd(0, 2)) }, rnd(0.14, 0.27), DARK, M.Metal)
	end
	kit.group()
	-- two thin arms that hold the face
	for _, s in { -1, 1 } do
		local side = if s < 0 then "L" else "R"
		kit.limb("Arm" .. side, V(s * 1.6, 30, 1.6), V(s * 6, 26, 6), 0.6, 0.45, DARK, M.CorrodedMetal, 1, RUST)
		kit.limb("Forearm" .. side, V(s * 6, 26, 6), V(s * 3.4, 28.6, 12), 0.45, 0.35, DARK, M.CorrodedMetal, 1)
		kit.claws("Forearm" .. side, V(s * 3.4, 28.6, 12), V(0, 0.3, 0.8), 0.6, WHITE, 5)
	end

	finish(def, {
		Stand = {},
		Roar = {
			move = V(0, 2, -2),
			Torso = { -18, 0, 0 },
			Head = { -20, 0, 14 },
			Leg1L = { -26, 0, -34 },
			Leg1R = { -26, 0, 34 },
			Shin1L = { -20, 0, 10 },
			Shin1R = { -20, 0, -10 },
			ArmL = { -20, 0, -60 },
			ArmR = { -20, 0, 60 },
		},
		Stomp = {
			move = V(0, 4, -3),
			Pelvis = { -14, 0, 0 },
			Torso = { -10, 0, 0 },
			Leg1L = { -42, 0, -30 },
			Leg1R = { -42, 0, 30 },
			Leg2L = { -14, 0, -14 },
			Leg2R = { -14, 0, 14 },
			ArmL = { -40, 0, -30 },
			ArmR = { -40, 0, 30 },
		},
		Beam = {
			move = V(0, -1, 2),
			Torso = { 16, 0, 0 },
			Head = { -8, 0, 15 },
			ArmL = { 0, 0, -80 },
			ArmR = { 0, 0, 80 },
			Leg1L = { 0, 14, -6 },
			Leg1R = { 0, -14, 6 },
		},
		SwipeA = {
			move = V(0, 2, -2),
			Pelvis = { -8, 12, 0 },
			Torso = { -6, 20, 0 },
			Leg1R = { -20, 40, 48 },
			Shin1R = { 0, 0, 30 },
			Leg1L = { -10, 10, -12 },
			ArmR = { -30, 0, 50 },
		},
		SwipeB = {
			move = V(0, -2, 5),
			Pelvis = { 8, -14, 0 },
			Torso = { 12, -26, 0 },
			Head = { -6, 10, 0 },
			Leg1R = { -30, -58, 8 },
			Shin1R = { -34, 0, 0 },
			Leg1L = { 0, -8, -10 },
			ArmR = { -60, -20, 0 },
		},
	})
	-- she skitters: neighbouring legs move against each other
	function def.RunOffsets(phase: number)
		local out = {
			Pelvis = R(4 + math.sin(phase * 2) * 2, 0, math.sin(phase) * 3),
			Torso = R(12, math.sin(phase) * 5, 0),
			Head = R(-10, 0, math.sin(phase * 0.5) * 16),
			ArmL = R(-20 + math.sin(phase * 2) * 14, 0, -20),
			ArmR = R(-20 - math.sin(phase * 2) * 14, 0, 20),
		}
		for i = 1, 4 do
			for _, s in { -1, 1 } do
				local p = phase + (if (i + (if s > 0 then 1 else 0)) % 2 == 0 then math.pi else 0)
				local side = if s < 0 then "L" else "R"
				out["Leg" .. i .. side] = R(0, s * math.sin(p) * 17, s * math.max(0, math.cos(p)) * 16)
				out["Shin" .. i .. side] = R(0, 0, s * math.max(0, math.cos(p)) * -9)
			end
		end
		return out
	end
	function def.FallOffsets(a: number, b: number)
		local out = { Head = R(20 * a, 0, 40 * b), Torso = R(24 * a, 0, 0) }
		for i = 1, 4 do
			for _, s in { -1, 1 } do
				local side = if s < 0 then "L" else "R"
				out["Leg" .. i .. side] = R(0, 0, s * (18 * a + 30 * b))
				out["Shin" .. i .. side] = R(0, 0, s * -(30 * a + 66 * b)) -- legs curl up like a dead spider's
			end
		end
		return out
	end
	def.FallTilt = 150
end

------------------------------------------------------------------------
-- 2. The Lamplighter: very thin, a street lantern with an eye inside instead of a head
------------------------------------------------------------------------
do
	local def = {
		id = "Lamplighter",
		name = "THE LAMPLIGHTER",
		line = "where his light falls, you are seen",
		short = "The Lamplighter",
		color = rgb(255, 196, 107),
		beam = rgb(255, 206, 120),
		Step = 21,
		Boss = 2.5,
		Style = { Swipe = 3, Stomp = 2, Beam = 4 },
		Feet = { "FootL", "FootR" },
		Eye = { "Head", V(0, 4.6, 4.6) },
		Chest = { "Torso", V(0, 8, 2) },
	}
	local kit = newKit(def)
	local rnd = dice(1234)
	local BLACK, IRON, CLOTH, CLOTH2 = rgb(34, 36, 40), rgb(62, 54, 48), rgb(44, 47, 50), rgb(34, 36, 39)

	kit.bone("Pelvis", nil, V(0, 20.5, 0))
	kit.bone("Torso", "Pelvis", V(0, 22, 0))
	kit.bone("Head", "Torso", V(0, 36.4, 0.4))
	kit.bone("ArmL", "Torso", V(-5, 33.2, -1.6))
	kit.bone("ForearmL", "ArmL", V(-10.4, 25, 1))
	kit.bone("ArmR", "Torso", V(5, 33.2, -1.6))
	kit.bone("ForearmR", "ArmR", V(11.6, 30, 3))
	for _, s in { -1, 1 } do
		local side = if s < 0 then "L" else "R"
		local hip, knee, foot = V(s * 1.6, 21, 0), V(s * 3, 11, 2.4), V(s * 2.6, 0.9, -0.6)
		kit.bone("Thigh" .. side, "Pelvis", hip)
		kit.bone("Shin" .. side, "Thigh" .. side, knee)
		kit.bone("Foot" .. side, "Shin" .. side, foot)
		kit.limb("Thigh" .. side, hip, knee, 1, 0.65, BLACK, M.SmoothPlastic, 2, IRON)
		kit.limb("Shin" .. side, knee, foot, 0.65, 0.45, BLACK, M.SmoothPlastic, 2, BLACK)
		kit.claws("Foot" .. side, foot + V(0, -0.1, 0.2), V(0, -0.05, 0.7), 0.6, BLACK, 3)
	end
	kit.ball("Pelvis", 1.9, V(0, 20.6, 0), BLACK, M.SmoothPlastic)
	kit.limb("Torso", V(0, 20, 0), V(0, 33, -1.6), 1.7, 2.3, BLACK, M.SmoothPlastic, 2)
	for i = 0, 5 do -- ribs
		kit.disc("Torso", 2.4 + i * 0.17, 0.35, V(0, 23 + i * 1.7, -0.6), V(0, 1, 0.12), IRON, M.Metal)
	end
	kit.box("Torso", V(10.4, 1.5, 2.6), V(0, 33.4, -1.6), BLACK, M.SmoothPlastic)
	kit.ball("Torso", 1.5, V(-5, 33.3, -1.6), BLACK, M.SmoothPlastic)
	kit.ball("Torso", 1.5, V(5, 33.3, -1.6), BLACK, M.SmoothPlastic)
	-- the ragged cloak: strips round the shoulders, open in front
	for i = 0, 14 do
		local a = math.rad(118) + i / 14 * math.rad(304)
		local dir = V(math.cos(a), 0, math.sin(a))
		local top = V(dir.X * 4.4, 33.9, -1.4 + dir.Z * 2.9)
		local l = rnd(14, 24)
		local width = rnd(1.9, 2.9)
		local turn = CFrame.Angles(0, math.pi / 2 - a, 0)
		local color = if i % 2 == 0 then CLOTH else CLOTH2
		kit.add("Torso", "Block", V(width, l * 0.55, 0.22), CFrame.new(top) * turn * R(-8, 0, 0) * CFrame.new(0, -l * 0.27, 0), color, M.Fabric)
		kit.add("Torso", "Block", V(width * 0.62, l * 0.5, 0.18), CFrame.new(top) * turn * R(-8, 0, rnd(-5, 5)) * CFrame.new(rnd(-0.4, 0.4), -l * 0.76, 0.1), color, M.Fabric)
	end
	for i = 0, 6 do -- collar
		local a = math.pi + i / 6 * math.pi
		kit.box("Torso", V(1.7, 2.6, 0.3), V(math.cos(a) * 3.1, 35, -1.6 + math.sin(a) * 1.8), CLOTH2, M.Fabric, CFrame.Angles(0, math.pi / 2 - a, 0) * R(16, 0, 0))
	end
	kit.limb("Torso", V(0, 33, -1.6), V(0, 37.6, 1.2), 0.85, 0.6, BLACK, M.SmoothPlastic, 2)
	-- the lantern
	kit.group(CFrame.new(0, 41, 2.6) * R(9, 0, -9))
	kit.disc("Head", 2.05, 5.2, V(0, 0, 0), V(0, 1, 0), rgb(255, 214, 150), M.Glass, { transparency = 0.72 })
	for i = 0, 5 do
		local a = i / 6 * math.pi * 2
		kit.limb("Head", V(math.sin(a) * 1.7, -2.7, math.cos(a) * 1.7), V(math.sin(a) * 2.7, 2.7, math.cos(a) * 2.7), 0.2, 0.2, IRON, M.Metal, 1)
	end
	for i = 0, 3 do
		kit.disc("Head", 3.5 - i * 0.95, 0.75, V(0, 3 + i * 0.68, 0), V(0, 1, 0), IRON, M.Metal)
	end
	kit.disc("Head", 2, 0.9, V(0, -3, 0), V(0, 1, 0), IRON, M.Metal)
	kit.limb("Head", V(0, 5.4, 0), V(0, 7.4, 0), 0.26, 0.1, IRON, M.Metal, 1)
	kit.ball("Head", 1.5, V(0, 0, 0.3), rgb(255, 200, 112), M.Neon, { name = "Eye", light = { kind = "PointLight", color = rgb(255, 196, 110), range = 34, brightness = 2.4 } })
	kit.oval("Head", V(0.62, 2.1, 0.7), V(0, 0, 1.62), HOLE, M.SmoothPlastic)
	kit.box("Head", V(0.4, 0.4, 0.4), V(0, 0, 2.2), HOLE, M.SmoothPlastic, nil, { transparency = 1, light = { kind = "SpotLight", color = rgb(255, 204, 130), range = 60, brightness = 5, angle = 46 } })
	kit.group()
	-- arms: one hangs to the knees, one is raised
	kit.limb("ArmL", V(-5, 33.2, -1.6), V(-10.4, 25, 1), 0.9, 0.62, BLACK, M.SmoothPlastic, 2, IRON)
	kit.limb("ForearmL", V(-10.4, 25, 1), V(-9.4, 9, 6), 0.62, 0.45, BLACK, M.SmoothPlastic, 2, BLACK)
	kit.claws("ForearmL", V(-9.4, 9, 6), V(0, -1, 0.3), 1.1, BLACK, 5)
	kit.limb("ArmR", V(5, 33.2, -1.6), V(11.6, 30, 3), 0.9, 0.62, BLACK, M.SmoothPlastic, 2, IRON)
	kit.limb("ForearmR", V(11.6, 30, 3), V(10.4, 40, 9), 0.62, 0.45, BLACK, M.SmoothPlastic, 2, BLACK)
	kit.claws("ForearmR", V(10.4, 40, 9), V(0, 1, 0.25), 1.1, BLACK, 5)

	finish(def, {
		Stand = { ArmR = { 24, 0, 0 } },
		Roar = {
			Torso = { -16, 0, 0 },
			Head = { -18, 0, 12 },
			ArmL = { -40, 0, -66 },
			ArmR = { -10, 0, 34 },
			ForearmL = { -30, 0, 0 },
		},
		Stomp = {
			move = V(0, 1, 0),
			Torso = { -10, 0, 0 },
			ThighR = { -64, 0, 0 },
			ShinR = { 58, 0, 0 },
			ArmL = { -110, 0, -20 },
			ArmR = { -34, 0, 14 },
		},
		Beam = {
			Torso = { 20, 0, 0 },
			Head = { -8, 0, 9 },
			ArmL = { 20, 0, -40 },
			ArmR = { 60, 0, 30 },
			ThighL = { -20, 0, 0 },
			ShinL = { 20, 0, 0 },
			ThighR = { 14, 0, 0 },
		},
		SwipeA = {
			move = V(0, 0, -2),
			Torso = { -8, -46, 0 },
			Head = { 0, 36, 0 },
			ArmR = { -30, -30, 26 },
			ForearmR = { -12, 0, 0 },
			ArmL = { -20, 0, -30 },
		},
		SwipeB = {
			move = V(0, -2, 7),
			Torso = { 30, 40, 0 },
			Head = { -20, -30, 0 },
			ArmR = { 40, 24, -20 },
			ForearmR = { 70, 0, 0 },
			ArmL = { 30, 0, -50 },
			ThighR = { -40, 0, 0 },
			ShinR = { 34, 0, 0 },
			ThighL = { 28, 0, 0 },
		},
	})
	function def.RunOffsets(phase: number)
		local sin, cos = math.sin(phase), math.cos(phase)
		return {
			ThighL = R(sin * 38, 0, 0),
			ShinL = R(math.max(0, -cos) * 48, 0, 0),
			ThighR = R(-sin * 38, 0, 0),
			ShinR = R(math.max(0, cos) * 48, 0, 0),
			Torso = R(20 + math.abs(sin) * 4, sin * 9, 0),
			Head = R(-22, -sin * 16, math.sin(phase * 0.5) * 9), -- the light searches the street
			ArmL = R(-sin * 34, 0, -14),
			ArmR = R(8 + sin * 22, 0, 0),
		}
	end
	function def.FallOffsets(a: number, b: number)
		return {
			ThighL = R(-50 * a + 40 * b, 0, 0),
			ShinL = R(80 * a - 40 * b, 0, 0),
			ThighR = R(-44 * a + 50 * b, 0, 0),
			ShinR = R(74 * a - 60 * b, 0, 0),
			Head = R(30 * a - 40 * b, 0, 30 * b),
			ArmL = R(-20 * b, 0, -70 * b),
			ArmR = R(30 * a, 0, 60 * b),
		}
	end
end

------------------------------------------------------------------------
-- 3. The Janitor: a huge worker with a smooth white mask; he scrubs people away
------------------------------------------------------------------------
do
	local def = {
		id = "Janitor",
		name = "THE JANITOR",
		line = "he scrubs away everything that moves",
		short = "The Janitor",
		color = rgb(214, 232, 196),
		beam = rgb(170, 255, 120),
		Step = 15,
		Boss = 2.8,
		Style = { Swipe = 5, Stomp = 2, Beam = 2 },
		Feet = { "FootL", "FootR" },
		Eye = { "Head", V(0, 1, 5) },
		Chest = { "Torso", V(0, 6, 6) },
	}
	local kit = newKit(def)
	local rnd = dice(4242)
	local COAT, COAT2, APRON, RUBBER = rgb(62, 70, 64), rgb(50, 57, 52), rgb(74, 66, 50), rgb(32, 35, 38)
	local WHITE, TOOL, WOOD = rgb(232, 226, 212), rgb(128, 122, 108), rgb(96, 78, 56)

	kit.bone("Pelvis", nil, V(0, 19, 0))
	kit.bone("Torso", "Pelvis", V(0, 23, 0))
	kit.bone("Head", "Torso", V(0, 32, 2.6))
	for _, s in { -1, 1 } do
		local side = if s < 0 then "L" else "R"
		local hip, knee, foot = V(s * 3, 17, 0), V(s * 4, 8.4, 1.6), V(s * 4.2, 1.5, -0.6)
		kit.bone("Thigh" .. side, "Pelvis", hip)
		kit.bone("Shin" .. side, "Thigh" .. side, knee)
		kit.bone("Foot" .. side, "Shin" .. side, foot)
		kit.limb("Thigh" .. side, hip, knee, 2.4, 1.9, COAT, M.Fabric, 2, COAT)
		kit.limb("Shin" .. side, knee, foot, 2.1, 1.8, RUBBER, M.SmoothPlastic, 2)
		kit.box("Foot" .. side, V(3.8, 2, 5.4), V(s * 4.4, 1, 0.6), RUBBER, M.SmoothPlastic, R(0, s * 9, 0))
		kit.oval("Foot" .. side, V(4.2, 2.6, 3.8), V(s * 4.7, 1.1, 3.4), RUBBER, M.SmoothPlastic)
	end
	-- the body: belly, chest, hump
	kit.oval("Pelvis", V(11.4, 12.4, 9.6), V(0, 19, 0), COAT, M.Fabric)
	kit.oval("Torso", V(15.6, 14.6, 12.4), V(0, 28.6, -1.6), COAT, M.Fabric)
	kit.oval("Torso", V(15.6, 8.8, 9.8), V(0, 33.6, -4), COAT2, M.Fabric)
	-- the leather apron: planks around the front
	for i = -2, 2 do
		local a = i * 0.36
		local x, z = math.sin(a), math.cos(a)
		local turn = CFrame.Angles(0, a, 0)
		kit.add("Torso", "Block", V(2.7, 8.6, 0.5), CFrame.new(x * 6.6, 27.4, z * 6.3 - 0.4) * turn * R(4, 0, 0), APRON, M.Leather)
		kit.add("Pelvis", "Block", V(3, 13.5 + rnd(-1.4, 1), 0.5), CFrame.new(x * 7.4, 16.6, z * 6.6 - 0.1) * turn * R(-5, 0, 0), APRON, M.Leather)
	end
	for i = 0, 5 do -- dark drips on the apron
		local a = rnd(-0.6, 0.6)
		kit.add("Pelvis", "Block", V(rnd(0.3, 0.8), rnd(3, 8), 0.2), CFrame.new(math.sin(a) * 7.7, rnd(13, 20), math.cos(a) * 6.9 + 0.12) * CFrame.Angles(0, a, 0) * R(-5, 0, 0), rgb(60, 50, 38), M.SmoothPlastic)
	end
	kit.box("Pelvis", V(12, 1, 0.7), V(0, 23.2, 6.5), RUBBER, M.SmoothPlastic)
	kit.box("Pelvis", V(5, 3.6, 0.8), V(0, 19.4, 7.2), RUBBER, M.SmoothPlastic, R(-5, 0, 0))
	for _, t in { { -1.4, 3 }, { -0.3, 4 }, { 0.9, 3.4 } } do
		kit.limb("Pelvis", V(t[1], 20, 7.6), V(t[1] + 0.2, 20 + t[2], 7.8), 0.24, 0.34, TOOL, M.CorrodedMetal, 1)
	end
	for _, s in { -1, 1 } do
		kit.cable("Torso", { V(s * 3.6, 31, 5.4), V(s * 4, 35.8, 1), V(s * 2.4, 37, -5) }, 0.45, RUBBER, M.SmoothPlastic)
	end
	kit.disc("Torso", 1.4, 3, V(5.4, 36.8, -4), V(0.3, 1, 0), TOOL, M.CorrodedMetal) -- a canister on the back
	-- the mask
	kit.group(CFrame.new(0, 34.6, 4.9) * R(8, 0, 11))
	kit.oval("Head", V(7, 7.7, 7), V(0, 0.4, -0.6), RUBBER, M.SmoothPlastic)
	kit.oval("Head", V(6, 8, 5.3), V(0, 0.2, 0.5), WHITE, M.SmoothPlastic)
	for _, s in { -1, 1 } do
		kit.oval("Head", V(1.6, 2.2, 0.9), V(s * 1.25, 0.9, 2.72), HOLE, M.SmoothPlastic, R(-8, s * 20, 0))
		kit.ball("Head", 0.22, V(s * 1.22, 0.8, 3.14), rgb(255, 244, 214), M.Neon, { name = "Eye" })
		for i = 0, 1 do
			kit.cable("Head", { V(s * (1 + i * 0.5), -0.2, 2.98), V(s * (1.05 + i * 0.5), -1.5, 2.84), V(s * (0.9 + i * 0.5), -2.6 - i * 0.5, 2.36) }, 0.09, HOLE, M.SmoothPlastic)
		end
	end
	local grin = { V(-1.8, -1.2, 2.5), V(-0.9, -2, 2.66), V(0, -2.25, 2.7), V(0.9, -2, 2.66), V(1.8, -1.2, 2.5) }
	kit.cable("Head", grin, 0.2, HOLE, M.SmoothPlastic)
	for i = 1, 4 do
		for k = 0, 1 do
			local p = grin[i]:Lerp(grin[i + 1], 0.25 + k * 0.5)
			kit.box("Head", V(0.12, 0.85, 0.2), p + V(0, 0, 0.1), HOLE, M.SmoothPlastic)
		end
	end
	kit.disc("Head", 3.6, 1.5, V(0, 3.4, -0.3), V(0, 1, -0.12), COAT2, M.Fabric)
	kit.disc("Head", 3.3, 0.3, V(0, 2.9, 1.2), V(0, 1, 0.14), RUBBER, M.SmoothPlastic)
	kit.group()
	-- arms in rubber gloves; the right one holds the mop
	for _, s in { -1, 1 } do
		local side = if s < 0 then "L" else "R"
		local shoulder = V(s * 9, 32.6, -2.6)
		local elbow = if s < 0 then V(-13, 21, 0.4) else V(14.4, 23.4, 1)
		local hand = if s < 0 then V(-12.6, 8.6, 4.6) else V(13, 15.6, 8)
		kit.bone("Arm" .. side, "Torso", shoulder)
		kit.bone("Forearm" .. side, "Arm" .. side, elbow)
		kit.ball("Arm" .. side, 3.2, shoulder, COAT, M.Fabric)
		kit.limb("Arm" .. side, shoulder, elbow, 2.6, 1.9, COAT, M.Fabric, 2, COAT2)
		kit.limb("Forearm" .. side, elbow, hand, 1.9, 1.5, RUBBER, M.SmoothPlastic, 2, RUBBER)
		kit.disc("Forearm" .. side, 2.3, 0.9, elbow:Lerp(hand, 0.18), hand - elbow, RUBBER, M.SmoothPlastic)
	end
	kit.claws("ForearmL", V(-12.6, 8.6, 4.6), V(0, -1, 0.15), 1, RUBBER, 4)
	kit.claws("ForearmR", V(13, 15.6, 8.4), V(0, -0.35, 0.5), 0.55, RUBBER, 4)
	kit.limb("ForearmR", V(12, 40, 5.6), V(14.4, 3.4, 11), 0.5, 0.5, WOOD, M.Wood, 1)
	kit.box("ForearmR", V(7.4, 1.5, 2.6), V(14.5, 3.4, 11.2), RUBBER, M.SmoothPlastic, R(0, 8, 0))
	for i = 0, 17 do
		local x, z = 14.5 - 3.3 + (i % 9) / 8 * 6.6, 11.2 + (if i < 9 then -0.6 else 0.7)
		kit.cable("ForearmR", { V(x, 3, z), V(x + rnd(-1, 1), 1.3, z + rnd(0.4, 1.6)), V(x + rnd(-2, 2), 0.25, z + rnd(1, 4)) }, rnd(0.2, 0.36), if i % 4 == 0 then rgb(110, 44, 34) else rgb(52, 50, 48), M.Fabric)
	end
	kit.box("Head", V(0.4, 0.4, 0.4), V(0, 33, 8.6), HOLE, M.SmoothPlastic, nil, { transparency = 1, light = { kind = "PointLight", color = rgb(226, 236, 206), range = 18, brightness = 1.2 } })

	finish(def, {
		Stand = {},
		Roar = {
			Torso = { -14, 0, 0 },
			Head = { -16, 0, 18 },
			ArmL = { -30, 0, -64 },
			ArmR = { -30, 0, 40 },
			ForearmL = { -24, 0, 0 },
		},
		Stomp = {
			move = V(0, 1, 0),
			Torso = { -16, 0, 0 },
			ArmL = { -140, 0, -10 },
			ArmR = { -130, 0, 10 },
			ThighR = { -50, 0, 0 },
			ShinR = { 44, 0, 0 },
		},
		Beam = {
			Torso = { 18, 0, 0 },
			Head = { -10, 0, 11 },
			ArmL = { 10, 0, -40 },
			ArmR = { 0, 0, 40 },
		},
		SwipeA = {
			Torso = { -6, -50, 0 },
			Head = { 0, 40, 0 },
			ArmR = { -60, 0, 50 },
			ForearmR = { -30, 0, 0 },
			ArmL = { -20, 0, -20 },
		},
		SwipeB = {
			move = V(0, -2, 6),
			Torso = { 22, 52, 0 },
			Head = { -12, -40, 0 },
			ArmR = { -76, 10, 0 },
			ForearmR = { -14, 0, 0 },
			ArmL = { 24, 0, -40 },
			ThighR = { -34, 0, 0 },
			ShinR = { 30, 0, 0 },
			ThighL = { 22, 0, 0 },
		},
	})
	function def.RunOffsets(phase: number)
		local sin, cos = math.sin(phase), math.cos(phase)
		return {
			Pelvis = R(0, sin * 6, cos * 5), -- he waddles
			ThighL = R(sin * 34, 0, 0),
			ShinL = R(math.max(0, -cos) * 44, 0, 0),
			ThighR = R(-sin * 34, 0, 0),
			ShinR = R(math.max(0, cos) * 44, 0, 0),
			Torso = R(14, sin * 10, 0),
			Head = R(-14, -sin * 8, sin * 8),
			ArmL = R(-70 - sin * 26, 0, -6), -- one hand reaches for you
			ForearmL = R(-26, 0, 0),
			ArmR = R(-24 + sin * 18, 0, 10),
		}
	end
	function def.FallOffsets(a: number, b: number)
		return {
			ThighL = R(-60 * a + 50 * b, 0, -8 * b),
			ShinL = R(80 * a - 60 * b, 0, 0),
			ThighR = R(-60 * a + 44 * b, 0, 10 * b),
			ShinR = R(80 * a - 50 * b, 0, 0),
			Head = R(-10 * a - 16 * b, 0, 24 * b),
			ArmL = R(-30 * b, 0, -76 * b),
			ArmR = R(-16 * b, 0, 70 * b),
		}
	end
end

-- The monster of a difficulty (1..3).
function Monsters.Get(index: number?)
	return Monsters[math.clamp(math.floor(index or 1), 1, #Monsters)]
end

return Monsters
