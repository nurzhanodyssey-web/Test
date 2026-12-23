--!nonstrict
-- Builds a world: the ruined street of the chase, the safe-zone plaza, the kneeling giant covered
-- in dirt and the monster. Everything is anchored parts, made once when the world server starts.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Config = require(Shared.Config)
local DirtData = require(Shared.DirtData)
local GiantDef = require(Shared.GiantDef)
local Monsters = require(Shared.Monsters)
local Rig = require(Shared.Rig)
local L = require(Shared.WorldLayout)
local Build = require(script.Parent.Build)
local Mood = require(script.Parent.Mood)
local Ruins = require(script.Parent.Ruins)

local WorldBuilder = {}

local V = Vector3.new
local M = Enum.Material
local rgb = Color3.fromRGB
local rad = math.rad
local VERTICAL = CFrame.Angles(0, 0, rad(90))

local ROAD = rgb(76, 78, 86)
local SIDEWALK = rgb(118, 115, 112)
local CONCRETE = rgb(128, 124, 118)
local FRAME = rgb(48, 52, 62)
local CYAN = rgb(255, 190, 110) -- all the lights of the safe zone: warm lamps
local AMBER = rgb(255, 186, 60)
local RED = rgb(255, 60, 50)

local function invisibleWall(parent: Instance, size: Vector3, cf: CFrame, name: string?)
	return Build.Box(parent, size, cf, rgb(255, 255, 255), M.SmoothPlastic, {
		Transparency = 1,
		CanQuery = false,
		CastShadow = false,
		Name = name or "Boundary",
	})
end

-- Invisible holder for particles.
local function emitterAt(parent: Instance, pos: Vector3, opts)
	local p = Build.Decor(parent, V(1, 1, 1), CFrame.new(pos), rgb(0, 0, 0), M.SmoothPlastic, { Transparency = 1, Name = "Emitter" })
	return Build.Emitter(p, opts)
end

------------------------------------------------------------------------
-- The street: from the metro exit (z = 552) down to the safe-zone gate (z = 112)
------------------------------------------------------------------------
local function buildBus(parent: Instance, cf: CFrame)
	Build.Box(parent, V(9.5, 9, 34), cf, rgb(206, 164, 62), M.Metal)
	Build.Box(parent, V(7, 0.3, 30), cf * CFrame.new(0.6, 4.55, 0), rgb(30, 36, 46), M.Glass, { Reflectance = 0.2 })
	Build.Box(parent, V(1.2, 9.1, 34.2), cf * CFrame.new(2.9, 0, 0), rgb(236, 232, 220), M.Metal)
	for _, z in { -11, 11 } do
		for _, y in { -3, 3 } do
			Build.Cyl(parent, 1.4, 3.6, cf * CFrame.new(-5.1, y, z), rgb(30, 30, 34), M.Rubber)
			Build.Cyl(parent, 1.6, 1.6, cf * CFrame.new(-5.1, y, z), rgb(150, 150, 156), M.Metal)
		end
	end
	for _, y in { -2.8, 2.8 } do
		local light = Build.Box(parent, V(1.2, 1.6, 0.4), cf * CFrame.new(-2.4, y, 17.1), rgb(255, 236, 180), M.Neon, { CanCollide = false })
		light:AddTag("Flicker")
	end
	Build.Decor(parent, V(4, 0.2, 7), cf * CFrame.new(-1, 4.7, -8), rgb(116, 62, 40), M.CorrodedMetal)
end

local function buildMonorail(parent: Instance, rand, z: number)
	for _, s in { -1, 1 } do
		Build.Box(parent, V(4, 31, 4), CFrame.new(s * 30, 15.5, z), CONCRETE, M.Concrete)
		Build.Box(parent, V(8, 3, 7), CFrame.new(s * 30, 32, z), CONCRETE, M.Concrete)
	end
	Build.Box(parent, V(28, 3, 5), CFrame.new(29, 35, z) * CFrame.Angles(0, 0, rad(-3)), rgb(150, 148, 146), M.Concrete)
	Build.Box(parent, V(24, 3, 5), CFrame.new(-27, 31, z) * CFrame.Angles(0, 0, rad(16)), rgb(150, 148, 146), M.Concrete)
	for _, x in { 15, -16 } do
		for k = -1, 1 do
			Build.Decor(parent, V(4, 0.3, 0.3), CFrame.new(x, 34 + k * 0.7 - (if x < 0 then 6 else 0), z + k * 1.4) * CFrame.Angles(0, 0, rad(rand(-25, 25))), rgb(116, 62, 40), M.CorrodedMetal)
		end
	end
	-- derailed car: nose dug into the road
	local car = CFrame.new(-11, 9, z - 2) * CFrame.Angles(rad(-32), rad(12), 0)
	Build.Box(parent, V(9, 8, 30), car, rgb(198, 204, 214), M.Metal)
	Build.Box(parent, V(9.2, 2.4, 25), car * CFrame.new(0, 1.3, 0), rgb(26, 32, 42), M.Glass, { Reflectance = 0.2 })
	Build.Box(parent, V(7, 5, 3), car * CFrame.new(0, -0.6, -16), rgb(160, 166, 176), M.Metal)
	local stripe = Build.Box(parent, V(9.3, 0.5, 30.2), car * CFrame.new(0, -1.4, 0), CYAN, M.Neon, { CanCollide = false })
	stripe:AddTag("Flicker")
	emitterAt(parent, (car * CFrame.new(0, 3, 15)).Position, { texture = "sparkles", color = AMBER, size = 0.5, rate = 14, speed = 9, lifetime = 0.6, spread = 60, lightEmission = 1, accel = V(0, -40, 0) })
