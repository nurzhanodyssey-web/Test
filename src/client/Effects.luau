--!nonstrict
-- World effects on the client: sprays of the tools, crumbs of dirt, numbers, rings, beams,
-- explosions and markers. Everything is pooled: nothing is created while you scrub.
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local Workspace = game:GetService("Workspace")

local Cam = require(script.Parent.Cam)
local Sounds = require(script.Parent.Sounds)
local UI = require(script.Parent.UIKit)

local Effects = {}

local V = Vector3.new
local rgb = Color3.fromRGB
local M = Enum.Material
local WHITE = Color3.new(1, 1, 1)
local folder: Folder

local function part(shape: Enum.PartType, color: Color3, material: Enum.Material): Part
	local p = Instance.new("Part")
	p.Shape = shape
	p.Anchored = true
	p.CanCollide = false
	p.CanTouch = false
	p.CanQuery = false
	p.CastShadow = false
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.Color = color
	p.Material = material
	return p
end

------------------------------------------------------------------------
-- Particle bursts. Every kind has a few emitters that are used in turn.
------------------------------------------------------------------------
local TEX = {
	dot = "rbxasset://textures/whiteCircle.png",
	glow = "rbxasset://textures/glow.png",
	spark = "rbxasset://textures/particles/sparkles_main.dds",
	smoke = "rbxasset://textures/particles/smoke_main.dds",
	fire = "rbxasset://textures/particles/fire_main.dds",
	wave = "rbxasset://textures/particles/explosion01_shockwave_main.dds",
	core = "rbxasset://textures/particles/explosion01_core_main.dds",
}
-- size = { start, middle, end }, alpha = starting transparency
local KINDS = {
	foam = { tex = "dot", a = rgb(255, 255, 255), b = rgb(176, 232, 255), size = { 0.4, 0.95, 0 }, speed = { 3, 9 }, life = { 0.4, 0.8 }, accel = V(0, -7, 0), spread = 75, light = 0.45, alpha = 0.12 },
	water = { tex = "dot", a = rgb(214, 242, 255), b = rgb(110, 200, 255), size = { 0.34, 0.24, 0 }, speed = { 9, 19 }, life = { 0.3, 0.55 }, accel = V(0, -44, 0), spread = 62, light = 0.35, alpha = 0.15 },
	steam = { tex = "smoke", a = rgb(255, 255, 255), b = rgb(214, 226, 240), size = { 0.9, 2.6, 4.2 }, speed = { 3, 9 }, life = { 0.4, 0.9 }, accel = V(0, 7, 0), spread = 50, light = 0.25, alpha = 0.55 },
	laser = { tex = "spark", a = rgb(255, 220, 230), b = rgb(255, 60, 120), size = { 0.75, 0.5, 0 }, speed = { 8, 20 }, life = { 0.18, 0.4 }, accel = V(0, -18, 0), spread = 70, light = 1, alpha = 0 },
	nano = { tex = "spark", a = rgb(226, 200, 255), b = rgb(150, 90, 255), size = { 0.8, 0.6, 0 }, speed = { 3, 12 }, life = { 0.3, 0.7 }, accel = V(0, 3, 0), spread = 180, light = 1, alpha = 0 },
	shine = { tex = "spark", a = rgb(255, 255, 255), b = rgb(120, 236, 255), size = { 1.7, 1.1, 0 }, speed = { 4, 11 }, life = { 0.45, 0.95 }, accel = V(0, 0, 0), spread = 80, light = 1, alpha = 0 },
	gold = { tex = "spark", a = rgb(255, 250, 210), b = rgb(255, 184, 40), size = { 1.5, 1, 0 }, speed = { 8, 24 }, life = { 0.6, 1.3 }, accel = V(0, -16, 0), spread = 180, light = 1, alpha = 0 },
	dust = { tex = "smoke", a = rgb(190, 174, 150), b = rgb(150, 136, 118), size = { 4, 9, 13 }, speed = { 7, 20 }, life = { 0.8, 1.7 }, accel = V(0, 2, 0), spread = 85, light = 0, alpha = 0.45 },
	sparks = { tex = "spark", a = rgb(255, 246, 190), b = rgb(255, 130, 40), size = { 1.3, 0.8, 0 }, speed = { 22, 58 }, life = { 0.35, 0.95 }, accel = V(0, -46, 0), spread = 180, light = 1, alpha = 0 },
	fire = { tex = "core", a = rgb(255, 236, 170), b = rgb(255, 110, 36), size = { 7, 13, 9 }, speed = { 3, 16 }, life = { 0.28, 0.6 }, accel = V(0, 4, 0), spread = 180, light = 0.9, alpha = 0 },
	smoke = { tex = "smoke", a = rgb(74, 70, 76), b = rgb(34, 32, 38), size = { 6, 13, 19 }, speed = { 6, 18 }, life = { 1, 2.3 }, accel = V(0, 9, 0), spread = 180, light = 0, alpha = 0.3 },
	wave = { tex = "wave", a = rgb(255, 246, 226), b = rgb(255, 170, 96), size = { 3, 26, 38 }, speed = { 0, 0 }, life = { 0.4, 0.5 }, accel = V(0, 0, 0), spread = 0, light = 1, alpha = 0.2 },
}
local POOL = 5
local emitters = {}

