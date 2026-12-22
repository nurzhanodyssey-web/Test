--!nonstrict
-- Abandoned future city kit: broken towers with neon signs, wrecked hover-cars, lamps, barriers,
-- containers, trees, rubble and puddles. Used by the lobby and the worlds.
-- Parts tagged "Flicker" / "Blink" / "Spin" are animated by the client (Ambient).

local Build = require(script.Parent.Build)

local Ruins = {}

local V = Vector3.new
local CONCRETE = {
	Color3.fromRGB(118, 113, 106),
	Color3.fromRGB(96, 93, 92),
	Color3.fromRGB(136, 128, 114),
	Color3.fromRGB(82, 86, 96),
	Color3.fromRGB(104, 98, 112),
}
local NEON = {
	Color3.fromRGB(255, 60, 170),
	Color3.fromRGB(60, 220, 255),
	Color3.fromRGB(255, 200, 60),
	Color3.fromRGB(140, 255, 110),
	Color3.fromRGB(170, 110, 255),
	Color3.fromRGB(255, 110, 60),
}
local SIGNS = {
	"ROBO-WASH",
	"NEO CITY",
	"SKYLINE HOTEL",
	"CYBER NOODLES",
	"MEGA MART",
	"VOLT CAFE",
	"GEARWORKS",
	"ARCADE 3000",
	"HOLO GYM",
	"CHROME DINER",
	"STAR TAXI",
	"BOT REPAIR",
	"PIXEL BANK",
	"OPEN 24/7",
}
local GLASS = Color3.fromRGB(28, 34, 44)
local RUST = Color3.fromRGB(116, 62, 40)
local VINE = Color3.fromRGB(62, 112, 48)