end

local function buildMetro(parent: Instance, cf: CFrame)
	Build.Box(parent, V(20, 0.8, 16), cf * CFrame.new(0, 0.6, 0), rgb(120, 118, 116), M.Concrete)
	for _, s in { -1, 1 } do
		Build.Box(parent, V(1.2, 9, 16), cf * CFrame.new(s * 9.4, 5, 0), rgb(84, 90, 102), M.Metal)
		Build.Box(parent, V(0.4, 7, 14), cf * CFrame.new(s * 8.6, 4.6, 0), rgb(120, 200, 230), M.Glass, { Transparency = 0.55 })
	end
	Build.Box(parent, V(20, 9, 1), cf * CFrame.new(0, 5, 7.6), rgb(84, 90, 102), M.Metal)
	Build.Box(parent, V(22, 1, 18), cf * CFrame.new(0, 10, 0) * CFrame.Angles(rad(4), 0, 0), FRAME, M.Metal)
	-- stairs going down into the dark
	Build.Decor(parent, V(14, 0.1, 12), cf * CFrame.new(0, 1.06, 1), rgb(8, 8, 12), M.SmoothPlastic)
	for i = 0, 3 do
		Build.Box(parent, V(14, 0.5, 1.2), cf * CFrame.new(0, 1.2 - i * 0.1, -4.6 + i * 1.3), rgb(150, 146, 140), M.Concrete, { CanCollide = false })
	end
	Ruins.HoloSign(parent, cf * CFrame.new(0, 12.6, -8.4), 16, "METRO", RED)
	local lamp = Build.Box(parent, V(10, 0.3, 0.6), cf * CFrame.new(0, 9.2, -3), rgb(255, 236, 200), M.Neon, { CanCollide = false })
	Build.Light(lamp, rgb(255, 226, 180), 22, 1.6)
	lamp:AddTag("Flicker")
end

local function buildOverpass(parent: Instance, rand)
	local z = L.OverpassZ
	for _, s in { -1, 1 } do
		Build.Box(parent, V(6, 26, 8), CFrame.new(s * 36, 13, z), CONCRETE, M.Concrete)
		Build.Box(parent, V(10, 3, 12), CFrame.new(s * 36, 27.5, z), CONCRETE, M.Concrete)
	end
	-- left deck still up, right deck collapsed; the monster walks through the hole
	Build.Box(parent, V(34, 3, 18), CFrame.new(-32, 30.5, z) * CFrame.Angles(0, 0, rad(-2)), rgb(92, 92, 96), M.Asphalt)
	Build.Box(parent, V(34, 3, 18), CFrame.new(29, 13.5, z) * CFrame.Angles(0, 0, rad(38)), rgb(92, 92, 96), M.Asphalt)
	for _, d in { -8.6, 8.6 } do
		Build.Box(parent, V(34, 2.2, 0.5), CFrame.new(-32, 33, z + d) * CFrame.Angles(0, 0, rad(-2)), rgb(170, 60, 46), M.Metal)
	end
	Ruins.Rubble(parent, rand, V(-18, 0, z - 3), 8)
	Ruins.Rubble(parent, rand, V(19, 0, z - 8), 10)
	Ruins.Car(parent, rand, CFrame.new(-26, 32, z) * CFrame.Angles(0, rad(70), rad(-4)))
	emitterAt(parent, V(-16, 2, z), { texture = "smoke", color = rgb(60, 58, 62), size = NumberSequence.new(4, 12), rate = 5, speed = 5, lifetime = 5, spread = 10, transparency = 0.6 })
end

