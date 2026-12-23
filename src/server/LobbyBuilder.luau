--!nonstrict
-- Builds the lobby: one abandoned street in the fog. Dead concrete houses on both sides, six plain
-- concrete squares with rusty corner marks, a street lamp over each of them, and the sleeping giant
-- under dust and vines at the end. Nothing shines until somebody steps into a square.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local GiantDef = require(Shared.GiantDef)
local Rig = require(Shared.Rig)
local L = require(Shared.LobbyLayout)
local Build = require(script.Parent.Build)
local Mood = require(script.Parent.Mood)
local Ruins = require(script.Parent.Ruins)

local LobbyBuilder = {}

local V = Vector3.new
local M = Enum.Material
local rgb = Color3.fromRGB
local rad = math.rad

local ASPHALT = rgb(58, 61, 62)
local CRACK = rgb(30, 32, 33)
local SLAB = rgb(92, 95, 94)
local SLAB_EDGE = rgb(62, 65, 65)
local RUST = rgb(134, 88, 44)
local AMBER = rgb(255, 180, 92)
local BONE = rgb(217, 210, 193)
local STEEL = rgb(42, 45, 47)
local VINE = rgb(62, 78, 46)
local FACADES = { rgb(134, 130, 118), rgb(112, 112, 106), rgb(124, 116, 102), rgb(100, 104, 102) }
local HOLE = rgb(16, 18, 20)
local PLANK = rgb(92, 72, 50)

local BLACK_FONT = Enum.Font.GothamBlack
local BOLD_FONT = Enum.Font.GothamBold

local QUIET = { CanCollide = false, CanQuery = false, CanTouch = false, CastShadow = false }

------------------------------------------------------------------------
-- Party squares
------------------------------------------------------------------------
-- a thin crooked line on the ground
local function crack(parent: Instance, rand, x: number, y: number, z: number, length: number, limit: number?)
	local a = rand(0, math.pi * 2)
	for _ = 1, 4 do
		local step = length / 4 * rand(0.7, 1.3)
		local nx, nz = x + math.sin(a) * step, z + math.cos(a) * step
		if limit and (math.abs(nx) > limit or math.abs(nz) > limit) then
			return
		end
		Build.Decor(parent, V(0.16, 0.05, step + 0.1), CFrame.lookAt(V((x + nx) / 2, y, (z + nz) / 2), V(nx, y, nz)), CRACK, M.SmoothPlastic)
		x, z = nx, nz
		a += rand(-0.9, 0.9)
	end
end

-- a street lamp that leans over the square; it is dark until somebody is there
local function padLamp(model: Instance, pos: Vector3, side: number)
	local foot = V(side * (L.RoadX + 1.6), 0.8, pos.Z - 2)
	local top = foot + V(0, 21, 0)
	Build.Box(model, V(1.8, 1.4, 1.8), CFrame.new(foot + V(0, 0.7, 0)), STEEL, M.Concrete)
	Build.Pillar(model, 21, 0.8, foot, STEEL, M.CorrodedMetal)
	local tip = V(pos.X + side * 3, 21.2, pos.Z)
	Build.Beam(model, top, tip, 0.5, STEEL, M.CorrodedMetal, QUIET)
	Build.Beam(model, foot + V(0, 17, 0), top:Lerp(tip, 0.35), 0.3, STEEL, M.CorrodedMetal, QUIET)
	Build.Decor(model, V(4.2, 0.7, 2), CFrame.new(tip + V(0, 0, 0)), STEEL, M.Metal)
	local bulb = Build.Decor(model, V(3.6, 0.2, 1.5), CFrame.new(tip - V(0, 0.42, 0)), rgb(66, 62, 54), M.SmoothPlastic)
	bulb.Name = "Bulb"
	local spot = Instance.new("SpotLight")
	spot.Face = Enum.NormalId.Bottom
	spot.Angle = 74
	spot.Range = 40
	spot.Brightness = 5
	spot.Color = AMBER
	spot.Shadows = true
	spot.Enabled = false
	spot.Parent = bulb
	-- the visible cone of light in the fog
	local a0 = Instance.new("Attachment")
	a0.Position = V(0, -0.1, 0)
	a0.Parent = bulb
	local a1 = Instance.new("Attachment")
	a1.Position = V(-side * 3, L.PadTop - bulb.Position.Y, 0)
	a1.Parent = bulb
	local cone = Instance.new("Beam")
	cone.Attachment0 = a0
	cone.Attachment1 = a1
	cone.Width0 = 3
	cone.Width1 = 15
	cone.Segments = 1
	cone.FaceCamera = true
	cone.LightEmission = 1
	cone.LightInfluence = 0
	cone.Color = ColorSequence.new(AMBER)
	cone.Transparency = NumberSequence.new(0.78, 1)
	cone.Enabled = false
	cone.Parent = bulb
	return bulb, spot, cone