local function buildEmitter(kind: string, parent: Instance): ParticleEmitter
	local k = KINDS[kind]
	local e = Instance.new("ParticleEmitter")
	e.Name = kind
	e.Enabled = false
	e.Texture = TEX[k.tex]
	e.Color = ColorSequence.new(k.a, k.b)
	e.Size = NumberSequence.new({
		NumberSequenceKeypoint.new(0, k.size[1]),
		NumberSequenceKeypoint.new(0.4, k.size[2]),
		NumberSequenceKeypoint.new(1, k.size[3]),
	})
	e.Transparency = NumberSequence.new({
		NumberSequenceKeypoint.new(0, k.alpha),
		NumberSequenceKeypoint.new(0.55, k.alpha + (1 - k.alpha) * 0.25),
		NumberSequenceKeypoint.new(1, 1),
	})
	e.Speed = NumberRange.new(k.speed[1], k.speed[2])
	e.Lifetime = NumberRange.new(k.life[1], k.life[2])
	e.Acceleration = k.accel
	e.SpreadAngle = Vector2.new(k.spread, k.spread)
	e.LightEmission = k.light
	e.LightInfluence = if k.light > 0.6 then 0 else 0.7
	e.Rotation = NumberRange.new(0, 360)
	e.RotSpeed = NumberRange.new(-90, 90)
	e.Drag = if k.speed[2] > 30 then 2 else 1
	e.Parent = parent
	return e
end

local function anchorAt(): Attachment
	local a = Instance.new("Attachment")
	a.Parent = Workspace.Terrain
	return a
end

-- normal = where the particles fly (default: up)
function Effects.Burst(kind: string, pos: Vector3, count: number, normal: Vector3?)
	local list = emitters[kind]
	if not list then
		list = { index = 0 }
		for i = 1, POOL do
			local a = anchorAt()
			list[i] = { a, buildEmitter(kind, a) }
		end
		emitters[kind] = list
	end
	list.index = list.index % POOL + 1
	local item = list[list.index]
	local up = normal or V(0, 1, 0)
	local side = if math.abs(up.Y) > 0.98 then V(1, 0, 0) else V(0, 1, 0)
	item[1].CFrame = CFrame.lookAt(pos, pos + up, side) * CFrame.Angles(-math.pi / 2, 0, 0) -- the Y axis looks along the normal
	item[2]:Emit(count)
end

------------------------------------------------------------------------
-- Crumbs: little pieces with simple gravity (dirt, sparks of metal), and foam balls
------------------------------------------------------------------------
local CRUMBS = 60
local crumbs, crumbIndex = {}, 0
local shots, shotIndex = {}, 0
local FAR = CFrame.new(0, -300, 0) -- above FallenPartsDestroyHeight

local function crumb(pos: Vector3, velocity: Vector3, size: number, color: Color3, life: number, material: Enum.Material?)
	crumbIndex = crumbIndex % CRUMBS + 1
	local c = crumbs[crumbIndex]
	if not c then
		c = { part = part(Enum.PartType.Block, color, M.Slate) }
		c.part.Parent = folder
		crumbs[crumbIndex] = c
	end
	c.part.Size = V(size, size * 0.7, size * 0.9)
	c.part.Color = color
	c.part.Material = material or M.Slate
	c.pos, c.v, c.t, c.life = pos, velocity, 0, life
	c.rot = CFrame.Angles(math.random() * 6, math.random() * 6, 0)
	c.spin = V(math.random() - 0.5, math.random() - 0.5, math.random() - 0.5) * 16