local function buildStreet(parent: Instance, rand)
	local folder = Instance.new("Folder")
	folder.Name = "Street"
	local z0, z1 = L.GateZ - 12, L.StreetEndZ + 20
	local len, mid = z1 - z0, (z0 + z1) / 2

	Build.Box(folder, V(46, 0.4, len), CFrame.new(0, 0, mid), ROAD, M.Asphalt) -- top at 0.2
	for _, s in { -1, 1 } do
		Build.Box(folder, V(10, 1, len), CFrame.new(s * 28.4, 0.25, mid), SIDEWALK, M.Concrete)
		Build.Box(folder, V(0.8, 1.1, len), CFrame.new(s * 23.2, 0.25, mid), rgb(150, 146, 138), M.Concrete)
		for z = z0 + 14, z1 - 10, 22 do
			if rand() < 0.8 then
				Build.Decor(folder, V(0.4, 0.06, 16), CFrame.new(s * 20.6, 0.23, z), rgb(206, 204, 196), M.SmoothPlastic)
			end
		end
		invisibleWall(folder, V(1, 70, len), CFrame.new(s * 33, 35, mid))
	end
	for z = z0 + 8, z1 - 8, 12 do
		if rand() < 0.72 then
			Build.Decor(folder, V(0.5, 0.06, 6), CFrame.new(rand(-0.2, 0.2), 0.23, z), rgb(222, 194, 104), M.SmoothPlastic)
		end
	end
	for _ = 1, 56 do
		Build.Decor(folder, V(0.25, 0.05, rand(3, 10)), CFrame.new(rand(-21, 21), 0.22, rand(z0, z1)) * CFrame.Angles(0, rand(0, 3.1), 0), rgb(30, 31, 35), M.Slate)
	end
	for _ = 1, 46 do
		local x = rand(-24, 24)
		Ruins.Grass(folder, rand, V(x, if math.abs(x) > 23 then 0.75 else 0.2, rand(z0, z1)))
	end
	for _ = 1, 12 do
		Ruins.Puddle(folder, rand, V(rand(-17, 17), 0.2, rand(z0 + 20, z1 - 20)))
	end
	-- glowing arrows on the road: run this way
	for z = L.StartLineZ - 14, L.GateZ + 24, -46 do
		for _, s in { -1, 1 } do
			local a = Build.Decor(folder, V(0.9, 0.08, 6), CFrame.new(s * 2, 0.26, z) * CFrame.Angles(0, rad(s * 40), 0), CYAN, M.Neon)
			a:AddTag("Blink")
		end
	end

	-- houses on both sides, silhouettes behind them
	for _, s in { -1, 1 } do
		local z = L.GateZ + 24
		while z < z1 + 10 do
			local w, d = rand(18, 30), rand(18, 28)
			local pos = V(s * (34.5 + d / 2 + rand(0, 3)), 0, z + w / 2)
			if rand() < 0.93 then
				Ruins.Tower(folder, rand, CFrame.lookAt(pos, pos - V(s, 0, 0)), w, d, rand(40, 120))
			else
				Ruins.Rubble(folder, rand, pos, 9)
			end
			z += w + rand(2, 8)
		end
	end
	local side = 1
	for z = 136, 590, 32 do
		side = -side
		local pos = V(side * 25.4, 0.75, z)
		Ruins.Lamp(folder, rand, CFrame.lookAt(pos, pos - V(side, 0, 0)), if rand() < 0.4 then CYAN else nil)
	end

	-- obstacles; every row leaves a free lane at least 10 studs wide
	local function car(x: number, z: number, deg: number)
		Ruins.Car(folder, rand, CFrame.new(x, 0.2, z) * CFrame.Angles(0, rad(deg), 0))
	end
	local function barrier(x: number, z: number, deg: number)
		Ruins.Barrier(folder, CFrame.new(x, 0.2, z) * CFrame.Angles(0, rad(deg), 0))
	end
	car(-15, 516, 15)
	barrier(12, 522, 8)
	car(10, 482, 70)
	barrier(-17, 452, -6)
	barrier(-8.5, 450, 10)
	car(16, 446, -10)
	buildMonorail(folder, rand, 412)
	buildBus(folder, CFrame.new(9, 4.7, 372) * CFrame.Angles(0, rad(62), 0))
	car(-14, 332, 35)
	car(14, 322, -20)
	Build.Beam(folder, V(-22, 0.8, 294), V(1, 0.8, 288), 0.9, rgb(52, 54, 62), M.Metal)
	Ruins.Container(folder, rand, CFrame.new(17.5, 0.2, 292) * CFrame.Angles(0, rad(6), 0))
	car(-9, 250, 80)
	barrier(15, 214, -12)
	barrier(6, 211, 9)
	car(-16, 178, 5)
	car(15, 168, -25)
	for _, s in { -1, 1 } do
		barrier(s * 18, 136, s * 20)
		local b = Build.Ball(folder, 1.2, V(s * 18, 3.9, 136), RED, M.Neon, { CanCollide = false })
		b:AddTag("Blink")
	end

	-- road signs: how far to the safe zone
	for _, d in { { 24, 470 }, { -24, 350 }, { 24, 230 } } do
		local pos = V(d[1], 9, d[2])
		Build.Box(folder, V(0.8, 12, 0.8), CFrame.new(pos.X, 6, pos.Z), FRAME, M.Metal)
		local face = V(0, 0, 1) + V(-math.sign(d[1]) * 0.35, 0, 0)
		Ruins.HoloSign(folder, CFrame.lookAt(pos + V(0, 3, 0), pos + V(0, 3, 0) + face), 13, string.format("SAFE ZONE %dm", math.floor((d[2] - L.GateZ) / 3)), CYAN)
	end
	-- cables with lanterns between the houses, a crossing at the start and near the gate
	for i, z in { 536, 484, 436, 344, 268, 196 } do
		local y = 19 + (i % 3) * 4
		Ruins.Cable(folder, rand, V(-32, y, z), V(32, y + rand(-3, 3), z + rand(-14, 14)), if i % 2 == 0 then rgb(255, 176, 90) else rgb(90, 220, 255))
	end
	for _, z in { 556, 150 } do
		for i = -4, 4 do
			Build.Decor(folder, V(2.4, 0.06, 9), CFrame.new(i * 4.7, 0.225, z), rgb(206, 204, 196), M.SmoothPlastic)
		end
	end
	-- steam from the drains
	for _, p in { V(-19, 0.3, 500), V(18, 0.3, 420), V(-19, 0.3, 300), V(18, 0.3, 190) } do
		emitterAt(folder, p, { texture = "smoke", color = rgb(210, 214, 222), size = NumberSequence.new(2, 9), rate = 5, speed = 6, lifetime = 3, spread = 8, transparency = 0.7 })
	end

	buildMetro(folder, CFrame.new(20, 0, 578))
	buildOverpass(folder, rand)
	invisibleWall(folder, V(68, 70, 1), CFrame.new(0, 35, 594), "BackWall")
	local startWall = invisibleWall(folder, V(68, 70, 1), CFrame.new(0, 35, L.StartLineZ), "StartWall")
	folder.Parent = parent
	return startWall
