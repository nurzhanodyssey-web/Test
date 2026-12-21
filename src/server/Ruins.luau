-- Abandoned future city: broken towers, wrecked cars, rubble and vines. Used by the lobby and the worlds.
local Ruins = {}

local function makeRand(seed: number)
	local s = seed
	return function(a: number?, b: number?): number
		s = (s * 1103515245 + 12345) % 2147483648
		local r = s / 2147483648
		if a and b then
			return a + (b - a) * r
		end
		return r
	end
end

local CONCRETE = {
	Color3.fromRGB(120, 115, 108),
	Color3.fromRGB(95, 92, 90),
	Color3.fromRGB(140, 130, 115),
	Color3.fromRGB(80, 84, 92),
}

local function block(parent, size: Vector3, cf: CFrame, color: Color3, material)
	local p = Instance.new("Part")
	p.Anchored = true
	p.Size = size
	p.CFrame = cf
	p.Color = color
	p.Material = material or Enum.Material.Concrete
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.Parent = parent
	return p
end

local function tower(parent, rand, pos: Vector3, facing: number)
	local w, d = rand(16, 30), rand(16, 30)
	local h = rand(40, 130)
	local color = CONCRETE[math.floor(rand(1, #CONCRETE + 0.99))]
	local base = CFrame.new(pos) * CFrame.Angles(0, facing, 0)
	block(parent, Vector3.new(w, h, d), base * CFrame.new(0, h / 2, 0), color)
	-- dark window bands
	for y = 8, h - 6, 9 do
		if rand() < 0.8 then
			block(parent, Vector3.new(w + 0.4, 3, d + 0.4), base * CFrame.new(0, y, 0), Color3.fromRGB(25, 28, 35), Enum.Material.Glass)
		end
	end
	-- broken top: a tilted slab
	local slab = block(
		parent,
		Vector3.new(w * rand(0.5, 0.9), rand(6, 14), d * rand(0.5, 0.9)),
		base * CFrame.new(rand(-3, 3), h + 3, rand(-3, 3)) * CFrame.Angles(math.rad(rand(-25, 25)), 0, math.rad(rand(-25, 25))),
		color
	)
	slab.Material = Enum.Material.Concrete
	-- exposed beams
	for _ = 1, 3 do
		block(
			parent,
			Vector3.new(1, rand(6, 14), 1),
			base * CFrame.new(rand(-w / 2, w / 2), h + 4, rand(-d / 2, d / 2)) * CFrame.Angles(math.rad(rand(-30, 30)), 0, math.rad(rand(-30, 30))),
			Color3.fromRGB(110, 60, 40),
			Enum.Material.CorrodedMetal
		)
	end
	-- vines
	for _ = 1, 2 do
		local vh = rand(10, h * 0.7)
		block(
			parent,
			Vector3.new(rand(3, 6), vh, 0.5),
			base * CFrame.new(rand(-w / 3, w / 3), vh / 2, d / 2 + 0.3),
			Color3.fromRGB(60, 110, 50),
			Enum.Material.Grass
		)
	end
end

local function car(parent, rand, pos: Vector3)
	local m = Instance.new("Model")
	m.Name = "WreckedCar"
	local color = Color3.fromHSV(rand(), 0.4, 0.55)
	local flipped = rand() < 0.3
	local cf = CFrame.new(pos) * CFrame.Angles(0, rand(0, math.pi * 2), if flipped then math.pi else 0)
	local y = if flipped then 2.6 else 2
	block(m, Vector3.new(6, 2.2, 12), cf * CFrame.new(0, y - (if flipped then 0 else 0), 0), color, Enum.Material.CorrodedMetal)
	block(m, Vector3.new(5.4, 2, 6), cf * CFrame.new(0, y + (if flipped then -2 else 2), -0.5), color, Enum.Material.CorrodedMetal)
	for _, x in { -3, 3 } do
		for _, z in { -4, 4 } do
			local wheel = block(
				m,
				Vector3.new(1.2, 2.6, 2.6),
				cf * CFrame.new(x, if flipped then y + 1.6 else 1.3, z),
				Color3.fromRGB(30, 30, 30),
				Enum.Material.SmoothPlastic
			)
			wheel.Shape = Enum.PartType.Cylinder
		end
	end
	m.Parent = parent
end

local function rubble(parent, rand, pos: Vector3)
	for _ = 1, 5 do
		local s = rand(2, 6)
		block(
			parent,
			Vector3.new(s, s * rand(0.4, 1), s * rand(0.6, 1.2)),
			CFrame.new(pos + Vector3.new(rand(-6, 6), s / 3, rand(-6, 6))) * CFrame.Angles(rand(0, 1), rand(0, 3), rand(0, 1)),
			CONCRETE[math.floor(rand(1, #CONCRETE + 0.99))]
		)
	end
end

local function lamp(parent, rand, pos: Vector3)
	local tilt = math.rad(rand(-15, 15))
	local cf = CFrame.new(pos) * CFrame.Angles(tilt, rand(0, 6), 0)
	block(parent, Vector3.new(0.8, 16, 0.8), cf * CFrame.new(0, 8, 0), Color3.fromRGB(50, 52, 58), Enum.Material.Metal)
	local head = block(parent, Vector3.new(3, 0.8, 1.2), cf * CFrame.new(1.2, 16, 0), Color3.fromRGB(50, 52, 58), Enum.Material.Metal)
	if rand() < 0.5 then
		local bulb = block(parent, Vector3.new(1.6, 0.4, 0.8), cf * CFrame.new(1.8, 15.5, 0), Color3.fromRGB(255, 200, 120), Enum.Material.Neon)
		local light = Instance.new("PointLight")
		light.Color = Color3.fromRGB(255, 190, 120)
		light.Range = 18
		light.Brightness = 1.5
		light.Parent = bulb
	end
	return head
end

-- opts: center, inner, outer radius, count of towers, seed, gap = {angle, width} (radians) left free
function Ruins.Build(parent: Instance, opts)
	local folder = Instance.new("Folder")
	folder.Name = "Ruins"
	local rand = makeRand(opts.seed or 1)
	local center: Vector3 = opts.center
	local function inGap(a: number): boolean
		if not opts.gap then
			return false
		end
		local diff = math.abs((a - opts.gap[1] + math.pi) % (2 * math.pi) - math.pi)
		return diff < opts.gap[2]
	end
	for i = 1, opts.count do
		local a = (i / opts.count) * math.pi * 2 + rand(-0.08, 0.08)
		if not inGap(a) then
			local r = rand(opts.inner + 15, opts.outer)
			local pos = center + Vector3.new(math.sin(a) * r, 0, math.cos(a) * r)
			tower(folder, rand, pos, a)
		end
	end
	for _ = 1, math.floor(opts.count * 0.6) do
		local a = rand(0, math.pi * 2)
		local r = rand(opts.inner * 0.6, opts.inner + 10)
		local pos = center + Vector3.new(math.sin(a) * r, 0, math.cos(a) * r)
		local kind = rand()
		local blocked = inGap(a)
		for _, p in opts.avoid or {} do
			if (Vector3.new(pos.X, 0, pos.Z) - Vector3.new(p.X, 0, p.Z)).Magnitude < 18 then
				blocked = true
			end
		end
		if blocked then
			continue
		elseif kind < 0.35 then
			car(folder, rand, pos)
		elseif kind < 0.75 then
			rubble(folder, rand, pos)
		else
			lamp(folder, rand, pos)
		end
	end
	folder.Parent = parent
	return folder
end

return Ruins