end

function Effects.Crumbs(pos: Vector3, normal: Vector3, color: Color3, count: number, size: number, power: number?, material: Enum.Material?)
	local k = power or 1
	for _ = 1, count do
		local r = V(math.random() - 0.5, math.random() - 0.3, math.random() - 0.5)
		crumb(pos + r * size, (normal * (6 + math.random() * 8) + r * 14) * k, size * (0.5 + math.random() * 0.8), color:Lerp(Color3.new(), math.random() * 0.3), 0.7 + math.random() * 0.5, material)
	end
end

-- a ball of foam that flies from the tool to the dirt
local function shoot(from: Vector3, to: Vector3, color: Color3, size: number)
	shotIndex = shotIndex % 10 + 1
	local s = shots[shotIndex]
	if not s then
		s = { part = part(Enum.PartType.Ball, color, M.SmoothPlastic) }
		s.part.Transparency = 0.1
		s.part.Parent = folder
		shots[shotIndex] = s
	end
	s.part.Size = V(size, size, size)
	s.part.Color = color
	s.from, s.to, s.t = from, to, 0
	s.time = math.clamp((to - from).Magnitude / 130, 0.05, 0.22)
end

------------------------------------------------------------------------
-- Sprays: a beam from the tip of the tool to the dirt + splashes
------------------------------------------------------------------------
local FX = {
	bubbles = { kind = "foam", count = 7, sound = "Scrub" },
	water = { kind = "water", count = 9, sound = "Water", beam = { rgb(236, 250, 255), rgb(120, 206, 255), 0.35, 1.3, 0.25 } },
	steam = { kind = "steam", count = 5, sound = "Steam", beam = { rgb(255, 255, 255), rgb(226, 236, 248), 0.4, 3, 0.62 } },
	laser = { kind = "laser", count = 6, sound = "Laser", beam = { rgb(255, 170, 200), rgb(255, 40, 110), 0.4, 0.4, 0 }, glow = true },
	nano = { kind = "nano", count = 8, sound = "Laser", beam = { rgb(214, 180, 255), rgb(140, 70, 255), 0.9, 1.6, 0.2 }, glow = true, curve = 5 },
}
local sprays = {}

local function makeSpray()
	local s = { tip = anchorAt(), target = anchorAt() }
	s.beams = {}
	for i = 1, 2 do
		local b = Instance.new("Beam")
		b.Attachment0 = s.tip
		b.Attachment1 = s.target
		b.FaceCamera = true
		b.Segments = 8
		b.Enabled = false
		b.Parent = s.tip
		s.beams[i] = b
	end
	return s
end

local function tipOf(character: Model?): Vector3?
	local tool = character and character:FindFirstChild("CleaningTool")
	local tip = tool and tool:FindFirstChild("Tip", true)
	if tip then
		return (tip :: Attachment).WorldPosition
	end
	local hand = character and (character:FindFirstChild("RightHand") or character:FindFirstChild("Right Arm"))
	return hand and (hand :: BasePart).Position
end

-- key = who sprays (one spray per player). strong = our own scrub (sound, more particles).
function Effects.Spray(key: any, character: Model?, pos: Vector3, normal: Vector3, fxName: string, strong: boolean?)
	local fx = FX[fxName] or FX.bubbles
	local from = tipOf(character)
	if not from then
		return
	end
	local s = sprays[key]
	if not s then
		s = makeSpray()
		sprays[key] = s
	end
	s.character = character
	s.goal = pos
	s.off = os.clock() + (if strong then 0.16 else 0.3)
	if fx.beam then
		local b = fx.beam
		for i, beam in s.beams do
			beam.Color = ColorSequence.new(if i == 1 then b[1] else b[2])
			beam.Width0 = b[3] * (if i == 1 then 0.5 else 1)
			beam.Width1 = b[4] * (if i == 1 then 0.45 else 1)
			beam.Transparency = NumberSequence.new(if i == 1 then b[5] * 0.6 else math.min(0.9, b[5] + 0.35), math.min(1, b[5] + 0.3))
			beam.LightEmission = if fx.glow then 1 else 0.4
			beam.LightInfluence = if fx.glow then 0 else 0.6
			local curve = if fx.curve then fx.curve * (if i == 1 then 1 else -1) else 0
			beam.CurveSize0 = curve
			beam.CurveSize1 = -curve
			beam.Enabled = true
		end
	else
		for _, beam in s.beams do
			beam.Enabled = false
		end
		shoot(from, pos, rgb(250, 253, 255), 0.9 + math.random() * 0.5)
	end
	Effects.Burst(fx.kind, pos + normal * 0.3, if strong then fx.count else math.ceil(fx.count / 2), normal)
	if strong then
		Sounds.Play(fx.sound, { gap = 0.08 })
	else
		Sounds.Play(fx.sound, { gap = 0.2, at = pos, volume = 0.6, near = 12, far = 90 })
	end