end

------------------------------------------------------------------------
-- The safe-zone gate: its energy wall closes behind the team
------------------------------------------------------------------------
local function buildGate(parent: Instance)
	local folder = Instance.new("Folder")
	folder.Name = "Gate"
	for _, s in { -1, 1 } do
		Build.Box(folder, V(7, 40, 8), CFrame.new(s * 27, 20, L.GateZ), FRAME, M.Metal)
		Build.Box(folder, V(8.4, 3, 9.4), CFrame.new(s * 27, 1.5, L.GateZ), rgb(70, 74, 86), M.DiamondPlate)
		Build.Box(folder, V(8.4, 4, 9.4), CFrame.new(s * 27, 41, L.GateZ), rgb(70, 74, 86), M.Metal)
		for _, k in { -1, 1 } do
			Build.Decor(folder, V(0.4, 34, 0.6), CFrame.new(s * 23.4, 20, L.GateZ + k * 2.6), CYAN, M.Neon)
		end
		for y = 8, 32, 8 do
			Build.Box(folder, V(7.4, 0.8, 8.4), CFrame.new(s * 27, y, L.GateZ), rgb(255, 196, 40), M.Metal)
		end
		local orb = Build.Ball(folder, 4, V(s * 27, 45, L.GateZ), CYAN, M.Neon, { CanCollide = false })
		Build.Light(orb, CYAN, 40, 2)
		orb:AddTag("Blink")
	end
	local top = Instance.new("Folder") -- the monster breaks it when it comes back
	top.Name = "Top"
	top.Parent = folder
	Build.Box(top, V(48, 3, 4), CFrame.new(0, 40, L.GateZ), FRAME, M.Metal)
	Ruins.HoloSign(top, CFrame.lookAt(V(0, 34, L.GateZ + 2.4), V(0, 34, L.GateZ + 20)), 30, "SAFE ZONE", CYAN)
	Ruins.HoloSign(top, CFrame.new(0, 34, L.GateZ - 2.4), 30, "STREET CLOSED", RED)
	local wall = Build.Box(folder, V(66, 38, 0.8), CFrame.new(0, 19, L.GateZ), CYAN, M.ForceField, {
		Transparency = 1,
		CanCollide = false,
		CanQuery = false,
		CastShadow = false,
		Name = "EnergyWall",
	})
	folder.Parent = parent
	return { folder = folder, wall = wall, top = top }
end

------------------------------------------------------------------------
-- The plaza around the giant
------------------------------------------------------------------------
local FLOWERS = { rgb(255, 120, 170), rgb(255, 214, 92), rgb(150, 130, 255), rgb(255, 255, 255), rgb(255, 130, 90) }