local function pick(rand, list)
	return list[math.clamp(math.floor(rand() * #list) + 1, 1, #list)]
end

function Ruins.Tag(inst: Instance, tag: string)
	inst:AddTag(tag)
end

function Ruins.HoloSign(parent: Instance, cf: CFrame, width: number, text: string, color: Color3)
	local h = width * 0.28
	local back = Build.Box(parent, V(width, h, 0.6), cf, Color3.fromRGB(18, 18, 24), Enum.Material.Metal)
	-- neon frame
	Build.Box(parent, V(width + 0.6, 0.35, 0.4), cf * CFrame.new(0, h / 2, -0.3), color, Enum.Material.Neon, { CanCollide = false })
	Build.Box(parent, V(width + 0.6, 0.35, 0.4), cf * CFrame.new(0, -h / 2, -0.3), color, Enum.Material.Neon, { CanCollide = false })
	local face = Build.Box(parent, V(width - 0.6, h - 0.6, 0.1), cf * CFrame.new(0, 0, -0.36), color, Enum.Material.Neon, { CanCollide = false, Transparency = 0.85 })
	Build.Sign(face, Enum.NormalId.Front, text, color, nil, Enum.Font.Arcade)
	Ruins.Tag(face, "Flicker")
	return back
end

function Ruins.Tower(parent: Instance, rand, base: CFrame, w: number, d: number, h: number)
	local m = Instance.new("Model")
	m.Name = "Tower"
	local color = pick(rand, CONCRETE)
	local shade = color:Lerp(Color3.new(0, 0, 0), 0.22)
	-- a dark glass block wrapped in concrete: floors, tall fins or a grid of both
	Build.Box(m, V(w, h, d), base * CFrame.new(0, h / 2, 0), GLASS, Enum.Material.Glass, { Reflectance = 0.12 })
	Build.Box(m, V(w + 1.4, 6.5, d + 1.4), base * CFrame.new(0, 3.25, 0), shade, Enum.Material.Concrete)
	local facade = rand()
	if facade < 0.62 then
		for y = 12.5, h - 2, 9 do
			Build.Box(m, V(w + 0.8, 5.2, d + 0.8), base * CFrame.new(0, y, 0), color, Enum.Material.Concrete)
		end
	else
		local n = math.max(3, math.floor(w / 6))
		for i = 0, n do
			Build.Box(m, V(1.7, h, d + 0.9), base * CFrame.new(-w / 2 + w * i / n, h / 2, 0), color, Enum.Material.Concrete)
		end
		for _, k in { -0.36, 0, 0.36 } do
			Build.Box(m, V(w + 0.9, h, 1.7), base * CFrame.new(0, h / 2, d * k), color, Enum.Material.Concrete)
		end
		for y = 24, h - 6, 24 do
			Build.Box(m, V(w + 1.2, 1.8, d + 1.2), base * CFrame.new(0, y, 0), shade, Enum.Material.Concrete)
		end
	end
	for _ = 1, math.floor(rand(1, 5)) do
		local floor = math.floor(rand(0, math.max(1, (h - 14) / 9)))
		local lit = Build.Decor(m, V(rand(2, 4), 2.6, 0.2), base * CFrame.new(rand(-w / 3, w / 3), 17 + floor * 9, -(d / 2 + 0.12)), Color3.fromRGB(255, 214, 140), Enum.Material.Neon)
		if rand() < 0.3 then
			Ruins.Tag(lit, "Flicker")
		end
	end
	-- broken top: tilted slab, rebar, maybe an antenna or a water tank
	Build.Box(m, V(w * rand(0.5, 0.9), rand(4, 9), d * rand(0.5, 0.9)), base * CFrame.new(rand(-3, 3), h + 2, rand(-3, 3)) * CFrame.Angles(math.rad(rand(-22, 22)), 0, math.rad(rand(-22, 22))), color, Enum.Material.Concrete)
	for _ = 1, 3 do
		Build.Box(m, V(0.6, rand(5, 11), 0.6), base * CFrame.new(rand(-w / 2.4, w / 2.4), h + 3, rand(-d / 2.4, d / 2.4)) * CFrame.Angles(math.rad(rand(-30, 30)), 0, math.rad(rand(-30, 30))), RUST, Enum.Material.CorrodedMetal)
	end
	local roll = rand()
	if roll < 0.35 then
		local top = base * CFrame.new(rand(-w / 4, w / 4), h, rand(-d / 4, d / 4))
		Build.Box(m, V(0.8, 18, 0.8), top * CFrame.new(0, 9, 0), Color3.fromRGB(60, 62, 68), Enum.Material.Metal)
		local bulb = Build.Ball(m, 1.4, (top * CFrame.new(0, 18.5, 0)).Position, Color3.fromRGB(255, 50, 50), Enum.Material.Neon)
		Ruins.Tag(bulb, "Blink")
	elseif roll < 0.6 then
		local top = base * CFrame.new(rand(-w / 4, w / 4), h, rand(-d / 4, d / 4))
		Build.Pillar(m, 7, 7, top.Position, Color3.fromRGB(110, 84, 64), Enum.Material.CorrodedMetal)
	end
	-- vines and moss
	for _ = 1, math.floor(rand(1, 4)) do
		local vh = rand(10, h * 0.7)
		Build.Decor(m, V(rand(2, 5), vh, 0.5), base * CFrame.new(rand(-w / 3, w / 3), h - vh / 2 - rand(0, 6), -(d / 2 + 0.55)), VINE:Lerp(Color3.fromRGB(96, 128, 60), rand()), Enum.Material.Grass)
	end
	Build.Box(m, V(w * 0.8, 0.6, d * 0.8), base * CFrame.new(0, h + 0.3, 0), Color3.fromRGB(80, 118, 56), Enum.Material.Grass)
	-- neon sign on the front
	if rand() < 0.55 and h > 30 then
		local sw = math.min(w - 2, rand(12, 20))
		Ruins.HoloSign(m, base * CFrame.new(0, rand(14, math.min(h - 8, 40)), -(d / 2 + 0.9)), sw, pick(rand, SIGNS), pick(rand, NEON))
	end
	m.Parent = parent
	return m
end

function Ruins.Car(parent: Instance, rand, cf: CFrame)
	local m = Instance.new("Model")
	m.Name = "WreckedCar"
	local color = Color3.fromHSV(rand(), rand(0.3, 0.6), rand(0.45, 0.7))
	local flipped = rand() < 0.25
	if flipped then
		cf = cf * CFrame.new(0, 3.4, 0) * CFrame.Angles(0, 0, math.pi)
	end
	Build.Box(m, V(6.4, 2, 12), cf * CFrame.new(0, 2, 0), color, Enum.Material.Metal)
	Build.Box(m, V(5.6, 1.8, 6.4), cf * CFrame.new(0, 3.8, -0.6), color:Lerp(Color3.new(0, 0, 0), 0.15), Enum.Material.Metal)
	Build.Box(m, V(5.4, 1.4, 0.3), cf * CFrame.new(0, 3.8, 2.65) * CFrame.Angles(math.rad(-25), 0, 0), GLASS, Enum.Material.Glass, { Transparency = 0.3 })
	Build.Box(m, V(6.6, 0.6, 2.4), cf * CFrame.new(0, 2.2, 6), Color3.fromRGB(40, 40, 46), Enum.Material.Metal)
	-- hover pads instead of wheels, one still glowing
	for _, x in { -2.6, 2.6 } do
		for _, z in { -4, 4 } do
			Build.Cyl(m, 0.6, 2.6, cf * CFrame.new(x, 0.9, z) * CFrame.Angles(0, 0, math.rad(90)), Color3.fromRGB(34, 34, 38), Enum.Material.Metal)
		end
	end
	if rand() < 0.5 then
		local glow = Build.Box(m, V(5.8, 0.2, 10.5), cf * CFrame.new(0, 0.95, 0), pick(rand, NEON), Enum.Material.Neon, { CanCollide = false })
		Ruins.Tag(glow, "Flicker")
	end
	Build.Decor(m, V(rand(2, 4), 0.3, rand(2, 5)), cf * CFrame.new(rand(-2, 2), 3.05, rand(-4, 3)), RUST, Enum.Material.CorrodedMetal)
	m.Parent = parent
	return m
end

function Ruins.Lamp(parent: Instance, rand, cf: CFrame, color: Color3?)
	local tilt = CFrame.Angles(math.rad(rand(-6, 6)), 0, math.rad(rand(-6, 6)))
	local base = cf * tilt
	Build.Box(parent, V(1.6, 0.8, 1.6), base * CFrame.new(0, 0.4, 0), Color3.fromRGB(44, 46, 52), Enum.Material.Metal)
	Build.Box(parent, V(0.7, 15, 0.7), base * CFrame.new(0, 7.5, 0), Color3.fromRGB(52, 54, 62), Enum.Material.Metal)
	Build.Box(parent, V(0.6, 0.6, 5), base * CFrame.new(0, 15, -2.2), Color3.fromRGB(52, 54, 62), Enum.Material.Metal)
	local tube = Build.Box(parent, V(0.5, 0.4, 3.6), base * CFrame.new(0, 14.6, -3), color or Color3.fromRGB(255, 214, 150), Enum.Material.Neon, { CanCollide = false })
	if rand() < 0.75 then
		Build.Light(tube, color or Color3.fromRGB(255, 200, 140), 22, 1.6)
	else
		tube.Color = Color3.fromRGB(70, 70, 70)
		tube.Material = Enum.Material.Glass
	end
	return tube
end

function Ruins.Barrier(parent: Instance, cf: CFrame)
	Build.Box(parent, V(8, 1.6, 2.4), cf * CFrame.new(0, 0.8, 0), Color3.fromRGB(170, 166, 156), Enum.Material.Concrete)
	Build.Box(parent, V(8, 1.6, 1.2), cf * CFrame.new(0, 2.4, 0), Color3.fromRGB(170, 166, 156), Enum.Material.Concrete)
	for i = 0, 3 do
		Build.Box(
			parent,
			V(1, 0.9, 1.25),
			cf * CFrame.new(-3 + i * 2, 2.6, 0) * CFrame.Angles(0, 0, math.rad(30)),
			if i % 2 == 0 then Color3.fromRGB(240, 190, 30) else Color3.fromRGB(30, 30, 30),
			Enum.Material.SmoothPlastic,
			{ CanCollide = false }
		)
	end
end

function Ruins.Container(parent: Instance, rand, cf: CFrame)
	local color = pick(rand, { Color3.fromRGB(170, 70, 50), Color3.fromRGB(50, 110, 150), Color3.fromRGB(200, 150, 50), Color3.fromRGB(70, 120, 80) })
	Build.Box(parent, V(8, 8.5, 20), cf * CFrame.new(0, 4.25, 0), color, Enum.Material.CorrodedMetal)
	for i = -4, 4 do
		Build.Box(parent, V(8.3, 7.8, 0.3), cf * CFrame.new(0, 4.25, i * 2.2), color:Lerp(Color3.new(0, 0, 0), 0.2), Enum.Material.Metal, { CanCollide = false })
	end
end

function Ruins.Tree(parent: Instance, rand, pos: Vector3)
	local h = rand(10, 18)
	Build.Pillar(parent, h, rand(1.4, 2.2), pos, Color3.fromRGB(92, 66, 46), Enum.Material.Wood)
	for _ = 1, 4 do
		Build.Ball(
			parent,
			rand(5, 8),
			pos + V(rand(-3, 3), h + rand(-1, 2), rand(-3, 3)),
			Color3.fromRGB(math.floor(rand(60, 100)), math.floor(rand(110, 150)), math.floor(rand(50, 70))),
			Enum.Material.LeafyGrass,
			{ CanCollide = false, CastShadow = true }
		)
	end
end

-- Sagging cable across a street with small lanterns.
function Ruins.Cable(parent: Instance, rand, a: Vector3, b: Vector3, color: Color3)
	local mid = (a + b) / 2 - V(0, (a - b).Magnitude * 0.09, 0)
	local dark = Color3.fromRGB(34, 34, 40)
	Build.Beam(parent, a, mid, 0.18, dark, Enum.Material.Rubber, { CanCollide = false, CanQuery = false, CastShadow = false })
	Build.Beam(parent, mid, b, 0.18, dark, Enum.Material.Rubber, { CanCollide = false, CanQuery = false, CastShadow = false })
	for i = 1, 5 do
		local k = i / 6
		local p = if k < 0.5 then a:Lerp(mid, k * 2) else mid:Lerp(b, k * 2 - 1)
		local lamp = Build.Ball(parent, 1.1, p - V(0, 0.7, 0), color, Enum.Material.Neon, { CanCollide = false, CanQuery = false, CastShadow = false })
		if rand() < 0.35 then
			Ruins.Tag(lamp, "Flicker")
		end
	end
end

function Ruins.Rubble(parent: Instance, rand, pos: Vector3, n: number?)
	for _ = 1, n or 5 do
		local s = rand(1.5, 5)
		Build.Box(parent, V(s, s * rand(0.4, 0.9), s * rand(0.6, 1.2)), CFrame.new(pos + V(rand(-5, 5), s / 4, rand(-5, 5))) * CFrame.Angles(rand(0, 0.8), rand(0, 3), rand(0, 0.8)), pick(rand, CONCRETE), Enum.Material.Concrete)
	end
end

function Ruins.Puddle(parent: Instance, rand, pos: Vector3)
	Build.Decor(parent, V(rand(5, 12), 0.1, rand(4, 9)), CFrame.new(pos + V(0, 0.06, 0)) * CFrame.Angles(0, rand(0, 3), 0), Color3.fromRGB(40, 50, 62), Enum.Material.Glass, { Reflectance = 0.35, Transparency = 0.15 })
end

function Ruins.Grass(parent: Instance, rand, pos: Vector3)
	Build.Decor(parent, V(rand(2, 5), 0.3, rand(1, 3)), CFrame.new(pos + V(0, 0.15, 0)) * CFrame.Angles(0, rand(0, 3), 0), Color3.fromRGB(86, 128, 58), Enum.Material.Grass)
end

-- Far silhouettes of dead skyscrapers: 2-4 big parts each, only for the horizon.
-- gap = {angle, width}: leave a hole in the ring (e.g. where a street runs).
function Ruins.Skyline(parent: Instance, rand, center: Vector3, inner: number, outer: number, count: number, gap)
	local folder = Instance.new("Folder")
	folder.Name = "Skyline"
	for i = 1, count do
		local a = (i / count) * math.pi * 2 + rand(-0.08, 0.08)
		if gap then
			local diff = math.abs((a - gap[1] + math.pi) % (2 * math.pi) - math.pi)
			if diff < gap[2] then
				continue
			end
		end
		local r = rand(inner, outer)
		local pos = center + V(math.sin(a) * r, 0, math.cos(a) * r)
		local base = CFrame.lookAt(pos, V(center.X, 0, center.Z))
		local w, d, h = rand(26, 46), rand(26, 46), rand(90, 230)
		local color = Color3.fromRGB(70, 66, 80):Lerp(Color3.fromRGB(44, 44, 56), rand())
		Build.Box(folder, V(w, h, d), base * CFrame.new(0, h / 2, 0), color, Enum.Material.Concrete, { CastShadow = false })
		Build.Box(folder, V(w * 0.62, rand(10, 26), d * 0.62), base * CFrame.new(rand(-5, 5), h + 4, 0) * CFrame.Angles(math.rad(rand(-24, 24)), 0, math.rad(rand(-24, 24))), color, Enum.Material.Concrete, { CastShadow = false })
		if rand() < 0.6 then
			local strip = Build.Decor(folder, V(1.2, h * rand(0.3, 0.6), 0.5), base * CFrame.new(rand(-w / 3, w / 3), h * 0.55, -(d / 2 + 0.3)), pick(rand, NEON), Enum.Material.Neon)
			if rand() < 0.5 then
				strip:AddTag("Flicker")
			end
		end
		if rand() < 0.45 then
			local bulb = Build.Ball(folder, 2.4, (base * CFrame.new(0, h + 16, 0)).Position, Color3.fromRGB(255, 50, 50), Enum.Material.Neon, { CanCollide = false, CastShadow = false })
			bulb:AddTag("Blink")
		end
	end
	folder.Parent = parent
	return folder
end

-- Ring of ruins around a centre. opts: center, inner, outer, count, seed, gap = {angle, width}, avoid = {Vector3}
function Ruins.Ring(parent: Instance, opts)
	local folder = Instance.new("Folder")
	folder.Name = "Ruins"
	local rand = Build.Random(opts.seed or 1)
	local center: Vector3 = opts.center
	local function inGap(a: number): boolean
		if not opts.gap then
			return false
		end
		local diff = math.abs((a - opts.gap[1] + math.pi) % (2 * math.pi) - math.pi)
		return diff < opts.gap[2]
	end
	for i = 1, opts.count do
		local a = (i / opts.count) * math.pi * 2 + rand(-0.06, 0.06)
		if not inGap(a) then
			local r = rand(opts.inner + 20, opts.outer)
			local pos = center + V(math.sin(a) * r, 0, math.cos(a) * r)
			local face = CFrame.lookAt(pos, Vector3.new(center.X, 0, center.Z))
			Build.Safe("tower", Ruins.Tower, folder, rand, face, rand(18, 32), rand(16, 28), rand(36, 120))
		end
	end
	for _ = 1, math.floor(opts.count * 0.9) do
		local a = rand(0, math.pi * 2)
		local r = rand(opts.inner * 0.75, opts.inner + 14)
		local pos = center + V(math.sin(a) * r, 0, math.cos(a) * r)
		local blocked = inGap(a)
		for _, p in opts.avoid or {} do
			if (V(pos.X, 0, pos.Z) - V(p.X, 0, p.Z)).Magnitude < (opts.avoidRadius or 20) then
				blocked = true
			end
		end
		if not blocked then
			local cf = CFrame.new(pos) * CFrame.Angles(0, rand(0, math.pi * 2), 0)
			local kind = rand()
			if kind < 0.25 then
				Ruins.Car(folder, rand, cf)
			elseif kind < 0.45 then
				Ruins.Rubble(folder, rand, pos)
			elseif kind < 0.6 then
				Ruins.Tree(folder, rand, pos)
			elseif kind < 0.72 then
				Ruins.Container(folder, rand, cf)
			elseif kind < 0.85 then
				Ruins.Barrier(folder, cf)
			else
				Ruins.Puddle(folder, rand, pos)
			end
		end
	end
	folder.Parent = parent
	return folder
end

return Ruins