end

local function buildPad(parent: Instance, rand, id: number, pos: Vector3)
	local model = Instance.new("Model")
	model.Name = "Pad" .. id
	local half, top = L.PadHalf, L.PadTop
	local side = math.sign(pos.X)
	Build.Box(model, V(half * 2 + 1.8, 0.7, half * 2 + 1.8), CFrame.new(pos + V(0, 0.2, 0)), SLAB_EDGE, M.Concrete)
	local floor = Build.Box(model, V(half * 2, 0.7, half * 2), CFrame.new(pos + V(0, top - 0.35, 0)), SLAB, M.Concrete)
	floor.Name = "Floor"
	Build.Decor(model, V(0.12, 0.05, half * 2), CFrame.new(pos + V(0, top + 0.01, 0)), CRACK, M.SmoothPlastic)
	Build.Decor(model, V(half * 2, 0.05, 0.12), CFrame.new(pos + V(0, top + 0.01, 0)), CRACK, M.SmoothPlastic)
	local cracks = Instance.new("Model")
	cracks.Name = "Cracks"
	for _ = 1, 3 do
		crack(cracks, rand, rand(-6, 6), 0, rand(-6, 6), 6, half - 0.4)
	end
	for _, c in cracks:GetChildren() do
		c.CFrame += pos + V(0, top + 0.02, 0)
	end
	cracks.Parent = model
	-- corner marks: old paint, the only thing that lights up
	local marks = {}
	local k, long = half - 1, 3.2
	for _, sx in { -1, 1 } do
		for _, sz in { -1, 1 } do
			table.insert(marks, Build.Decor(model, V(long, 0.08, 0.42), CFrame.new(pos + V(sx * (k - long / 2 + 0.21), top + 0.05, sz * k)), RUST, M.SmoothPlastic))
			table.insert(marks, Build.Decor(model, V(0.42, 0.08, long), CFrame.new(pos + V(sx * k, top + 0.05, sz * (k - long / 2 + 0.21))), RUST, M.SmoothPlastic))
		end
	end
	local bulb, spot, cone = padLamp(model, pos, side)

	-- the words over the square
	local g = Instance.new("BillboardGui")
	g.Name = "Label"
	g.Size = UDim2.fromScale(10, 4)
	g.LightInfluence = 0
	g.MaxDistance = 110
	local anchor = Build.Decor(model, V(1, 1, 1), CFrame.new(pos + V(0, 9.4, 0)), BONE, M.SmoothPlastic, { Transparency = 1, Name = "LabelPoint" })
	g.Adornee = anchor
	g.Parent = anchor
	local function line(name: string, y: number, h: number, font: Enum.Font, color: Color3): TextLabel
		local t = Build.Text(g, "", color, { Name = name, Font = font, Position = UDim2.fromScale(0, y), Size = UDim2.fromScale(1, h), TextStrokeTransparency = 0.75 })
		return t
	end
	local gui = { status = line("Status", 0, 0.5, BLACK_FONT, BONE), detail = line("Detail", 0.54, 0.22, BOLD_FONT, BONE), tier = line("Tier", 0.78, 0.2, BOLD_FONT, BONE) }
	model.Parent = parent
	return { id = id, model = model, position = pos, marks = marks, bulb = bulb, spot = spot, cone = cone, gui = gui }
end