local function flowerBed(parent: Instance, rand, pos: Vector3)
	Build.Cyl(parent, 1.3, 12, CFrame.new(pos + V(0, 0.65, 0)) * VERTICAL, rgb(140, 136, 128), M.Slate)
	Build.Cyl(parent, 0.4, 10.6, CFrame.new(pos + V(0, 1.2, 0)) * VERTICAL, rgb(74, 54, 38), M.Ground)
	Build.Ball(parent, 5, pos + V(0, 2.2, 0), rgb(76, 88, 54), M.LeafyGrass, { CanCollide = false })
	for i = 1, 11 do
		local a = i * 0.57 + rand(0, 0.3)
		local r = rand(3, 4.7)
		local p = pos + V(math.sin(a) * r, 1.4, math.cos(a) * r)
		local h = rand(1, 2)
		Build.Decor(parent, V(0.18, h, 0.18), CFrame.new(p + V(0, h / 2, 0)), rgb(80, 88, 52), M.Grass)
		Build.Ball(parent, rand(0.7, 1), p + V(0, h + 0.2, 0), FLOWERS[(i % #FLOWERS) + 1], M.SmoothPlastic, { CanCollide = false, CanQuery = false, CastShadow = false })
	end
end

local function bench(parent: Instance, cf: CFrame)
	Build.Box(parent, V(9, 0.5, 2.4), cf * CFrame.new(0, 1.7, 0), rgb(136, 98, 66), M.WoodPlanks)
	Build.Box(parent, V(9, 2, 0.4), cf * CFrame.new(0, 3.1, 1.1) * CFrame.Angles(rad(12), 0, 0), rgb(136, 98, 66), M.WoodPlanks)
	for _, x in { -3.6, 3.6 } do
		Build.Box(parent, V(0.6, 1.6, 2), cf * CFrame.new(x, 0.8, 0), FRAME, M.Metal)
	end
end

local function holoPylon(parent: Instance, pos: Vector3)
	Build.Pillar(parent, 1.4, 5, pos, rgb(70, 74, 86), M.Metal)
	Build.Pillar(parent, 14, 2.2, pos + V(0, 1.4, 0), FRAME, M.Metal)
	Build.Decor(parent, V(0.35, 12, 2.4), CFrame.new(pos + V(0, 8, 0)), CYAN, M.Neon)
	local ring = Build.Cyl(parent, 0.4, 7, CFrame.new(pos + V(0, 17.2, 0)) * VERTICAL, CYAN, M.Neon, { Transparency = 0.45, CanCollide = false, CanQuery = false })
	ring:AddTag("Bob")
	local orb = Build.Ball(parent, 2.2, pos + V(0, 17.2, 0), CYAN, M.Neon, { CanCollide = false })
	Build.Light(orb, CYAN, 26, 1.4)
	orb:AddTag("Blink")
end

local function buildPlaza(parent: Instance, rand)
	local folder = Instance.new("Folder")
	folder.Name = "Plaza"
	local R = L.PlazaRadius
	Build.Cyl(folder, 0.5, (R + 6) * 2, CFrame.new(0, -0.1, 0) * VERTICAL, rgb(104, 101, 98), M.Pavement)
	Build.Cyl(folder, 0.5, 124, CFrame.new(0, -0.05, 0) * VERTICAL, rgb(124, 121, 116), M.Cobblestone)
	-- broken light ring and seams
	for i = 1, 42 do
		if rand() < 0.75 then
			local a = i / 42 * math.pi * 2
			local seg = Build.Decor(folder, V(8.6, 0.08, 0.7), CFrame.new(math.sin(a) * 63, 0.22, math.cos(a) * 63) * CFrame.Angles(0, a, 0), CYAN, M.Neon)
			if rand() < 0.4 then
				seg:AddTag("Flicker")
			end
		end
	end
	for i = 1, 12 do
		local a = i / 12 * math.pi * 2
		Build.Decor(folder, V(0.4, 0.05, 40), CFrame.new(math.sin(a) * 84, 0.17, math.cos(a) * 84) * CFrame.Angles(0, a, 0), rgb(72, 70, 70), M.Slate)
	end

	local function clearOf(a: number, half: number): boolean
		-- keep the street entrance and the sword lift (angle ~23 degrees) free
		local deg = math.deg((a + math.pi) % (2 * math.pi) - math.pi)
		return deg < -half or deg > half + 24
	end
	for _ = 1, 46 do
		local a, r = rand(0, 6.28), rand(34, R)
		Ruins.Grass(folder, rand, V(math.sin(a) * r, 0.2, math.cos(a) * r))
	end
	for i = 0, 7 do
		local a = i / 8 * math.pi * 2 + math.pi / 8
		if clearOf(a, 18) then
			flowerBed(folder, rand, V(math.sin(a) * 86, 0.15, math.cos(a) * 86))
		end
	end
	for i = 1, 7 do
		local a = i / 8 * math.pi * 2
		local pos = V(math.sin(a) * 74, 0.2, math.cos(a) * 74)
		bench(folder, CFrame.lookAt(pos, V(0, 0.2, 0)))
	end
	for _, deg in { 45, 135, 225, 315 } do
		local a = rad(deg)
		holoPylon(folder, V(math.sin(a) * 96, 0.15, math.cos(a) * 96))
	end
	for i = 0, 10 do
		local a = i / 11 * math.pi * 2 + 0.2
		if clearOf(a, 20) then
			local pos = V(math.sin(a) * 101, 0.15, math.cos(a) * 101)
			Ruins.Lamp(folder, rand, CFrame.lookAt(pos, V(0, 0.15, 0)))
		end
	end
	for _ = 1, 9 do
		local a = rand(0, 6.28)
		if clearOf(a, 24) then
			local r = rand(68, 80)
			Ruins.Rubble(folder, rand, V(math.sin(a) * r, 0.1, math.cos(a) * r), 4)
		end
	end
	-- status board next to the spawn: which zones are clean (the server updates the text)
	local boardCF = CFrame.lookAt(V(-24, 9, 82), V(-8, 9, 66))
	for _, s in { -1, 1 } do
		Build.Box(folder, V(0.8, 9, 0.8), boardCF * CFrame.new(s * 8, -4.6, 0.6), FRAME, M.Metal)
	end
	local board = Build.Box(folder, V(19, 9, 0.8), boardCF, rgb(16, 20, 28), M.SmoothPlastic)
	Build.Box(folder, V(19.6, 0.4, 1), boardCF * CFrame.new(0, 4.6, 0), CYAN, M.Neon, { CanCollide = false })
	Build.Box(folder, V(19.6, 0.4, 1), boardCF * CFrame.new(0, -4.6, 0), CYAN, M.Neon, { CanCollide = false })
	local label = Build.Sign(board, Enum.NormalId.Front, "TITAN-01\nSTATUS: OFFLINE", CYAN, nil, Enum.Font.Code)

	-- invisible fence around the plaza (the street side is closed by the gate)
	for i = 0, 27 do
		local a = i / 28 * math.pi * 2
		local pos = V(math.sin(a) * (R + 3), 35, math.cos(a) * (R + 3))
		if pos.Z < 0 or math.abs(pos.X) > 38 then
			invisibleWall(folder, V(33, 70, 1), CFrame.new(pos) * CFrame.Angles(0, a, 0))
		end
	end
	folder.Parent = parent
	return label
end

------------------------------------------------------------------------
-- The giant and its dirt
------------------------------------------------------------------------
local function tuft(parent: Instance, rand, pos: Vector3, size: number)
	local list = {}
	local green = rgb(math.floor(rand(72, 100)), math.floor(rand(84, 100)), math.floor(rand(46, 60)))
	table.insert(list, Build.Decor(parent, V(size, 0.7, size * rand(0.7, 1.1)), CFrame.new(pos + V(0, 0.2, 0)) * CFrame.Angles(0, rand(0, 3), 0), green, M.Grass))
	for k = 1, 3 do
		local a = rand(0, 6.28)
		local h = rand(2, 5)
		local p = pos + V(math.sin(a) * size * 0.52, -h / 2 + 0.3, math.cos(a) * size * 0.52)
		table.insert(list, Build.Decor(parent, V(0.35, h, 0.35), CFrame.new(p), if k == 1 then rgb(150, 110, 60) else green, M.LeafyGrass))
	end
	return list
end

local function buildGiant(parent: Instance, teamSize: number, rand)
	local model = Instance.new("Model")
	model.Name = "Giant"
	local zoneCount = #GiantDef.Zones
	local giant = { model = model, zones = {}, eyes = {}, patches = {}, deco = {}, partsByIndex = {} }
	for i = 1, zoneCount do
		giant.zones[i] = { parts = {}, sockets = {}, fixed = {}, accents = {} }
		giant.patches[i] = {}
		giant.deco[i] = {}
	end

	local pose = GiantDef.Poses.Kneel
	giant.partsByIndex = Rig.Build(GiantDef, pose, model, function(p, spec)
		local tone = GiantDef.Tones[spec.tone]
		p.Color = tone.dusty
		p.Material = tone.material
		local zone = GiantDef.PartZone(spec)
		p:SetAttribute("Zone", zone)
		p:SetAttribute("Tone", spec.tone)
		local z = giant.zones[zone]
		if spec.kind == "fixed" then
			p.Transparency = 1
			p.CanCollide = false
			p.CanQuery = false
			table.insert(z.fixed, p)
		elseif spec.kind == "socket" then
			p.CanCollide = false
			p.CanQuery = false
			table.insert(z.sockets, p)
			table.insert(z.parts, p)
		elseif spec.kind == "accent" then
			p.CanCollide = false
			p.CanQuery = false
			table.insert(z.accents, p)
		elseif spec.kind == "eye" then
			p.CanCollide = false
			table.insert(giant.eyes, p)
		else
			table.insert(z.parts, p)
		end
	end)
	for k, prop in GiantDef.Props do
		Build.Box(model, prop.size, prop.cf, prop.color, prop.material, { Name = prop.name or ("Prop" .. k) })
	end

	-- moss on the tops of armor plates (falls off when the zone is clean)
	local tuftParent = Instance.new("Folder")
	tuftParent.Name = "Moss"
	tuftParent.Parent = model
	local perZone = {}
	for i, part in giant.partsByIndex do
		local spec = GiantDef.parts[i]
		if spec.kind == "armor" and part.Position.Y > 6 then
			local zone = GiantDef.PartZone(spec)
			perZone[zone] = (perZone[zone] or 0) + 1
			if perZone[zone] % 4 == 2 then
				local cf, half = part.CFrame, part.Size / 2
				local top = math.abs(cf.RightVector.Y) * half.X + math.abs(cf.UpVector.Y) * half.Y + math.abs(cf.LookVector.Y) * half.Z
				for _, d in tuft(tuftParent, rand, part.Position + V(0, top, 0), math.clamp(math.min(part.Size.X, part.Size.Z), 2.5, 6)) do
					table.insert(giant.deco[zone], d)
				end
			elseif perZone[zone] % 4 == 0 then
				-- a vine that hangs down over the edge of the plate
				local x, len = rand(-0.35, 0.35) * part.Size.X, part.Size.Y * rand(0.8, 1.25)
				local from = part.CFrame * CFrame.new(x, part.Size.Y / 2, part.Size.Z / 2 + 0.9)
				local green = rgb(74, 88, 46)
				local stem = Build.Decor(tuftParent, V(0.4, len, 0.4), CFrame.new(from.Position - V(0, len / 2, 0)), green, M.Grass)
				table.insert(giant.deco[zone], stem)
				for k = 1, math.floor(len / 2.4) do
					local at = from.Position - V((k % 2 - 0.5) * 1.3, k * 2.3, -0.2)
					table.insert(giant.deco[zone], Build.Decor(tuftParent, V(1.5, 1.1, 0.25), CFrame.new(at) * CFrame.Angles(0.5, k, k % 2 - 0.5), green:Lerp(rgb(112, 116, 62), rand()), M.Grass))
				end
			end
		end
	end

	-- dirt patches: the same layout for every player, HP and coins split evenly inside a zone
	local dirt = Instance.new("Folder")
	dirt.Name = "Dirt"
	local list = {}
	for i, d in DirtData do
		list[i] = {
			zone = d[1],
			partIndex = d[2],
			cf = CFrame.new(table.unpack(d, 3, 14)),
			size = V(d[15], d[16], d[17]),
		}
	end
	local counts = {}
	for _, p in list do
		counts[p.zone] = (counts[p.zone] or 0) + 1
	end
	local mult = Config.TeamMult(teamSize)
	-- a square slab of dirt; the X axis points along the face normal of the plate
	local function slab(parentTo: Instance, look, cf: CFrame, x: number, y: number, w: number, h: number, low: number, thick: number)
		local b = Instance.new("Part")
		b.Anchored = true
		b.CanCollide = false
		b.CanTouch = false
		b.CanQuery = false
		b.CastShadow = false
		b.TopSurface = Enum.SurfaceType.Smooth
		b.BottomSurface = Enum.SurfaceType.Smooth
		b.Material = look.material
		b.Color = look.colors[math.clamp(math.floor(rand() * #look.colors) + 1, 1, #look.colors)]
		b.Size = V(thick, h, w)
		b.CFrame = cf * CFrame.new(x, y, low + thick / 2) * CFrame.Angles(0, -math.pi / 2, 0)
		b.Parent = parentTo
		return b
	end
	for _, p in list do
		local look = GiantDef.DirtLooks[GiantDef.Zones[p.zone].dirt]
		local w, h = p.size.X / 0.94, p.size.Y / 0.94
		-- a layer over the whole plate with a slab on every quarter; the slabs break off one by one
		-- while the plate is scrubbed ("At" = the share of HP)
		local base = rand(0.3, 0.42)
		local part = slab(dirt, look, p.cf, 0, 0, w * 0.97, h * 0.97, -0.1, base)
		part.Name = "Dirt"
		part.CanQuery = true
		local hp = Config.ZoneTotalHP(p.zone) * mult / counts[p.zone]
		part:SetAttribute("Zone", p.zone)
		part:SetAttribute("MaxHP", hp)
		part:SetAttribute("HP", hp)
		part:SetAttribute("Value", Config.ZoneTotalValue(p.zone) * mult / counts[p.zone])
		part:SetAttribute("PartIndex", p.partIndex)
		local first = math.floor(rand(0, 3.99))
		for i = 0, 3 do
			local q = (first + i * (if i % 2 == 0 then 1 else 3)) % 4
			local sx, sy = if q % 2 == 0 then -1 else 1, if q < 2 then -1 else 1
			local piece = slab(part, look, p.cf, sx * w * 0.242, sy * h * 0.242, w * rand(0.45, 0.5), h * rand(0.45, 0.5), base - 0.14, rand(0.3, 0.75))
			piece:SetAttribute("At", 0.82 - i * 0.21)
		end
		table.insert(giant.patches[p.zone], part)
	end
	local tiles = Instance.new("Folder") -- the clean plates, see giant.reveal
	tiles.Name = "Tiles"
	tiles.Parent = parent
	giant.tiles = tiles
	-- the shiny plate under a patch that has just been cleaned
	function giant.reveal(patch: BasePart)
		local spec = GiantDef.parts[patch:GetAttribute("PartIndex")]
		local tone = spec and GiantDef.Tones[spec.tone]
		if not tone then
			return
		end
		local t = Instance.new("Part")
		t.Name = "Tile"
		t.Anchored = true
		t.CanCollide = false
		t.CanTouch = false
		t.CanQuery = false
		t.CastShadow = false
		t.TopSurface = Enum.SurfaceType.Smooth
		t.BottomSurface = Enum.SurfaceType.Smooth
		t.Material = tone.cleanMaterial or M.Metal
		t.Color = tone.clean:Lerp(rgb(255, 255, 255), 0.14)
		t.Reflectance = 0.12
		t.Size = V(0.14, patch.Size.Y * 0.965, patch.Size.Z * 0.965)
		t.CFrame = patch.CFrame * CFrame.new(-patch.Size.X / 2 + 0.05, 0, 0)
		t:SetAttribute("Zone", patch:GetAttribute("Zone"))
		t.Parent = tiles
	end
	model.Parent = parent
	dirt.Parent = parent
	giant.dirtFolder = dirt
	return giant
end

-- The monster of this difficulty. Built when the difficulty is known; clients animate it.
function WorldBuilder.Monster(parent: Instance, kind: number)
	local def = Monsters.Get(kind)
	local model = Instance.new("Model")
	model.Name = "Hunter"
	local root = CFrame.new(L.HunterHidden) * CFrame.Angles(0, math.pi, 0)
	local parts = Rig.Build(def, def.Pose("Stand", root), model, function(p)
		p.CanCollide = false
		p.CanTouch = false
		p.CanQuery = false
	end)
	local count = 0
	for _ in parts do
		count += 1
	end
	model:SetAttribute("Parts", count) -- the client waits until all of them have come
	model:SetAttribute("Kind", kind)
	model:SetAttribute("HScale", Config.Chase.monsterScale)
	model:SetAttribute("HX", L.HunterHidden.X)
	model:SetAttribute("HZ", L.HunterHidden.Z)
	model:SetAttribute("HYaw", math.pi)
	model:SetAttribute("HAnim", "Hidden")
	model:SetAttribute("HAnimStart", 0)
	model.Parent = parent
	return model
end

-- The way into the giant: stand in the light at its feet.
function WorldBuilder.Entry(parent: Instance)
	local folder = Instance.new("Folder")
	folder.Name = "Entry"
	local at = L.EntryPad
	Build.Cyl(folder, 0.4, 17, CFrame.new(at + V(0, 0.3, 0)) * VERTICAL, rgb(58, 60, 62), M.DiamondPlate, { CanCollide = false })
	for i = 0, 7 do
		local a = i * math.pi / 4
		Build.Decor(folder, V(3.6, 0.12, 0.6), CFrame.new(at + V(0, 0.55, 0)) * CFrame.Angles(0, a, 0) * CFrame.new(0, 0, 7.4), AMBER, M.Neon)
	end
	local beam = Build.Cyl(folder, 92, 9, CFrame.new(at + V(0, 46, 0)) * VERTICAL, AMBER, M.Neon, { Transparency = 0.86, CanCollide = false, CanQuery = false, CastShadow = false })
	Build.Light(beam, AMBER, 40, 1.6)
	local board = Build.Billboard(Build.Decor(folder, V(1, 1, 1), CFrame.new(at + V(0, 9, 0)), AMBER, M.Neon, { Transparency = 1 }), 16, 4, 0, 300)
	Build.Text(board, "CLIMB IN", AMBER, { Font = Enum.Font.GothamBlack })
	folder.Parent = parent
	return folder
end

------------------------------------------------------------------------
-- Everything together
------------------------------------------------------------------------
function WorldBuilder.Build(teamSize: number)
	local rand = Build.Random(20262)
	local folder = Instance.new("Folder")
	folder.Name = "World"
	Mood.Apply("World")
	local ground = Workspace:FindFirstChild("Ground")
	if ground then
		ground.Size = V(2000, 4, 2000)
		ground.CFrame = CFrame.new(0, -2, 200)
		ground.Color = rgb(104, 96, 86)
		ground.Material = M.Ground
	end

	local world = { folder = folder }
	Build.Safe("street", function()
		world.startWall = buildStreet(folder, rand)
	end)
	world.gate = buildGate(folder)
	Build.Safe("plaza", function()
		world.statusLabel = buildPlaza(folder, rand)
	end)
	Build.Safe("ruins", function()
		-- the street starts at angle 0 (+Z): keep it open
		Ruins.Ring(folder, { center = V(0, 0, 0), inner = 128, outer = 210, count = 26, seed = 11, gap = { 0, 0.5 } })
		Ruins.Skyline(folder, rand, V(0, 0, 0), 290, 430, 30, { 0, 0.42 })
		Ruins.Skyline(folder, rand, V(0, 0, 640), 150, 260, 14, { math.pi, 1.3 })
	end)

	world.giant = buildGiant(folder, teamSize, rand)

	-- spawns: the street at first, the plaza from the cleaning phase on
	local street = Workspace:FindFirstChild("SpawnLocation")
	if not street then
		street = Instance.new("SpawnLocation")
		street.Name = "SpawnLocation"
	end
	street.Anchored = true
	street.Neutral = true
	street.Duration = 0
	street.Size = V(20, 1, 12)
	street.CFrame = CFrame.new(L.StreetSpawn)
	street.Transparency = 1
	street.CanCollide = false
	street.CanQuery = false
	street.Parent = Workspace
	local plaza = Instance.new("SpawnLocation")
	plaza.Name = "PlazaSpawn"
	plaza.Anchored = true
	plaza.Neutral = true
	plaza.Duration = 0
	plaza.Size = V(14, 1, 10)
	plaza.CFrame = CFrame.new(L.PlazaSpawn)
	plaza.Transparency = 1
	plaza.CanCollide = false
	plaza.CanQuery = false
	plaza.Enabled = false
	plaza.Parent = folder
	Build.Cyl(folder, 0.3, 16, CFrame.new(L.PlazaSpawn.X, 0.2, L.PlazaSpawn.Z) * VERTICAL, rgb(70, 76, 90), M.Metal, { CanCollide = false })
	Build.Cyl(folder, 0.34, 13, CFrame.new(L.PlazaSpawn.X, 0.2, L.PlazaSpawn.Z) * VERTICAL, CYAN, M.Neon, { CanCollide = false, Transparency = 0.5 })
	world.streetSpawn = street
	world.plazaSpawn = plaza

	folder.Parent = Workspace
	return world
end

return WorldBuilder