end

function Effects.Forget(key: any)
	local s = sprays[key]
	if s then
		sprays[key] = nil
		s.tip:Destroy()
		s.target:Destroy()
	end
end

------------------------------------------------------------------------
-- Numbers that fly up
------------------------------------------------------------------------
local NUMBERS = 18
local numbers, numberIndex = {}, 0
function Effects.Number(pos: Vector3, text: string, color: Color3, size: number)
	numberIndex = numberIndex % NUMBERS + 1
	local n = numbers[numberIndex]
	if not n then
		local anchor = anchorAt()
		local gui = UI.New("BillboardGui", { Name = "Number", Adornee = anchor, Size = UDim2.fromOffset(170, 44), AlwaysOnTop = true, LightInfluence = 0, MaxDistance = 220, Parent = anchor })
		local label = UI.New("TextLabel", { BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Font = UI.BLACK, TextColor3 = WHITE, Text = "", Parent = gui }, { UI.Stroke(UI.C.ink, 2, 0.15, true) })
		n = { anchor = anchor, gui = gui, label = label, stroke = label.UIStroke }
		numbers[numberIndex] = n
	end
	n.anchor.CFrame = CFrame.new(pos)
	n.label.Text = text
	n.label.TextColor3 = color
	n.size = size
	n.drift = (math.random() - 0.5) * 2.4
	n.t = 0
	n.gui.Enabled = true
end

------------------------------------------------------------------------
-- Rings, circles, rays
------------------------------------------------------------------------
local SEGMENTS = 40
local rings = {}

-- a red wave on the ground; onPass(radius) is not needed: the server decides who is hit
function Effects.Ring(pos: Vector3, speed: number, max: number, color: Color3, height: number?)
	local ring
	for _, r in rings do
		if r.free then
			ring = r
			break
		end
	end
	if not ring then
		ring = { parts = {}, frames = {} }
		for i = 1, SEGMENTS do
			local p = part(Enum.PartType.Block, color, M.Neon)
			p.Parent = folder
			ring.parts[i] = p
		end
		table.insert(rings, ring)
	end
	for _, p in ring.parts do
		p.Color = color
		p.Transparency = 0
	end
	ring.free = false
	ring.pos, ring.speed, ring.max, ring.r, ring.h = pos, speed, max, 3, height or 1.8
	return ring
end

local timed = {} -- { t, time, fn(k), done() }
local function animate(seconds: number, fn, done)
	table.insert(timed, { t = 0, time = seconds, fn = fn, done = done })
end
Effects.Animate = animate

-- a filled circle on the ground that warns about a blow
function Effects.Circle(pos: Vector3, radius: number, seconds: number)
	local flat = CFrame.new(pos + V(0, 0.25, 0)) * CFrame.Angles(0, 0, math.pi / 2)
	local zone = part(Enum.PartType.Cylinder, rgb(255, 40, 50), M.Neon)
	zone.Size = V(0.2, radius * 2, radius * 2)
	zone.CFrame = flat
	zone.Parent = folder
	local core = part(Enum.PartType.Cylinder, rgb(255, 120, 90), M.Neon)
	core.CFrame = flat + V(0, 0.06, 0)
	core.Parent = folder
	animate(seconds, function(k)
		zone.Transparency = 0.72 + 0.14 * math.sin(k * seconds * 18)
		core.Transparency = 0.55
		core.Size = V(0.2, math.max(0.2, radius * 2 * k), math.max(0.2, radius * 2 * k))
	end, function()
		zone:Destroy()
		core:Destroy()
	end)