-- lit = somebody is on the square
function LobbyBuilder.Light(pad, lit: boolean)
	for _, m in pad.marks do
		m.Color = if lit then AMBER else RUST
		m.Material = if lit then M.Neon else M.SmoothPlastic
	end
	pad.bulb.Color = if lit then rgb(255, 214, 150) else rgb(66, 62, 54)
	pad.bulb.Material = if lit then M.Neon else M.SmoothPlastic
	pad.spot.Enabled = lit
	pad.cone.Enabled = lit
end

------------------------------------------------------------------------
-- The street
------------------------------------------------------------------------
local FAR, NEAR = -190, 92

local function buildStreet(parent: Instance, rand)
	local folder = Instance.new("Folder")
	folder.Name = "Street"
	local mid, len = (FAR + NEAR) / 2, NEAR - FAR
	Build.Box(folder, V(L.RoadX * 2, 1, len), CFrame.new(0, L.DeckY - 0.5, mid), ASPHALT, M.Asphalt)
	for _, s in { -1, 1 } do
		-- sidewalk of big plates and a kerb
		local width = L.WallX - L.RoadX
		Build.Box(folder, V(width, 1.4, len), CFrame.new(s * (L.RoadX + width / 2), 0.1, mid), rgb(96, 98, 95), M.Concrete)
		Build.Box(folder, V(0.8, 1.5, len), CFrame.new(s * (L.RoadX + 0.2), 0.12, mid), rgb(118, 118, 112), M.Concrete)
		for z = FAR + 6, NEAR - 6, 9 do
			Build.Decor(folder, V(width - 1, 0.05, 0.14), CFrame.new(s * (L.RoadX + width / 2 + 0.4), 0.82, z), CRACK, M.SmoothPlastic)
		end
		-- what is left of the edge line
		for z = FAR + 40, NEAR - 10, 13 do
			if rand() < 0.6 then
				Build.Decor(folder, V(0.35, 0.05, rand(4, 11)), CFrame.new(s * (L.RoadX - 2.4), L.DeckY + 0.02, z), rgb(112, 108, 94), M.SmoothPlastic, { Transparency = rand(0.2, 0.6) })
			end
		end
	end
	for z = -150, 44, 14 do
		if rand() < 0.75 then
			Build.Decor(folder, V(0.5, 0.05, rand(4, 7)), CFrame.new(0, L.DeckY + 0.02, z), rgb(120, 114, 98), M.SmoothPlastic, { Transparency = rand(0.15, 0.55) })
		end
	end
	for _ = 1, 26 do
		crack(folder, rand, rand(-30, 30), L.DeckY + 0.03, rand(-80, 74), rand(8, 20))
	end
	-- dark patches of old repairs and wet spots
	for _ = 1, 12 do
		Build.Decor(folder, V(rand(5, 13), 0.04, rand(4, 11)), CFrame.new(rand(-30, 30), L.DeckY + 0.01, rand(-90, 70)) * CFrame.Angles(0, rand(0, 3), 0), rgb(46, 49, 50), M.Asphalt)
	end
	for _ = 1, 5 do
		Build.Decor(folder, V(rand(5, 11), 0.05, rand(3, 7)), CFrame.new(rand(-8, 8), L.DeckY + 0.02, rand(-70, 60)) * CFrame.Angles(0, rand(0, 3), 0), rgb(44, 52, 54), M.Glass, { Reflectance = 0.25, Transparency = 0.25 })
	end
	-- grass that breaks through
	for _ = 1, 34 do
		local s = if rand() < 0.5 then -1 else 1
		local atKerb = rand() < 0.6
		local x, z = if atKerb then s * (L.RoadX - rand(0.4, 1.6)) else rand(-10, 10), rand(-100, 72)
		for _ = 1, 8 do
			local h = rand(0.7, 1.9)
			Build.Decor(folder, V(0.06, h, 0.13), CFrame.new(x + rand(-1, 1), L.DeckY + h / 2 - 0.1, z + rand(-1.2, 1.2)) * CFrame.Angles(rand(-0.4, 0.4), rand(0, 3), rand(-0.4, 0.4)), VINE:Lerp(rgb(104, 100, 62), rand()), M.Grass)
		end
	end
	folder.Parent = parent
