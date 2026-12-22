--!nonstrict
-- Shortcuts for building maps out of parts.
local Build = {}

local function smooth(p: BasePart)
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
end

-- Anchored block. extra: any property table (CanCollide, Transparency, Name, ...)
function Build.Box(parent: Instance, size: Vector3, cf: CFrame, color: Color3, material: Enum.Material?, extra)
	local p = Instance.new("Part")
	p.Anchored = true
	p.Size = size
	p.CFrame = cf
	p.Color = color
	p.Material = material or Enum.Material.SmoothPlastic
	smooth(p)
	if extra then
		for k, v in extra do
			p[k] = v
		end
	end
	p.Parent = parent
	return p
end

function Build.Ball(parent: Instance, d: number, pos: Vector3, color: Color3, material: Enum.Material?, extra)
	local p = Build.Box(parent, Vector3.new(d, d, d), CFrame.new(pos), color, material, extra)
	p.Shape = Enum.PartType.Ball
	return p
end

-- Cylinder whose axis runs along the CFrame's X axis.
function Build.Cyl(parent: Instance, length: number, d: number, cf: CFrame, color: Color3, material: Enum.Material?, extra)
	local p = Build.Box(parent, Vector3.new(length, d, d), cf, color, material, extra)
	p.Shape = Enum.PartType.Cylinder
	return p
end

-- Vertical cylinder standing on pos (bottom centre).
function Build.Pillar(parent: Instance, height: number, d: number, pos: Vector3, color: Color3, material: Enum.Material?, extra)
	return Build.Cyl(parent, height, d, CFrame.new(pos + Vector3.new(0, height / 2, 0)) * CFrame.Angles(0, 0, math.rad(90)), color, material, extra)
end

-- Block between two points (beams, cables, pipes).
function Build.Beam(parent: Instance, a: Vector3, b: Vector3, thickness: number, color: Color3, material: Enum.Material?, extra)
	local len = (b - a).Magnitude
	local cf = CFrame.lookAt((a + b) / 2, b)
	return Build.Box(parent, Vector3.new(thickness, thickness, len), cf, color, material, extra)
end

-- Non-colliding decoration that does not block aiming.
function Build.Decor(parent: Instance, size: Vector3, cf: CFrame, color: Color3, material: Enum.Material?, extra)
	local p = Build.Box(parent, size, cf, color, material, extra)
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = false
	return p
end

function Build.Light(part: BasePart, color: Color3, range: number, brightness: number?, kind: string?)
	local l = Instance.new(kind or "PointLight")
	l.Color = color
	l.Range = range
	l.Brightness = brightness or 1.5
	l.Shadows = false
	l.Parent = part
	return l
end

-- Particle emitter with the built-in textures. opts: texture ("sparkles" | "smoke" | "fire"), color,
-- size, rate, speed, lifetime, spread, transparency, lightEmission, accel
local TEXTURES = {
	sparkles = "rbxasset://textures/particles/sparkles_main.dds",
	smoke = "rbxasset://textures/particles/smoke_main.dds",
	fire = "rbxasset://textures/particles/fire_main.dds",
}
function Build.Emitter(parent: Instance, opts)
	local e = Instance.new("ParticleEmitter")
	e.Texture = TEXTURES[opts.texture or "sparkles"] or opts.texture
	e.Color = ColorSequence.new(opts.color or Color3.new(1, 1, 1))
	local size = opts.size or 1
	e.Size = if typeof(size) == "number" then NumberSequence.new(size, size * 0.2) else size
	e.Rate = opts.rate or 10
	e.Speed = NumberRange.new(opts.speed or 2, (opts.speed or 2) * 1.5)
	e.Lifetime = NumberRange.new(opts.lifetime or 1, (opts.lifetime or 1) * 1.6)
	e.SpreadAngle = Vector2.new(opts.spread or 20, opts.spread or 20)
	e.Transparency = NumberSequence.new(opts.transparency or 0.2, 1)
	e.LightEmission = opts.lightEmission or 0
	e.Acceleration = opts.accel or Vector3.zero
	e.RotSpeed = NumberRange.new(-40, 40)
	e.Rotation = NumberRange.new(0, 360)
	if opts.direction then
		e.EmissionDirection = opts.direction
	end
	e.Parent = parent
	return e
end

-- Floating text above a part.
function Build.Billboard(adornee: BasePart, width: number, height: number, offsetY: number, maxDistance: number?)
	local g = Instance.new("BillboardGui")
	g.Size = UDim2.fromScale(width, height)
	g.StudsOffset = Vector3.new(0, offsetY, 0)
	g.AlwaysOnTop = false
	g.LightInfluence = 0
	g.MaxDistance = maxDistance or 250
	g.Adornee = adornee
	g.Parent = adornee
	return g
end

function Build.Text(parent: Instance, text: string, color: Color3, props)
	local t = Instance.new("TextLabel")
	t.BackgroundTransparency = 1
	t.Size = UDim2.fromScale(1, 1)
	t.Font = Enum.Font.FredokaOne
	t.TextScaled = true
	t.TextColor3 = color
	t.Text = text
	t.TextStrokeTransparency = 0.4
	if props then
		for k, v in props do
			t[k] = v
		end
	end
	t.Parent = parent
	return t
end

-- Big sign painted on a face of a part.
function Build.Sign(part: BasePart, face: Enum.NormalId, text: string, color: Color3, bg: Color3?, font: Enum.Font?)
	local g = Instance.new("SurfaceGui")
	g.Face = face
	g.LightInfluence = 0
	g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	g.PixelsPerStud = 20
	g.Parent = part
	local t = Build.Text(g, text, color, { Font = font or Enum.Font.FredokaOne, TextStrokeTransparency = 1 })
	if bg then
		t.BackgroundTransparency = 0
		t.BackgroundColor3 = bg
	end
	return t
end

-- Seeded random numbers (same map every time).
function Build.Random(seed: number)
	local rng = Random.new(seed)
	return function(a: number?, b: number?): number
		if a and b then
			return a + (b - a) * rng:NextNumber()
		end
		return rng:NextNumber()
	end
end

-- Run a builder step; a broken decoration must never stop the game from starting.
function Build.Safe(name: string, fn, ...)
	local ok, err = pcall(fn, ...)
	if not ok then
		warn("[Build] " .. name .. " failed: " .. tostring(err))
	end
	return ok
end

return Build