end

-- a thick beam of light. from / to may be functions (they follow moving robots).
function Effects.Ray(from, to, color: Color3, width: number, seconds: number)
	local outer = part(Enum.PartType.Cylinder, color, M.Neon)
	local inner = part(Enum.PartType.Cylinder, color:Lerp(WHITE, 0.75), M.Neon)
	outer.Parent = folder
	inner.Parent = folder
	local function at(v): Vector3
		return if type(v) == "function" then v() else v
	end
	animate(seconds, function(k)
		local a, b = at(from), at(to)
		local d = (b - a).Magnitude
		if d < 0.1 then
			return
		end
		local w = width * (if k < 0.15 then k / 0.15 elseif k > 0.7 then (1 - k) / 0.3 else 1) * (0.88 + 0.12 * math.sin(os.clock() * 60))
		local cf = CFrame.lookAt((a + b) / 2, b) * CFrame.Angles(0, math.pi / 2, 0)
		outer.Size = V(d, math.max(0.05, w), math.max(0.05, w))
		inner.Size = V(d, math.max(0.05, w * 0.45), math.max(0.05, w * 0.45))
		outer.Transparency = 0.45
		outer.CFrame = cf
		inner.CFrame = cf
	end, function()
		outer:Destroy()
		inner:Destroy()
	end)
end

-- a glowing ball that grows and fades (shield, foam, flashes)
function Effects.Bubble(pos: Vector3, radius: number, color: Color3, seconds: number, material: Enum.Material?, alpha: number?)
	local b = part(Enum.PartType.Ball, color, material or M.ForceField)
	b.CFrame = CFrame.new(pos)
	b.Parent = folder
	local a = alpha or 0.1
	animate(seconds, function(k)
		local grow = 1 - (1 - math.min(1, k * 2.4)) ^ 3
		local d = math.max(0.2, radius * 2 * grow)
		b.Size = V(d, d, d)
		b.Transparency = if k < 0.4 then a else a + (1 - a) * (k - 0.4) / 0.6
	end, function()
		b:Destroy()
	end)
	return b
end

function Effects.Explosion(pos: Vector3, size: number, quiet: boolean?)
	Effects.Burst("fire", pos, math.floor(6 + size * 4))
	Effects.Burst("sparks", pos, math.floor(12 + size * 10))
	Effects.Burst("smoke", pos, math.floor(4 + size * 4))
	Effects.Burst("wave", pos, 1)
	Effects.Crumbs(pos, V(0, 1, 0), rgb(70, 74, 88), math.floor(5 + size * 4), 0.7 + size * 0.5, 2.4, M.Metal)
	Cam.Shake(0.35 + size * 0.2, pos, 320)
	if not quiet then
		Sounds.Play("Explosion", { at = pos, gap = 0.08, near = 60, far = 520 })
	end
end