end

-- One dead block of flats. face = the middle of the bottom of its front, looking at the street (-Z).
local FLOOR, BAY = 7.4, 6
local function house(parent: Instance, rand, face: CFrame, w: number, h: number, depth: number)
	local m = Instance.new("Model")
	m.Name = "House"
	local color = FACADES[math.floor(rand(1, #FACADES + 0.99))]
	local dark = color:Lerp(HOLE, 0.35)
	local still = { CastShadow = false }
	Build.Box(m, V(w, h, depth), face * CFrame.new(0, h / 2, depth / 2 + 0.9), HOLE, M.SmoothPlastic)
	-- a grid of walls in front of the darkness makes the windows
	local floors = math.floor(h / FLOOR)
	for i = 0, floors do
		local y = i * FLOOR
		local tall = if i == 0 then 2.4 elseif i == floors then 4.4 else 3.3
		Build.Box(m, V(w + 0.3, tall, 1.2), face * CFrame.new(0, y + tall / 2, 0.5), if i == floors then dark else color, M.Concrete, still)
	end
	local bays = math.floor(w / BAY)
	for i = 0, bays do
		local x = -w / 2 + w * i / bays
		Build.Box(m, V(if i == 0 or i == bays then 3.2 else 2.1, h, 1), face * CFrame.new(x, h / 2, 0.55), color, M.Concrete, still)
	end
	local function window(i: number, f: number): CFrame
		return face * CFrame.new(-w / 2 + w * (i - 0.5) / bays, f * FLOOR + 5.2, 0)
	end
	-- boards, curtains, balconies, stains
	for _ = 1, math.floor(bays * 1.4) do
		local cf = window(math.floor(rand(1, bays + 0.99)), math.floor(rand(0, math.min(floors - 1, 9))))
		for k = -1, 1 do
			Build.Decor(m, V(4.6, 0.8, 0.25), cf * CFrame.new(0, k * 1.2 + rand(-0.2, 0.2), -0.2) * CFrame.Angles(0, 0, rad(rand(-7, 7))), PLANK:Lerp(HOLE, rand(0, 0.4)), M.WoodPlanks)
		end
	end
	for _ = 1, 3 do
		local cf = window(math.floor(rand(1, bays + 0.99)), math.floor(rand(1, math.min(floors - 1, 8)))) * CFrame.new(0, -2.3, -1.6)
		Build.Decor(m, V(5.4, 0.4, 3.6), cf, dark, M.Concrete)
		Build.Decor(m, V(5.4, 0.18, 0.18), cf * CFrame.new(0, 2.4, -1.7), STEEL, M.CorrodedMetal)
		for k = -2, 2 do
			Build.Decor(m, V(0.14, 2.4, 0.14), cf * CFrame.new(k * 1.2, 1.2, -1.7) * CFrame.Angles(0, 0, rad(rand(-6, 6))), STEEL, M.CorrodedMetal)
		end
	end
	for _ = 1, 4 do
		local y = rand(12, math.min(h - 6, 60))
		Build.Decor(m, V(rand(0.6, 1.6), rand(6, 14), 0.08), face * CFrame.new(rand(-w / 2 + 2, w / 2 - 2), y, -0.13), dark, M.Concrete, { Transparency = 0.45 })
	end
	-- vines from the roof
	for _ = 1, 3 do
		local x, y = rand(-w / 2 + 2, w / 2 - 2), math.min(h, 74)
		local long = rand(16, 46)
		for _ = 1, 4 do
			local part = long / 4
			Build.Decor(m, V(rand(0.4, 1.1), part + 1, 0.3), face * CFrame.new(x, y - part / 2, -0.35) * CFrame.Angles(0, 0, rad(rand(-9, 9))), VINE:Lerp(rgb(40, 50, 34), rand()), M.Grass)
			y -= part
			x += rand(-1, 1)
		end
	end
	-- the ground floor: a closed shutter and a door
	local shutter = face * CFrame.new(-w / 2 + w * 0.5 / bays + w / bays, 0, 0)
	Build.Decor(m, V(w / bays - 1.4, 5.4, 0.4), shutter * CFrame.new(0, 3.4, -0.1), rgb(84, 80, 72), M.CorrodedMetal)
	Build.Decor(m, V(3.2, 5.6, 0.4), face * CFrame.new(w / 2 - w * 1.5 / bays, 3.4, -0.1), rgb(66, 56, 44), M.WoodPlanks)
	m.Parent = parent
	return m, window
end

local function buildHouses(parent: Instance, rand)
	local folder = Instance.new("Folder")
	folder.Name = "Houses"
	local windows = {}
	for _, s in { -1, 1 } do
		local z = NEAR + 6
		while z > FAR do
			local w = math.floor(rand(30, 44) / BAY) * BAY
			local h = math.floor(rand(9, 17)) * FLOOR + 4
			local center = V(s * (L.WallX + rand(0, 1.5)), 0.8, z - w / 2)
			local _, window = house(folder, rand, CFrame.lookAt(center, center - V(s, 0, 0)), w, h, 26)
			table.insert(windows, { window, center.Z, math.floor(w / BAY) })
			z -= w + (if rand() < 0.3 then 5 else 1)
		end
	end
	-- the street is closed behind the spawn
	local back = V(0, 0.2, NEAR)
	house(folder, rand, CFrame.lookAt(back, back - V(0, 0, 1)), 96, 78, 20)
	-- one window still has light. Somebody is up there.
	local lit = nil
	for _, w in windows do
		if w[2] < -20 and w[2] > -60 then
			lit = w[1](math.max(1, w[3] - 1), 4)
		end
	end
	if lit then
		local glass = Build.Decor(folder, V(3.6, 3.6, 0.3), lit * CFrame.new(0, 0, 0.2), rgb(214, 142, 70), M.Neon, { Transparency = 0.15 })
		glass:AddTag("Flicker")
		Build.Decor(folder, V(0.9, 2.2, 0.2), lit * CFrame.new(-0.4, -0.8, 0), HOLE, M.SmoothPlastic)
		Build.Ball(folder, 1, (lit * CFrame.new(-0.4, 0.6, 0)).Position, HOLE, M.SmoothPlastic, QUIET)
	end
	folder.Parent = parent
end

------------------------------------------------------------------------
-- Things that were left behind
------------------------------------------------------------------------
local function wreck(parent: Instance, cf: CFrame, color: Color3)
	local m = Instance.new("Model")
	m.Name = "Wreck"
	Build.Box(m, V(6.6, 2, 14), cf * CFrame.new(0, 1.9, 0), color, M.CorrodedMetal)
	Build.Box(m, V(5.8, 0.4, 5.6), cf * CFrame.new(0, 5, 0.6), color, M.CorrodedMetal)
	for _, x in { -2.7, 2.7 } do
		for _, z in { -2, 3.2 } do
			Build.Box(m, V(0.35, 2.4, 0.35), cf * CFrame.new(x, 3.9, z) * CFrame.Angles(rad(if z < 0 then 16 else -10), 0, 0), color, M.CorrodedMetal)
		end
		for _, z in { -4.4, 4.4 } do
			Build.Cyl(m, 1, 2.6, cf * CFrame.new(x * 1.1, 1.1, z), rgb(26, 27, 28), M.Rubber)
		end
	end
	Build.Box(m, V(5.2, 1.7, 5), cf * CFrame.new(0, 3.6, 0.6), HOLE, M.SmoothPlastic, QUIET)
	Build.Decor(m, V(5.8, 0.3, 4.4), cf * CFrame.new(0, 3.1, -4.6) * CFrame.Angles(rad(9), 0, 0), color:Lerp(HOLE, 0.2), M.CorrodedMetal)
	Build.Decor(m, V(5, 0.15, 3), cf * CFrame.new(0.4, 5.28, 0.6), rgb(84, 86, 60), M.Grass)
	m.Parent = parent
end

local function deadLamp(parent: Instance, rand, pos: Vector3, side: number)
	local base = CFrame.new(pos) * CFrame.Angles(rad(rand(-5, 5)), 0, rad(rand(-6, 6)))
	Build.Cyl(parent, 20, 0.8, base * CFrame.new(0, 10, 0) * CFrame.Angles(0, 0, rad(90)), STEEL, M.CorrodedMetal)
	Build.Box(parent, V(7, 0.4, 0.4), base * CFrame.new(-side * 3, 20, 0) * CFrame.Angles(0, 0, rad(side * -8)), STEEL, M.CorrodedMetal, QUIET)
	Build.Box(parent, V(2.6, 0.6, 1.4), base * CFrame.new(-side * 6.6, 20.3, 0) * CFrame.Angles(0, 0, rad(side * 14)), STEEL, M.Metal, QUIET)
end

local function buildLeftovers(parent: Instance, rand)
	local folder = Instance.new("Folder")
	folder.Name = "Leftovers"
	wreck(folder, CFrame.new(-33, L.DeckY, 49) * CFrame.Angles(0, rad(14), 0), rgb(96, 74, 56))
	wreck(folder, CFrame.new(32, L.DeckY, -50) * CFrame.Angles(0, rad(-24), 0), rgb(76, 86, 84))
	wreck(folder, CFrame.new(-14, L.DeckY, -86) * CFrame.Angles(0, rad(72), 0), rgb(104, 92, 70))
	for _, d in { { -41.5, 13 }, { 42, 41 }, { 41, -13 }, { -42, -44 }, { -30, 68 }, { 26, 70 }, { 14, -84 } } do
		for _ = 1, 7 do
			local s = rand(1, 3.4)
			Build.Box(
				folder,
				V(s, s * rand(0.4, 0.8), s * rand(0.7, 1.3)),
				CFrame.new(d[1] + rand(-3, 3), 0.8 + s * 0.2, d[2] + rand(-4, 4)) * CFrame.Angles(rand(0, 0.7), rand(0, 3), rand(0, 0.7)),
				FACADES[math.floor(rand(1, 4.99))]:Lerp(HOLE, 0.25),
				M.Concrete
			)
		end
	end
	deadLamp(folder, rand, V(-40, 0.8, 62), -1)
	deadLamp(folder, rand, V(40, 0.8, -62), 1)
	deadLamp(folder, rand, V(-40, 0.8, -78), -1)
	-- the end of the walk: concrete blocks in front of the giant
	for x = -32, 32, 10.6 do
		if math.abs(x) > 2 then
			Build.Box(folder, V(8.4, 3, 2.6), CFrame.new(x, 1.6, L.StreetZ0 - 2 + rand(-1, 1)) * CFrame.Angles(0, rad(rand(-9, 9)), 0), rgb(112, 110, 104), M.Concrete)
		end
	end
	-- cables between the houses, one of them hangs down
	for i, z in { 40, 8, -34, -66 } do
		local y = 38 + i * 3
		local a, b = V(-L.WallX, y, z), V(L.WallX, y + rand(-5, 5), z + rand(-12, 12))
		local low = (a + b) / 2 - V(0, 9, 0)
		for k = 0, 5 do
			local function at(t: number): Vector3
				return a:Lerp(low, t):Lerp(low:Lerp(b, t), t)
			end
			Build.Beam(folder, at(k / 6), at((k + 1) / 6), 0.2, rgb(24, 25, 26), M.Rubber, QUIET)
		end
	end
	folder.Parent = parent
end

-- The board at the first house: who won most often.
local function buildBoard(parent: Instance)
	local cf = CFrame.lookAt(V(L.WallX - 4, 8.6, 58), V(8, 6, 46))
	local m = Instance.new("Model")
	m.Name = "Board"
	local board = Build.Box(m, V(12, 13, 0.5), cf, rgb(20, 22, 23), M.Metal)
	Build.Box(m, V(12.8, 13.8, 0.5), cf * CFrame.new(0, 0, 0.3), rgb(70, 60, 48), M.CorrodedMetal)
	for _, s in { -1, 1 } do
		Build.Box(m, V(0.6, 10, 0.6), cf * CFrame.new(s * 4.6, -5.6, 0.6), STEEL, M.CorrodedMetal)
	end
	local g = Instance.new("SurfaceGui")
	g.Face = Enum.NormalId.Front
	g.LightInfluence = 0.25
	g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	g.PixelsPerStud = 32
	g.Parent = board
	local function text(x: number, y: number, w: number, h: number, color: Color3, font: Enum.Font, align): TextLabel
		return Build.Text(g, "", color, { Font = font, Position = UDim2.fromScale(x, y), Size = UDim2.fromScale(w, h), TextXAlignment = align, TextStrokeTransparency = 1 })
	end
	text(0.07, 0.04, 0.86, 0.075, AMBER, BLACK_FONT, Enum.TextXAlignment.Left).Text = "SURVIVORS"
	text(0.07, 0.115, 0.86, 0.045, rgb(150, 145, 132), BOLD_FONT, Enum.TextXAlignment.Left).Text = "monsters beaten"
	local rows = {}
	for i = 1, 10 do
		local y = 0.19 + (i - 1) * 0.077
		text(0.07, y, 0.08, 0.055, if i <= 3 then AMBER else rgb(130, 126, 116), BLACK_FONT, Enum.TextXAlignment.Left).Text = tostring(i)
		rows[i] = { name = text(0.17, y, 0.58, 0.055, BONE, BOLD_FONT, Enum.TextXAlignment.Left), wins = text(0.76, y, 0.17, 0.055, AMBER, BLACK_FONT, Enum.TextXAlignment.Right) }
		rows[i].name.Text = "-"
	end
	m.Parent = parent
	return rows
end

------------------------------------------------------------------------
-- The giant: what the players come for
------------------------------------------------------------------------
local function buildGiant(parent: Instance, rand)
	local model = Instance.new("Model")
	model.Name = "Monument"
	local base = CFrame.new(L.Giant)
	local plates = {}
	local pose = Rig.Offset(GiantDef.Poses.Stand, { Head = Rig.Rot(16, 0, 4), ArmL = Rig.Rot(0, 0, 0) })
	Rig.Build(GiantDef, { root = base * pose.root, rot = pose.rot }, model, function(p, spec)
		local tone = GiantDef.Tones[spec.tone]
		p.Color = tone.dusty
		p.Material = tone.material
		-- nothing glows on a sleeping giant but the heart
		if (tone.material == M.Neon and p.Size.Magnitude < 9) or spec.kind == "eye" or spec.kind == "socket" then
			p.Color = rgb(58, 46, 34)
			p.Material = M.SmoothPlastic
		elseif tone.material == M.Neon then
			p.Color = rgb(176, 108, 40)
		end
		p.CanCollide = false
		p.CanQuery = false
		p.CanTouch = false
		p.CastShadow = spec.kind == "armor"
		if spec.kind == "armor" and p.Size.Magnitude > 12 then
			table.insert(plates, p)
		end
	end)
	-- vines hang from the big plates
	for _ = 1, 34 do
		local p = plates[math.floor(rand(1, #plates + 0.99))]
		local from = (p.CFrame * CFrame.new(rand(-0.4, 0.4) * p.Size.X, -p.Size.Y * 0.35, p.Size.Z * 0.5)).Position
		local long = math.min(rand(8, 24), from.Y - 1)
		for _ = 1, 3 do
			local to = from - V(rand(-1, 1), long / 3, rand(-0.8, 0.8))
			Build.Beam(model, from, to, rand(0.3, 0.7), VINE:Lerp(rgb(36, 44, 32), rand()), M.Grass, QUIET)
			from = to
		end
	end
	-- the eye sleeps: a dim ember. The core still glows between the ribs.
	local ember = Build.Decor(model, V(1, 1, 1), base * CFrame.new(0, 100, 24), AMBER, M.SmoothPlastic, { Transparency = 1 })
	Build.Light(ember, AMBER, 22, 0.35)
	local core = Build.Decor(model, V(1, 1, 1), base * CFrame.new(0, 68, 15), AMBER, M.SmoothPlastic, { Transparency = 1 })
	Build.Light(core, AMBER, 30, 0.9)
	model.Parent = parent
	return model
end

-- banks of fog on the ground and dust in the air
local function buildAir(parent: Instance)
	local folder = Instance.new("Folder")
	folder.Name = "Air"
	local function cloud(size: Vector3, pos: Vector3, opts)
		local p = Build.Decor(folder, size, CFrame.new(pos), HOLE, M.SmoothPlastic, { Transparency = 1 })
		local e = Build.Emitter(p, opts)
		e.LightInfluence = 0.6
		return e
	end
	cloud(V(70, 6, 50), V(0, 6, -96), { texture = "smoke", color = rgb(126, 138, 132), size = NumberSequence.new(16, 34), rate = 5, speed = 1, lifetime = 9, spread = 180, transparency = 0.86 })
	cloud(V(70, 2, 90), V(0, 1, -20), { texture = "smoke", color = rgb(116, 126, 122), size = NumberSequence.new(8, 18), rate = 4, speed = 0.6, lifetime = 9, spread = 180, transparency = 0.93 })
	cloud(V(70, 26, 130), V(0, 14, 0), { color = rgb(226, 214, 190), size = 0.16, rate = 14, speed = 0.4, lifetime = 9, spread = 180, transparency = 0.45, lightEmission = 0.4 })
	folder.Parent = parent
end

------------------------------------------------------------------------
function LobbyBuilder.Build()
	local rand = Build.Random(4042)
	local folder = Instance.new("Folder")
	folder.Name = "Lobby"
	Mood.Apply("Lobby")
	local ground = Workspace:FindFirstChild("Ground")
	if ground then
		ground.Size = V(2000, 4, 2000)
		ground.CFrame = CFrame.new(0, -2.2, 0)
		ground.Color = rgb(52, 54, 54)
		ground.Material = M.Asphalt
	end
	Build.Safe("street", buildStreet, folder, rand)
	local pads = {}
	for i, z in L.PadZ do
		pads[i * 2 - 1] = buildPad(folder, rand, i * 2 - 1, V(-L.PadX, 0, z))
		pads[i * 2] = buildPad(folder, rand, i * 2, V(L.PadX, 0, z))
	end
	Build.Safe("houses", buildHouses, folder, rand)
	Build.Safe("leftovers", buildLeftovers, folder, rand)
	local rows = {}
	Build.Safe("board", function()
		rows = buildBoard(folder)
	end)
	Build.Safe("giant", buildGiant, folder, rand)
	Build.Safe("air", buildAir, folder)
	Build.Safe("skyline", Ruins.Skyline, folder, rand, V(0, 0, -60), 230, 330, 20)

	-- invisible fence
	local function wall(size: Vector3, cf: CFrame)
		Build.Box(folder, size, cf, BONE, M.SmoothPlastic, { Transparency = 1, CanQuery = false, CastShadow = false, Name = "Boundary" })
	end
	local mid, len = (L.StreetZ0 + L.StreetZ1) / 2, L.StreetZ1 - L.StreetZ0
	for _, s in { -1, 1 } do
		wall(V(1, 60, len + 4), CFrame.new(s * (L.WallX - 0.4), 30, mid))
		wall(V(L.WallX * 2 + 4, 60, 1), CFrame.new(0, 30, if s > 0 then L.StreetZ1 + 1 else L.StreetZ0 - 1))
	end

	local spawn = Workspace:FindFirstChild("SpawnLocation")
	if not spawn then
		spawn = Instance.new("SpawnLocation")
		spawn.Name = "SpawnLocation"
	end
	spawn.Anchored = true
	spawn.Neutral = true
	spawn.Duration = 0
	spawn.Size = V(12, 1, 8)
	spawn.CFrame = CFrame.new(L.Spawn) -- faces -Z: straight down the street
	spawn.Transparency = 1
	spawn.CanCollide = false
	spawn.CanQuery = false
	spawn.Parent = Workspace

	folder.Parent = Workspace
	return { folder = folder, pads = pads, rows = rows }
end

return LobbyBuilder