------------------------------------------------------------------------
-- Dirt
------------------------------------------------------------------------
-- a hit that did not remove the patch
-- a wrecked car flies in an arc and crashes; the wreck burns for a while
local CARS = { rgb(214, 160, 40), rgb(60, 96, 170), rgb(150, 52, 52), rgb(120, 126, 138) }
function Effects.ThrowCar(from: Vector3, to: Vector3, seconds: number)
	local color = CARS[math.random(1, #CARS)]
	local parts, offsets = {}, {}
	local function add(size: Vector3, cf: CFrame, c: Color3, material: Enum.Material)
		local p = part(Enum.PartType.Block, c, material)
		p.Size = size
		p.Parent = folder
		table.insert(parts, p)
		table.insert(offsets, cf)
	end
	add(V(6, 2, 12), CFrame.new(), color, M.CorrodedMetal)
	add(V(5.2, 1.7, 6), CFrame.new(0, 1.8, 0.8), color:Lerp(Color3.new(), 0.3), M.CorrodedMetal)
	add(V(5.4, 1, 5), CFrame.new(0, 1.8, 0.8), rgb(24, 28, 38), M.Glass)
	add(V(6.5, 1.9, 1.9), CFrame.new(0, -0.9, 3.7), rgb(22, 22, 26), M.SmoothPlastic)
	add(V(6.5, 1.9, 1.9), CFrame.new(0, -0.9, -3.7), rgb(22, 22, 26), M.SmoothPlastic)
	local function place(cf: CFrame)
		for i, p in parts do
			p.CFrame = cf * offsets[i]
		end
	end
	place(CFrame.new(from))
	Effects.Circle(to, 7, seconds)
	local turn = V(6 + math.random() * 4, math.random() * 4, math.random() * 5)
	local smoke = 0
	animate(seconds, function(k)
		local p = from:Lerp(to, k) + V(0, math.sin(k * math.pi) * 24, 0)
		place(CFrame.new(p) * CFrame.Angles(turn.X * k, turn.Y * k, turn.Z * k))
		if k > smoke then
			smoke = k + 0.07
			Effects.Burst("smoke", p, 1)
			Effects.Burst("fire", p, 2)
		end
	end, function()
		local rest = to + V(0, 2.2, 0)
		place(CFrame.new(rest) * CFrame.Angles(math.rad(-12), turn.Y, math.rad(26)))
		Effects.Explosion(to + V(0, 2, 0), 1.7)
		smoke = 0
		animate(4.5, function(k)
			if k > smoke then
				smoke = k + 0.06
				Effects.Burst("fire", rest, 2)
				Effects.Burst("smoke", rest, 1)
			end
			for _, p in parts do
				p.Transparency = math.max(0, k * 5 - 4)
			end
		end, function()
			for _, p in parts do
				p:Destroy()
			end
		end)
	end)
end

function Effects.DirtHit(pos: Vector3, normal: Vector3, color: Color3)
	Effects.Crumbs(pos + normal * 0.4, normal, color, 2, 0.42)
end
-- the patch is gone
function Effects.DirtGone(pos: Vector3, normal: Vector3, color: Color3, near: boolean)
	Effects.Crumbs(pos + normal * 0.5, normal, color, if near then 6 else 3, 0.62, 1.2)
	Effects.Burst("shine", pos + normal * 0.6, if near then 9 else 4, normal)
	Sounds.Play("Pop", { at = pos, gap = 0.05, near = 20, far = 130, volume = if near then 1 else 0.6 })
end

------------------------------------------------------------------------
-- Markers: "go there" signs that are visible through walls
------------------------------------------------------------------------
-- Returns { Set(pos or nil, text) }.
function Effects.Marker(color: Color3, icon: string)
	local anchor = anchorAt()
	local gui = UI.New("BillboardGui", { Name = "Marker", Adornee = anchor, Size = UDim2.fromOffset(150, 78), AlwaysOnTop = true, LightInfluence = 0, Enabled = false, Parent = anchor })
	local tile = UI.New(
		"Frame",
		{ AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 2), Size = UDim2.fromOffset(34, 34), Rotation = 45, BackgroundColor3 = color:Lerp(UI.C.ink, 0.55), BackgroundTransparency = 0.1, Parent = gui },
		{ UI.Corner(7), UI.Stroke(color, 2, 0) }
	)
	UI.Label(gui, icon, { Position = UDim2.fromOffset(0, 2), Size = UDim2.new(1, 0, 0, 34), TextSize = 18, TextXAlignment = Enum.TextXAlignment.Center })
	local label = UI.Label(gui, "", { Position = UDim2.fromOffset(0, 46), Size = UDim2.new(1, 0, 0, 18), TextSize = 14, Font = UI.BLACK, TextColor3 = color:Lerp(WHITE, 0.5), TextXAlignment = Enum.TextXAlignment.Center })
	UI.Stroke(UI.C.ink, 1.6, 0.1, true).Parent = label
	local marker = { gui = gui, pos = nil }
	function marker.Set(pos: Vector3?, text: string?)
		marker.pos = pos
		gui.Enabled = pos ~= nil
		if pos then
			anchor.CFrame = CFrame.new(pos)
			local s = 1 + 0.12 * math.sin(os.clock() * 5)
			tile.Size = UDim2.fromOffset(34 * s, 34 * s)
			if text and label.Text ~= text then
				label.Text = text
			end
		end
	end
	return marker
end

------------------------------------------------------------------------
-- One loop for everything that moves
------------------------------------------------------------------------
local function update(dt: number)
	local parts, frames = {}, {}
	for _, c in crumbs do
		if c.life then
			c.t += dt
			if c.t >= c.life or c.pos.Y < -1 then
				c.life = nil
				table.insert(parts, c.part)
				table.insert(frames, FAR)
			else
				c.v += V(0, -52 * dt, 0)
				c.pos += c.v * dt
				table.insert(parts, c.part)
				table.insert(frames, CFrame.new(c.pos) * CFrame.Angles(c.spin.X * c.t, c.spin.Y * c.t, c.spin.Z * c.t) * c.rot)
			end
		end
	end
	for _, s in shots do
		if s.t then
			s.t += dt
			local k = s.t / s.time
			table.insert(parts, s.part)
			if k >= 1 then
				s.t = nil
				table.insert(frames, FAR)
			else
				table.insert(frames, CFrame.new(s.from:Lerp(s.to, k) + V(0, math.sin(k * math.pi) * 0.8, 0)))
			end
		end
	end
	for _, ring in rings do
		if not ring.free then
			ring.r += ring.speed * dt
			local done = ring.r >= ring.max
			local fade = math.clamp((ring.r / ring.max - 0.75) / 0.25, 0, 1)
			local length = 2 * math.pi * ring.r / SEGMENTS * 1.04
			for i, p in ring.parts do
				if not done then
					local a = i / SEGMENTS * math.pi * 2
					p.Size = V(length, ring.h, 1.1)
					p.Transparency = 0.15 + 0.85 * fade
					table.insert(frames, CFrame.new(ring.pos + V(math.sin(a) * ring.r, ring.h / 2, math.cos(a) * ring.r)) * CFrame.Angles(0, a, 0))
				else
					table.insert(frames, FAR)
				end
				table.insert(parts, p)
			end
			ring.free = done
		end
	end
	if #parts > 0 then
		Workspace:BulkMoveTo(parts, frames, Enum.BulkMoveMode.FireCFrameChanged)
	end

	for i = #timed, 1, -1 do
		local a = timed[i]
		a.t += dt
		if a.t >= a.time then
			table.remove(timed, i)
			if a.done then
				a.done()
			end
		else
			a.fn(a.t / a.time)
		end
	end

	local t = os.clock()
	for _, s in sprays do
		if s.off then
			if t > s.off then
				s.off = nil
				for _, b in s.beams do
					b.Enabled = false
				end
			else
				local from = tipOf(s.character)
				if from then
					s.tip.CFrame = CFrame.lookAt(from, s.goal) * CFrame.Angles(0, math.pi / 2, 0)
					s.target.CFrame = CFrame.lookAt(s.goal, from) * CFrame.Angles(0, -math.pi / 2, 0)
				end
			end
		end
	end

	for _, n in numbers do
		if n.t then
			n.t += dt
			local k = n.t / 0.9
			if k >= 1 then
				n.t = nil
				n.gui.Enabled = false
			else
				local pop = if k < 0.12 then 0.6 + k / 0.12 * 0.6 elseif k < 0.25 then 1.2 - (k - 0.12) / 0.13 * 0.2 else 1
				n.label.TextSize = math.floor(n.size * pop + 0.5)
				n.gui.StudsOffsetWorldSpace = V(n.drift * k, 0.6 + 3.4 * (1 - (1 - k) ^ 2), 0)
				local fade = math.clamp((k - 0.6) / 0.4, 0, 1)
				n.label.TextTransparency = fade
				n.stroke.Transparency = 0.15 + 0.85 * fade
			end
		end
	end
end

function Effects.Start()
	folder = Instance.new("Folder")
	folder.Name = "ClientEffects"
	folder.Parent = Workspace
	Effects.folder = folder
	RunService.RenderStepped:Connect(update)
end

-- Smooth colour flash of the whole picture.
local correction = nil
function Effects.Tint(color: Color3, saturation: number, contrast: number, seconds: number)
	if not correction then
		correction = Instance.new("ColorCorrectionEffect")
		correction.Name = "ClientTint"
		correction.Parent = game:GetService("Lighting")
	end
	TweenService:Create(correction, TweenInfo.new(seconds), { TintColor = color, Saturation = saturation, Contrast = contrast }):Play()
end

return Effects
