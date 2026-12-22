--!nonstrict
-- Builds the lobby: a raised metal plaza in a dead neon city. Six square party pads are sunk into
-- the floor on both sides of the runway, the gear workshop closes the far end and the repaired
-- giant stands behind it. The spawn looks straight down the runway.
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
local VERTICAL = CFrame.Angles(0, 0, rad(90))

local DECK = rgb(86, 90, 106)
local DECK_LIGHT = rgb(112, 117, 134)
local FRAME = rgb(48, 52, 64)
local TRIM = rgb(70, 76, 92)
local YELLOW = rgb(255, 196, 40)
local CYAN = rgb(60, 225, 255)
local PINK = rgb(255, 70, 170)
local AMBER = rgb(255, 186, 70)
local WHITE = rgb(236, 242, 255)
local INK = rgb(12, 15, 24)

local TITLE = Enum.Font.Michroma
local BOLD = Enum.Font.GothamBlack
local MEDIUM = Enum.Font.GothamBold

------------------------------------------------------------------------
-- Screens (SurfaceGui helpers)
------------------------------------------------------------------------
local function canvas(part: BasePart, face: Enum.NormalId, density: number?)
	local g = Instance.new("SurfaceGui")
	g.Face = face
	g.LightInfluence = 0
	g.Brightness = 1.6
	g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	g.PixelsPerStud = density or 30
	g.Parent = part
	return g
end

local function gui(class: string, parent: Instance, props)
	local o = Instance.new(class)
	for k, v in props do
		o[k] = v
	end
	o.Parent = parent
	return o
end

local function label(parent: Instance, text: string, x: number, y: number, w: number, h: number, color: Color3, font: Enum.Font?, align: Enum.TextXAlignment?)
	return gui("TextLabel", parent, {
		BackgroundTransparency = 1,
		Position = UDim2.fromScale(x, y),
		Size = UDim2.fromScale(w, h),
		Font = font or BOLD,
		TextScaled = true,
		TextColor3 = color,
		Text = text,
		TextXAlignment = align or Enum.TextXAlignment.Center,
	})
end

-- A framed screen standing on two legs. cf = centre of the screen, front = -Z.
local function screen(parent: Instance, cf: CFrame, w: number, h: number, accent: Color3, legs: boolean?)
	local p = Build.Box(parent, V(w, h, 0.5), cf, INK, M.SmoothPlastic, { Name = "Screen" })
	Build.Box(parent, V(w + 1, h + 1, 0.6), cf * CFrame.new(0, 0, 0.35), FRAME, M.Metal)
	for _, s in { -1, 1 } do
		Build.Decor(parent, V(w + 0.5, 0.25, 0.5), cf * CFrame.new(0, s * (h / 2 + 0.2), -0.1), accent, M.Neon)
		Build.Decor(parent, V(0.25, h + 0.6, 0.5), cf * CFrame.new(s * (w / 2 + 0.2), 0, -0.1), accent, M.Neon)
	end
	if legs then
		local down = cf.Position.Y - h / 2 - L.DeckY
		for _, s in { -1, 1 } do
			local at = cf * CFrame.new(s * (w / 2 - 1), -h / 2 - down / 2, 0.6)
			Build.Box(parent, V(0.8, down, 0.8), at, FRAME, M.Metal)
			Build.Box(parent, V(2, 0.4, 2), at * CFrame.new(0, -down / 2 + 0.2, 0), TRIM, M.Metal)
		end
	end
	return p
end

------------------------------------------------------------------------
-- Party pads
------------------------------------------------------------------------
-- Soft curtain of light around a pad: 4 vertical beams that fade out upwards.
local function curtain(glow: BasePart, half: number, color: Color3)
	local beams = {}
	for _, d in { V(1, 0, 0), V(-1, 0, 0), V(0, 0, 1), V(0, 0, -1) } do
		local a0 = Instance.new("Attachment")
		a0.Position = d * half
		a0.Axis = V(0, 1, 0)
		a0.SecondaryAxis = d
		a0.Parent = glow
		local a1 = Instance.new("Attachment")
		a1.Position = d * half + V(0, 9, 0)
		a1.Axis = V(0, 1, 0)
		a1.SecondaryAxis = d
		a1.Parent = glow
		local b = Instance.new("Beam")
		b.Attachment0 = a0
		b.Attachment1 = a1
		b.Width0 = half * 2
		b.Width1 = half * 2
		b.CurveSize0 = 0
		b.CurveSize1 = 0
		b.Segments = 1
		b.FaceCamera = false
		b.LightEmission = 1
		b.LightInfluence = 0
		b.Color = ColorSequence.new(color)
		b.Transparency = NumberSequence.new(0.45, 1)
		b.Parent = glow
		table.insert(beams, b)
	end
	return beams
end

local function buildPad(parent: Instance, id: number, pos: Vector3)
	local model = Instance.new("Model")
	model.Name = "Pad" .. id
	local half = L.PadHalf
	local side = math.sign(pos.X)
	local at = CFrame.new(pos)
	Build.Box(model, V(half * 2, 0.4, half * 2), at * CFrame.new(0, 0.2, 0), rgb(34, 37, 48), M.DiamondPlate)
	local glow = Build.Box(model, V(half * 2 - 2.6, 0.12, half * 2 - 2.6), at * CFrame.new(0, 0.46, 0), CYAN, M.Neon, {
		Transparency = 0.55,
		CanCollide = false,
		CanQuery = false,
		CastShadow = false,
		Name = "Glow",
	})
	Build.Light(glow, CYAN, 20, 1.6)
	local lines = {}
	-- frame around the hole: it sits a little above the deck, with a neon line on top
	for _, d in { { 1, 0 }, { -1, 0 }, { 0, 1 }, { 0, -1 } } do
		local alongX = d[1] == 0
		local center = at * CFrame.new(d[1] * half, 0, d[2] * half)
		local size = if alongX then V(half * 2 + 1.6, 1.24, 1.6) else V(1.6, 1.24, half * 2 - 1.6)
		Build.Box(model, size, center * CFrame.new(0, 0.62, 0), TRIM, M.Metal)
		local thin = if alongX then V(half * 2 + 0.4, 0.1, 0.35) else V(0.35, 0.1, half * 2 + 0.4)
		table.insert(lines, Build.Decor(model, thin, center * CFrame.new(0, 1.26, 0), CYAN, M.Neon))
		-- inner square on the floor
		local inner = half - 2.6
		local floorLine = if alongX then V(inner * 2, 0.06, 0.3) else V(0.3, 0.06, inner * 2)
		table.insert(lines, Build.Decor(model, floorLine, at * CFrame.new(d[1] * inner, 0.55, d[2] * inner), CYAN, M.Neon))
	end
	-- corner posts with lamps
	for _, sx in { -1, 1 } do
		for _, sz in { -1, 1 } do
			local c = at * CFrame.new(sx * half, 0, sz * half)
			Build.Box(model, V(2, 2.6, 2), c * CFrame.new(0, 1.3, 0), FRAME, M.Metal)
			Build.Box(model, V(2.1, 0.4, 2.1), c * CFrame.new(0, 1.9, 0), YELLOW, M.Metal)
			Build.Box(model, V(1, 2, 1), c * CFrame.new(0, 3.6, 0), TRIM, M.Metal)
			table.insert(lines, Build.Decor(model, V(1.2, 0.5, 1.2), c * CFrame.new(0, 4.8, 0), CYAN, M.Neon))
		end
	end
	-- big number on the floor
	local floorGui = canvas(glow, Enum.NormalId.Top, 16)
	local number = label(floorGui, tostring(id), 0.2, 0.16, 0.6, 0.68, WHITE, TITLE)
	number.TextTransparency = 0.25
	number.Rotation = if side > 0 then 90 else -90

	-- holo screen on the outer side, turned to the runway and the spawn
	local screenPos = pos + V(side * (half + 3.6), 8.4, -1.5)
	local face = CFrame.lookAt(screenPos, V(-side * 2, 6.4, pos.Z + 22))
	Build.Box(model, V(1.4, 6, 1.4), CFrame.new(screenPos + V(side * 1, -5, 0)), FRAME, M.Metal)
	Build.Box(model, V(3.4, 0.6, 3.4), CFrame.new(screenPos + V(side * 1, -7.3, 0)), TRIM, M.Metal)
	local panel = Build.Box(model, V(14, 7.4, 0.4), face, INK, M.SmoothPlastic, { Name = "Screen" })
	Build.Box(model, V(14.8, 8.2, 0.5), face * CFrame.new(0, 0, 0.32), FRAME, M.Metal)
	table.insert(lines, Build.Decor(model, V(14.4, 0.22, 0.44), face * CFrame.new(0, 3.85, -0.05), CYAN, M.Neon))
	table.insert(lines, Build.Decor(model, V(14.4, 0.22, 0.44), face * CFrame.new(0, -3.85, -0.05), CYAN, M.Neon))
	local g = canvas(panel, Enum.NormalId.Front, 32)
	local title = label(g, "PARTY " .. id, 0.04, 0.05, 0.5, 0.15, CYAN, TITLE, Enum.TextXAlignment.Left)
	local tier = label(g, "", 0.56, 0.06, 0.4, 0.13, AMBER, BOLD, Enum.TextXAlignment.Right)
	local status = label(g, "STEP IN", 0.04, 0.25, 0.92, 0.27, WHITE, BOLD)
	local detail = label(g, "to create a party", 0.08, 0.53, 0.84, 0.12, rgb(170, 184, 208), MEDIUM)
	local slots = {}
	for i = 1, 4 do
		local slot = gui("ImageLabel", g, {
			AnchorPoint = Vector2.new(0.5, 0.5),
			Position = UDim2.fromScale(0.5 + (i - 2.5) * 0.15, 0.82),
			Size = UDim2.fromScale(0.11, 0.2),
			BackgroundColor3 = rgb(34, 40, 56),
			Image = "",
		})
		gui("UICorner", slot, { CornerRadius = UDim.new(0.5, 0) })
		gui("UIStroke", slot, { Color = CYAN, Thickness = 3, Transparency = 0.35 })
		gui("UIAspectRatioConstraint", slot, { AspectRatio = 1 })
		slots[i] = slot
	end

	model.Parent = parent
	return {
		id = id,
		model = model,
		position = pos,
		glow = glow,
		lines = lines,
		curtain = curtain(glow, half - 1.3, CYAN),
		light = glow:FindFirstChildOfClass("PointLight"),
		gui = { title = title, tier = tier, status = status, detail = detail, slots = slots },
	}
end

------------------------------------------------------------------------
-- The deck
------------------------------------------------------------------------
local function buildDeck(parent: Instance)
	local folder = Instance.new("Folder")
	folder.Name = "Deck"
	local y = L.DeckY - 0.5
	local z0, z1 = L.DeckZ0, L.DeckZ1
	local mid, len = (z0 + z1) / 2, z1 - z0
	local half = L.PadHalf
	Build.Box(folder, V(32, 1, len), CFrame.new(0, y, mid), DECK_LIGHT, M.Concrete)
	for _, s in { -1, 1 } do
		Build.Box(folder, V(L.DeckX - 32, 1, len), CFrame.new(s * (L.DeckX + 32) / 2, y, mid), DECK, M.Concrete)
		-- the column with the holes for the pads
		local edges = { z1 }
		for _, z in L.PadZ do
			table.insert(edges, z + half)
			table.insert(edges, z - half)
		end
		table.insert(edges, z0)
		for i = 1, #edges, 2 do
			local a, b = edges[i], edges[i + 1]
			if a - b > 0.1 then
				Build.Box(folder, V(16, 1, a - b), CFrame.new(s * L.PadX, y, (a + b) / 2), DECK, M.Concrete)
			end
		end
		-- rim with a light strip, open in the middle of each side
		Build.Box(folder, V(1.2, 1.8, len), CFrame.new(s * (L.DeckX + 0.4), 0.9, mid), TRIM, M.Metal)
		Build.Decor(folder, V(0.3, 0.3, len - 2), CFrame.new(s * (L.DeckX + 1), 1.2, mid), if s > 0 then PINK else CYAN, M.Neon)
		-- glass railings
		for z = z0 + 8, z1 - 8, 16 do
			Build.Box(folder, V(0.3, 2.6, 13), CFrame.new(s * (L.DeckX + 0.3), 3.1, z), rgb(150, 214, 255), M.Glass, { Transparency = 0.68, CastShadow = false })
			Build.Box(folder, V(0.7, 0.35, 13.4), CFrame.new(s * (L.DeckX + 0.3), 4.5, z), TRIM, M.Metal)
			Build.Box(folder, V(0.9, 3.8, 0.9), CFrame.new(s * (L.DeckX + 0.3), 2.9, z + 8), FRAME, M.Metal)
		end
	end
	Build.Box(folder, V(L.DeckX * 2 + 2, 1.8, 1.2), CFrame.new(0, 0.9, z1 + 0.4), TRIM, M.Metal)
	-- seams between the plates
	for z = z0 + 8, z1 - 4, 12 do
		Build.Decor(folder, V(31.6, 0.05, 0.22), CFrame.new(0, L.DeckY + 0.01, z), rgb(66, 70, 84), M.SmoothPlastic)
		for _, s in { -1, 1 } do
			Build.Decor(folder, V(L.DeckX - 32.4, 0.05, 0.22), CFrame.new(s * (L.DeckX + 32) / 2, L.DeckY + 0.01, z), rgb(58, 62, 76), M.SmoothPlastic)
		end
	end
	-- the runway: two light lines and arrows that lead from the spawn past the pads
	for _, s in { -1, 1 } do
		Build.Decor(folder, V(0.35, 0.07, len - 26), CFrame.new(s * 11, L.DeckY + 0.02, mid - 6), CYAN, M.Neon, { Transparency = 0.15 })
		Build.Decor(folder, V(1.2, 0.06, len - 26), CFrame.new(s * 12.4, L.DeckY + 0.01, mid - 6), rgb(66, 70, 84), M.SmoothPlastic)
		for _, z in L.PadZ do
			-- short bridges of light to every pad
			for k = 0, 1 do
				Build.Decor(folder, V(2.6, 0.07, 0.35), CFrame.new(s * (12.9 + k * 1.6), L.DeckY + 0.03, z), CYAN, M.Neon, { Transparency = 0.15 })
			end
		end
	end
	for i, z in { 46, 38, 18, 10, -8, -16, -34 } do
		for _, s in { -1, 1 } do
			local a = Build.Decor(folder, V(0.8, 0.07, 4.4), CFrame.new(s * 1.35, L.DeckY + 0.02, z) * CFrame.Angles(0, rad(s * 40), 0), if i % 2 == 0 then CYAN else WHITE, M.Neon, { Transparency = 0.2 })
			a:AddTag("Blink")
		end
	end
	folder.Parent = parent
end

------------------------------------------------------------------------
-- Spawn platform and the boards next to it
------------------------------------------------------------------------
local function buildSpawn(parent: Instance)
	local folder = Instance.new("Folder")
	folder.Name = "Spawn"
	local p = V(0, L.DeckY, L.Spawn.Z)
	Build.Cyl(folder, 0.3, 26, CFrame.new(p + V(0, 0.05, 0)) * VERTICAL, FRAME, M.Metal)
	Build.Cyl(folder, 0.32, 23.6, CFrame.new(p + V(0, 0.06, 0)) * VERTICAL, CYAN, M.Neon, { Transparency = 0.35 })
	Build.Cyl(folder, 0.36, 22.6, CFrame.new(p + V(0, 0.06, 0)) * VERTICAL, DECK_LIGHT, M.Metal)
	Build.Cyl(folder, 0.4, 7, CFrame.new(p + V(0, 0.06, 0)) * VERTICAL, CYAN, M.Neon, { Transparency = 0.5 })
	for i = 0, 5 do
		local a = i / 6 * math.pi * 2
		Build.Decor(folder, V(0.5, 0.08, 5), CFrame.new(p + V(math.sin(a) * 7.4, 0.25, math.cos(a) * 7.4)) * CFrame.Angles(0, a, 0), TRIM, M.Metal)
	end
	-- gate behind the spawn
	local z = L.DeckZ1 - 1.5
	for _, s in { -1, 1 } do
		Build.Box(folder, V(3, 21, 3), CFrame.new(s * 15, 11, z), FRAME, M.Metal)
		Build.Box(folder, V(4.4, 1.6, 4.4), CFrame.new(s * 15, 1.8, z), TRIM, M.Metal)
		Build.Decor(folder, V(0.4, 18, 0.5), CFrame.new(s * 13.4, 11, z - 1.2), CYAN, M.Neon)
		for y = 6, 18, 6 do
			Build.Box(folder, V(3.3, 0.6, 3.3), CFrame.new(s * 15, y, z), YELLOW, M.Metal)
		end
		Build.Box(folder, V(7, 1.2, 2), CFrame.new(s * 11.6, 17.2, z + 0.4) * CFrame.Angles(0, 0, rad(s * 40)), FRAME, M.Metal)
	end
	local sign = Build.Box(folder, V(26, 5.4, 1), CFrame.new(0, 21.6, z), INK, M.Metal)
	Build.Decor(folder, V(26.6, 0.3, 1.1), CFrame.new(0, 24.4, z), PINK, M.Neon)
	Build.Decor(folder, V(26.6, 0.3, 1.1), CFrame.new(0, 18.8, z), CYAN, M.Neon)
	Build.Sign(sign, Enum.NormalId.Front, "CLEAN THE GIANT ROBOT", WHITE, nil, TITLE)
	Build.Sign(sign, Enum.NormalId.Back, "CLEAN THE GIANT ROBOT", WHITE, nil, TITLE)

	-- how to play: four big steps
	local steps = {
		{ "1", "STEP ON A PAD", "alone or with friends" },
		{ "2", "RUN!", "the Hunter is behind you" },
		{ "3", "CLEAN & REPAIR", "8 zones of the giant" },
		{ "4", "FIGHT THE HUNTER", "your giant wakes up" },
	}
	local cf = CFrame.lookAt(V(-24, 9, 58), V(-4, 7, 58 - 26))
	local board = screen(folder, cf, 15, 10, CYAN, true)
	local g = canvas(board, Enum.NormalId.Front, 32)
	label(g, "HOW TO PLAY", 0.05, 0.03, 0.9, 0.13, CYAN, TITLE)
	for i, s in steps do
		local y = 0.2 + (i - 1) * 0.195
		local dot = gui("Frame", g, { Position = UDim2.fromScale(0.05, y), Size = UDim2.fromScale(0.1, 0.16), BackgroundColor3 = if i == 4 then PINK else CYAN })
		gui("UICorner", dot, { CornerRadius = UDim.new(0.3, 0) })
		label(dot, s[1], 0, 0.1, 1, 0.8, INK, BOLD)
		label(g, s[2], 0.19, y, 0.77, 0.095, WHITE, BOLD, Enum.TextXAlignment.Left)
		label(g, s[3], 0.19, y + 0.092, 0.77, 0.07, rgb(150, 166, 194), MEDIUM, Enum.TextXAlignment.Left)
	end
	folder.Parent = parent
end

------------------------------------------------------------------------
-- The gear workshop at the end of the runway
------------------------------------------------------------------------
local function gearWheel(parent: Instance, cf: CFrame, d: number, color: Color3, speed: number)
	local m = Instance.new("Model")
	m.Name = "GearWheel"
	local hub = Build.Cyl(m, 0.8, d * 0.72, cf * CFrame.Angles(0, rad(90), 0), color, M.Metal, { CanCollide = false })
	m.PrimaryPart = hub
	Build.Cyl(m, 0.9, d * 0.3, cf * CFrame.Angles(0, rad(90), 0), FRAME, M.Metal, { CanCollide = false })
	for i = 0, 7 do
		Build.Decor(m, V(d * 0.15, d * 0.2, 0.7), cf * CFrame.Angles(0, 0, i / 8 * math.pi * 2) * CFrame.new(0, d * 0.42, 0), color, M.Metal)
	end
	m:SetAttribute("Speed", speed)
	m:AddTag("SpinZ")
	m.Parent = parent
	return m
end

local function buildWorkshop(parent: Instance)
	local folder = Instance.new("Folder")
	folder.Name = "Workshop"
	local base = CFrame.new(0, L.DeckY, L.WorkshopZ)
	local function box(size, x, y, z, color, material, extra)
		return Build.Box(folder, size, base * CFrame.new(x, y, z), color, material, extra)
	end
	box(V(42, 0.6, 22), 0, 0.3, 0, rgb(60, 64, 78), M.DiamondPlate)
	box(V(42, 16, 1.2), 0, 8.4, -10.4, rgb(78, 84, 102), M.Metal)
	for _, s in { -1, 1 } do
		box(V(1.2, 16, 20), s * 20.4, 8.4, -1, rgb(78, 84, 102), M.Metal)
		box(V(3, 17, 3), s * 20, 8.8, 9.6, FRAME, M.Metal)
		box(V(3.3, 0.8, 3.3), s * 20, 5, 9.6, YELLOW, M.Metal)
		box(V(3.3, 0.8, 3.3), s * 20, 12, 9.6, YELLOW, M.Metal)
		Build.Decor(folder, V(0.3, 13, 0.4), base * CFrame.new(s * 18.3, 8, 10.4), AMBER, M.Neon)
	end
	-- roof with vents and a wide neon sign
	box(V(46, 1.4, 25), 0, 17, 0.6, FRAME, M.Metal)
	box(V(12, 3, 8), -10, 19, -4, TRIM, M.Metal)
	box(V(6, 4, 6), 12, 19.4, -5, TRIM, M.Metal)
	Build.Pillar(folder, 7, 2.2, (base * CFrame.new(16, 17.5, -7)).Position, rgb(110, 74, 54), M.CorrodedMetal)
	Build.Emitter(box(V(1, 1, 1), 16, 25, -7, FRAME, M.SmoothPlastic, { Transparency = 1, CanCollide = false }), {
		texture = "smoke",
		color = rgb(150, 150, 165),
		size = NumberSequence.new(1.5, 7),
		rate = 4,
		speed = 5,
		lifetime = 4,
		spread = 10,
		transparency = 0.65,
	})
	local sign = box(V(34, 5.6, 1), 0, 20.6, 12.6, INK, M.Metal)
	Build.Decor(folder, V(34.8, 0.35, 1.1), base * CFrame.new(0, 23.5, 12.6), AMBER, M.Neon)
	Build.Decor(folder, V(34.8, 0.35, 1.1), base * CFrame.new(0, 17.7, 12.6), AMBER, M.Neon)
	Build.Sign(sign, Enum.NormalId.Back, "GEAR WORKSHOP", AMBER, nil, TITLE)
	gearWheel(folder, base * CFrame.new(-20.5, 20.8, 12.8), 8, YELLOW, 24)
	gearWheel(folder, base * CFrame.new(20.5, 20.8, 12.8), 8, YELLOW, -24)
	-- inside: workbench, tool wall, a crane with a robot arm on it
	local bench = box(V(22, 3.4, 4), 0, 2.3, 3.4, rgb(120, 84, 56), M.WoodPlanks, { Name = "Bench" })
	box(V(23, 0.5, 5), 0, 4.2, 3.4, rgb(168, 174, 190), M.Metal)
	box(V(3.4, 1.8, 2.4), -8, 5.3, 3.2, rgb(196, 60, 50), M.Metal)
	box(V(2.6, 0.5, 2), -3.4, 4.7, 3.6, YELLOW, M.Metal)
	Build.Ball(folder, 1.8, (base * CFrame.new(1, 5.3, 3.2)).Position, CYAN, M.Neon)
	box(V(1, 2.6, 1), 7.4, 5.6, 3, rgb(90, 200, 120), M.SmoothPlastic)
	box(V(2, 0.6, 2.6), 4.6, 4.7, 3.8, FRAME, M.Metal)
	box(V(30, 9, 0.5), 0, 9.4, -9.6, rgb(52, 57, 72), M.Metal)
	for i = 0, 7 do
		local x = -12.6 + i * 3.6
		local c = ({ YELLOW, CYAN, rgb(230, 90, 70), WHITE })[i % 4 + 1]
		Build.Decor(folder, V(0.5, 4 - i % 3 * 0.7, 0.4), base * CFrame.new(x, 10, -9.2) * CFrame.Angles(0, 0, rad(i % 2 * 12 - 6)), rgb(180, 186, 200), M.Metal)
		Build.Decor(folder, V(1.4, 0.9, 0.5), base * CFrame.new(x, 12.2 - i % 3 * 0.4, -9.2), c, M.Metal)
	end
	gearWheel(folder, base * CFrame.new(-15.4, 8, -8.9), 5, rgb(214, 160, 60), 40)
	gearWheel(folder, base * CFrame.new(-11.4, 5.4, -8.9), 3.4, rgb(180, 186, 200), -58)
	box(V(1, 1, 18), 12, 15.6, -1, YELLOW, M.Metal)
	box(V(0.3, 6, 0.3), 12, 12, 0, rgb(30, 30, 36), M.Metal)
	box(V(4, 6, 4), 12, 6.4, 0, rgb(228, 232, 238), M.Metal)
	box(V(4.3, 1.2, 4.3), 12, 5, 0, YELLOW, M.Metal)
	Build.Ball(folder, 3.4, (base * CFrame.new(12, 2.6, 0)).Position, FRAME, M.Metal)
	for i = 0, 2 do
		box(V(4, 3.4, 4), -15 + i * 4.4, 2.3, -6, if i % 2 == 0 then rgb(170, 122, 70) else rgb(70, 110, 150), M.WoodPlanks)
	end
	local lamp = box(V(16, 0.4, 1.4), 0, 15.9, 2, rgb(255, 226, 170), M.Neon, { CanCollide = false })
	Build.Light(lamp, rgb(255, 210, 150), 34, 2.2)
	local prompt = Instance.new("ProximityPrompt")
	prompt.ActionText = "Upgrades"
	prompt.ObjectText = "Gear Workshop"
	prompt.KeyboardKeyCode = Enum.KeyCode.F
	prompt.HoldDuration = 0
	prompt.MaxActivationDistance = 13
	prompt.RequiresLineOfSight = false
	prompt.Parent = bench
	folder.Parent = parent
	return prompt
end

------------------------------------------------------------------------
-- Side stands: store, daily reward, goals, leaderboard
------------------------------------------------------------------------
local function stand(parent: Instance, pos: Vector3, faceX: number, color: Color3, title: string, action: string)
	local m = Instance.new("Model")
	m.Name = title
	local cf = CFrame.lookAt(pos, pos + V(faceX, 0, 0))
	Build.Box(m, V(13, 0.6, 9), cf * CFrame.new(0, 0.3, 0), FRAME, M.DiamondPlate)
	Build.Decor(m, V(13.2, 0.2, 9.2), cf * CFrame.new(0, 0.34, 0), color, M.Neon)
	Build.Box(m, V(12, 12, 1), cf * CFrame.new(0, 6.4, 3.8), rgb(66, 71, 88), M.Metal)
	for _, s in { -1, 1 } do
		Build.Box(m, V(1.2, 12, 6), cf * CFrame.new(s * 6, 6.4, 1), FRAME, M.Metal)
		Build.Decor(m, V(0.3, 11, 0.3), cf * CFrame.new(s * 5.4, 6.4, -2), color, M.Neon)
	end
	Build.Box(m, V(14, 1, 9), cf * CFrame.new(0, 12.8, 0.4) * CFrame.Angles(rad(6), 0, 0), color:Lerp(Color3.new(0, 0, 0), 0.35), M.Metal)
	local sign = Build.Box(m, V(12.6, 2.8, 0.6), cf * CFrame.new(0, 14.4, -3.6), INK, M.Metal)
	Build.Decor(m, V(13, 0.25, 0.7), cf * CFrame.new(0, 15.9, -3.6), color, M.Neon)
	Build.Sign(sign, Enum.NormalId.Front, title, color, nil, TITLE)
	local counter = Build.Box(m, V(10, 3, 2), cf * CFrame.new(0, 2.1, -1.8), rgb(58, 63, 80), M.Metal, { Name = "Counter" })
	Build.Box(m, V(10.6, 0.4, 2.6), cf * CFrame.new(0, 3.8, -1.8), rgb(176, 184, 202), M.Metal)
	local lamp = Build.Decor(m, V(8, 0.3, 0.8), cf * CFrame.new(0, 11.9, -0.6), color:Lerp(Color3.new(1, 1, 1), 0.5), M.Neon)
	Build.Light(lamp, color, 18, 1.6)
	local prompt = Instance.new("ProximityPrompt")
	prompt.ActionText = action
	prompt.ObjectText = title
	prompt.KeyboardKeyCode = Enum.KeyCode.F
	prompt.HoldDuration = 0
	prompt.MaxActivationDistance = 11
	prompt.RequiresLineOfSight = false
	prompt.Parent = counter
	m.Parent = parent
	return m, cf, prompt
end

local function buildStands(parent: Instance)
	local out = {}
	local x = L.DeckX - 6
	-- STORE: floating gem and boxes
	local m, cf, prompt = stand(parent, V(-x, L.DeckY, 41), 1, PINK, "STORE", "Open")
	for i = -1, 1 do
		Build.Box(m, V(2, 2, 2), cf * CFrame.new(i * 3.2, 5, -1.6) * CFrame.Angles(0, rad(i * 18), 0), ({ rgb(255, 196, 60), rgb(120, 90, 255), rgb(60, 210, 160) })[i + 2], M.SmoothPlastic, { CanCollide = false })
		Build.Decor(m, V(2.1, 0.4, 2.1), cf * CFrame.new(i * 3.2, 5, -1.6) * CFrame.Angles(0, rad(i * 18), 0), WHITE, M.SmoothPlastic)
	end
	gearWheel(m, cf * CFrame.new(0, 8.8, 2.6), 4.4, YELLOW, 30)
	out.Store = prompt
	-- DAILY: a capsule with a gift
	m, cf, prompt = stand(parent, V(-x, L.DeckY, 14), 1, AMBER, "DAILY GIFT", "Claim")
	local gift = Build.Box(m, V(3, 3, 3), cf * CFrame.new(0, 6.2, -1.4), rgb(230, 66, 84), M.SmoothPlastic, { CanCollide = false })
	gift:AddTag("Bob")
	Build.Cyl(m, 5, 5, cf * CFrame.new(0, 6.4, -1.4) * VERTICAL, rgb(170, 230, 255), M.Glass, { Transparency = 0.75, CanCollide = false, CastShadow = false })
	Build.Emitter(gift, { texture = "sparkles", color = rgb(255, 220, 120), size = 0.5, rate = 8, speed = 2, lifetime = 1.2, spread = 180, lightEmission = 1 })
	out.Daily = prompt
	-- GOALS: trophies
	m, cf, prompt = stand(parent, V(x, L.DeckY, 14), -1, rgb(120, 255, 170), "GOALS", "Rewards")
	for i = -1, 1 do
		local c = ({ rgb(206, 140, 84), rgb(255, 206, 70), rgb(204, 214, 230) })[i + 2]
		local h = if i == 0 then 0.8 else 0
		Build.Box(m, V(1.4, 0.8 + h, 1.4), cf * CFrame.new(i * 3, 4.4 + h / 2, -1.6), FRAME, M.Metal)
		Build.Cyl(m, 1.6, 1.8, cf * CFrame.new(i * 3, 5.9 + h, -1.6) * VERTICAL, c, M.Metal, { CanCollide = false })
		Build.Ball(m, 1, (cf * CFrame.new(i * 3, 7.2 + h, -1.6)).Position, c, M.Metal, { CanCollide = false })
	end
	out.Goals = prompt

	-- leaderboard: a tall screen, the server fills the rows
	local at = V(L.DeckX - 3.2, 10.4, 41)
	local board = screen(parent, CFrame.lookAt(at, V(0, 7, 50)), 15, 15, AMBER, true)
	local g = canvas(board, Enum.NormalId.Front, 28)
	label(g, "TOP CLEANERS", 0.05, 0.025, 0.9, 0.09, AMBER, TITLE)
	label(g, "wins against the Hunter", 0.1, 0.115, 0.8, 0.05, rgb(150, 166, 194), MEDIUM)
	local rows = {}
	for i = 1, 10 do
		local y = 0.185 + (i - 1) * 0.08
		local row = gui("Frame", g, { Position = UDim2.fromScale(0.05, y), Size = UDim2.fromScale(0.9, 0.07), BackgroundColor3 = if i % 2 == 0 then rgb(24, 29, 42) else rgb(31, 37, 54), BorderSizePixel = 0 })
		local place = if i == 1 then YELLOW elseif i == 2 then rgb(206, 216, 232) elseif i == 3 then rgb(214, 146, 88) else rgb(120, 134, 160)
		label(row, tostring(i), 0.02, 0.12, 0.1, 0.76, place, BOLD)
		rows[i] = {
			name = label(row, "-", 0.15, 0.14, 0.6, 0.72, WHITE, MEDIUM, Enum.TextXAlignment.Left),
			wins = label(row, "", 0.76, 0.14, 0.21, 0.72, place, BOLD, Enum.TextXAlignment.Right),
		}
	end
	out.rows = rows
	return out
end

------------------------------------------------------------------------
-- Life around: lamps, plants, benches, vending machines, the monorail and flying cars
------------------------------------------------------------------------
local function planter(parent: Instance, rand, pos: Vector3, long: number)
	Build.Box(parent, V(4, 1.8, long), CFrame.new(pos + V(0, 0.9, 0)), rgb(58, 62, 78), M.Metal)
	Build.Decor(parent, V(4.2, 0.25, long + 0.2), CFrame.new(pos + V(0, 1.7, 0)), CYAN, M.Neon, { Transparency = 0.3 })
	Build.Box(parent, V(3.4, 0.4, long - 0.6), CFrame.new(pos + V(0, 1.8, 0)), rgb(70, 52, 40), M.Ground, { CanCollide = false })
	local n = math.floor(long / 3)
	for i = 1, n do
		local z = -long / 2 + (i - 0.5) * long / n
		local green = rgb(math.floor(rand(60, 100)), math.floor(rand(130, 170)), math.floor(rand(70, 110)))
		Build.Ball(parent, rand(2, 3), pos + V(rand(-0.4, 0.4), 2.7, z), green, M.LeafyGrass, { CanCollide = false })
		if rand() < 0.6 then
			Build.Ball(parent, 0.7, pos + V(rand(-1, 1), 4, z + rand(-0.6, 0.6)), ({ PINK, YELLOW, WHITE, CYAN })[math.floor(rand(1, 4.99))], M.Neon, { CanCollide = false, CastShadow = false })
		end
	end
end

local function lampPost(parent: Instance, pos: Vector3, dir: number, color: Color3)
	Build.Box(parent, V(1.8, 1, 1.8), CFrame.new(pos + V(0, 0.5, 0)), TRIM, M.Metal)
	Build.Box(parent, V(0.7, 13, 0.7), CFrame.new(pos + V(0, 7, 0)), FRAME, M.Metal)
	Build.Box(parent, V(5, 0.6, 0.8), CFrame.new(pos + V(dir * 2, 13.6, 0)), FRAME, M.Metal)
	local tube = Build.Decor(parent, V(3.6, 0.3, 0.6), CFrame.new(pos + V(dir * 2.6, 13.2, 0)), color, M.Neon)
	Build.Light(tube, color, 24, 1.7)
end

local function vending(parent: Instance, cf: CFrame, color: Color3, name: string)
	Build.Box(parent, V(4, 7.4, 3), cf * CFrame.new(0, 3.7, 0), color:Lerp(Color3.new(0, 0, 0), 0.45), M.Metal)
	local glass = Build.Box(parent, V(2.6, 4.4, 0.3), cf * CFrame.new(-0.4, 4.4, -1.5), rgb(24, 30, 44), M.Glass, { Transparency = 0.2 })
	for r = 0, 2 do
		for c = 0, 2 do
			Build.Decor(parent, V(0.45, 0.8, 0.3), cf * CFrame.new(-1.2 + c * 0.8, 3 + r * 1.35, -1.6), ({ PINK, CYAN, YELLOW })[(r + c) % 3 + 1], M.Neon)
		end
	end
	Build.Sign(Build.Box(parent, V(3.8, 1, 0.3), cf * CFrame.new(0, 7.2, -1.5), color, M.Neon, { CanCollide = false }), Enum.NormalId.Front, name, INK, nil, BOLD)
	return glass
end

local function buildLife(parent: Instance, rand)
	local folder = Instance.new("Folder")
	folder.Name = "Life"
	for i, z in { 52, 40, -11, -37 } do
		for _, s in { -1, 1 } do
			if i == 2 then
				continue
			end
			lampPost(folder, V(s * 34.4, L.DeckY, z), -s, if (i + s) % 2 == 0 then rgb(255, 206, 150) else rgb(150, 220, 255))
		end
	end
	for _, s in { -1, 1 } do
		planter(folder, rand, V(s * (L.DeckX - 3), L.DeckY, 28), 9)
		planter(folder, rand, V(s * (L.DeckX - 3), L.DeckY, -2), 13)
		planter(folder, rand, V(s * (L.DeckX - 3), L.DeckY, -20), 18)
		Build.Box(folder, V(2.6, 0.5, 9), CFrame.new(s * (L.DeckX - 8), L.DeckY + 1.8, -20), rgb(150, 106, 72), M.WoodPlanks)
		Build.Box(folder, V(0.4, 2, 9), CFrame.new(s * (L.DeckX - 6.8), L.DeckY + 3, -20), rgb(150, 106, 72), M.WoodPlanks)
		for _, z in { -23, -17 } do
			Build.Box(folder, V(2.2, 1.6, 0.6), CFrame.new(s * (L.DeckX - 8), L.DeckY + 0.8, z), FRAME, M.Metal)
		end
	end
	vending(folder, CFrame.lookAt(V(-26, L.DeckY, -48), V(-20, L.DeckY, 0)), PINK, "SOAP!")
	vending(folder, CFrame.lookAt(V(-31, L.DeckY, -47), V(-24, L.DeckY, 0)), CYAN, "FIZZ")
	-- a stack of crates and barrels on the other side
	for i, d in { { 0, 0, 0 }, { 4.4, 0, 0.6 }, { 1.8, 3.6, 0.2 } } do
		Build.Box(folder, V(3.8, 3.6, 3.8), CFrame.new(26 + d[1], L.DeckY + 1.8 + d[2], -47 + d[3]) * CFrame.Angles(0, rad(i * 11), 0), if i == 2 then rgb(66, 108, 150) else rgb(168, 122, 72), M.WoodPlanks)
	end
	Build.Pillar(folder, 4, 3, V(35, L.DeckY, -46), rgb(60, 150, 96), M.Metal)
	Build.Pillar(folder, 4, 3, V(38.4, L.DeckY, -44.6), rgb(210, 140, 50), M.Metal)

	-- monorail behind the workshop with a train that keeps going
	local z, y = L.RailZ, 33
	for x = -200, 200, 50 do
		if math.abs(x) > 10 then
			Build.Box(folder, V(4, y, 4), CFrame.new(x, y / 2, z), rgb(96, 98, 114), M.Concrete, { CastShadow = false })
			Build.Box(folder, V(6, 2, 8), CFrame.new(x, y - 0.6, z), rgb(110, 112, 128), M.Concrete, { CastShadow = false })
		end
	end
	Build.Box(folder, V(440, 2.4, 4), CFrame.new(0, y + 1.4, z), rgb(120, 124, 142), M.Concrete, { CastShadow = false })
	Build.Decor(folder, V(440, 0.3, 0.3), CFrame.new(0, y + 1.6, z + 2.1), PINK, M.Neon)
	local train = Instance.new("Model")
	train.Name = "Train"
	for i = -1, 1 do
		local c = CFrame.new(i * 25, y + 7.4, z)
		local body = Build.Box(train, V(24, 8, 7), c, rgb(222, 228, 240), M.Metal, { CanCollide = false })
		if i == 0 then
			train.PrimaryPart = body
		end
		Build.Decor(train, V(21, 2.6, 7.2), c * CFrame.new(0, 1.2, 0), rgb(255, 224, 160), M.Neon)
		for k = -4, 4 do
			Build.Decor(train, V(0.6, 2.8, 7.4), c * CFrame.new(k * 2.6, 1.2, 0), rgb(222, 228, 240), M.Metal)
		end
		Build.Decor(train, V(24.1, 0.5, 7.3), c * CFrame.new(0, -1.6, 0), CYAN, M.Neon)
	end
	for _, s in { -1, 1 } do
		Build.Decor(train, V(5, 6, 6), CFrame.new(s * 38.5, y + 6.6, z), rgb(196, 204, 220), M.Metal)
		Build.Decor(train, V(0.5, 1, 4), CFrame.new(s * 41.2, y + 5.6, z), if s > 0 then WHITE else PINK, M.Neon)
	end
	train:SetAttribute("Range", 230)
	train:SetAttribute("Seconds", 16)
	train:AddTag("Train")
	train.Parent = folder

	-- hover cars far above
	for i = 1, 5 do
		local car = Instance.new("Model")
		car.Name = "Flyer"
		local r, h = rand(80, 150), rand(58, 96)
		local cf = CFrame.new(r, h, 0)
		local body = Build.Box(car, V(4, 1.6, 9), cf, Color3.fromHSV(rand(), 0.45, 0.85), M.Metal, { CanCollide = false, CastShadow = false })
		car.PrimaryPart = body
		Build.Decor(car, V(3.4, 1.4, 4), cf * CFrame.new(0, 1.3, 0.4), rgb(30, 36, 50), M.Glass)
		Build.Decor(car, V(3.4, 0.3, 0.4), cf * CFrame.new(0, 0, -4.6), rgb(255, 244, 210), M.Neon)
		Build.Decor(car, V(3.4, 0.3, 0.4), cf * CFrame.new(0, 0, 4.6), rgb(255, 50, 60), M.Neon)
		car:SetAttribute("Radius", r)
		car:SetAttribute("Height", h)
		car:SetAttribute("Seconds", rand(24, 44) * (if i % 2 == 0 then -1 else 1))
		car:SetAttribute("Phase", i / 5)
		car:AddTag("Flyer")
		car.Parent = folder
	end
	folder.Parent = parent
end

------------------------------------------------------------------------
-- The repaired giant watches over the city: this is what the players work for
------------------------------------------------------------------------
local function buildGiant(parent: Instance)
	local model = Instance.new("Model")
	model.Name = "Monument"
	local pose = GiantDef.Poses.Kneel
	Rig.Build(GiantDef, { root = CFrame.new(L.Giant) * pose.root, rot = pose.rot }, model, function(p, spec)
		local tone = GiantDef.Tones[spec.tone]
		p.Color = tone.clean
		p.Material = tone.cleanMaterial or tone.material
		p.CanCollide = false
		p.CanQuery = false
		p.CanTouch = false
		p.CastShadow = spec.kind == "armor"
	end)
	local at = V(L.Giant.X, 0, L.Giant.Z)
	Build.Cyl(model, 3, 92, CFrame.new(at + V(0, -0.4, 8)) * VERTICAL, rgb(70, 74, 90), M.Concrete)
	Build.Cyl(model, 3.1, 86, CFrame.new(at + V(0, -0.4, 8)) * VERTICAL, CYAN, M.Neon, { Transparency = 0.5 })
	Build.Cyl(model, 3.3, 83, CFrame.new(at + V(0, -0.4, 8)) * VERTICAL, rgb(84, 88, 106), M.Concrete)
	local glow = Build.Decor(model, V(1, 1, 1), CFrame.new(at + V(0, 62, 26)), CYAN, M.SmoothPlastic, { Transparency = 1 })
	Build.Light(glow, rgb(130, 220, 255), 60, 2.4)
	for _, s in { -1, 1 } do
		local lamp = Build.Decor(model, V(3, 3, 3), CFrame.new(at + V(s * 40, 3, 34)), rgb(255, 224, 190), M.Neon)
		Build.Light(lamp, rgb(255, 214, 170), 60, 2.6)
	end
	model.Parent = parent
	return model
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
		ground.CFrame = CFrame.new(0, -2, 0)
		ground.Color = rgb(66, 64, 78)
		ground.Material = M.Asphalt
	end
	buildDeck(folder)
	local pads = {}
	for i, z in L.PadZ do
		pads[i * 2 - 1] = buildPad(folder, i * 2 - 1, V(-L.PadX, 0, z))
		pads[i * 2] = buildPad(folder, i * 2, V(L.PadX, 0, z))
	end
	Build.Safe("spawn", buildSpawn, folder)
	local prompts = {}
	Build.Safe("workshop", function()
		prompts.Workshop = buildWorkshop(folder)
	end)
	local stands = {}
	Build.Safe("stands", function()
		stands = buildStands(folder)
	end)
	prompts.Store, prompts.Daily, prompts.Goals = stands.Store, stands.Daily, stands.Goals
	for name, prompt in prompts do
		prompt:SetAttribute("Window", name) -- the client opens this window
	end
	Build.Safe("life", buildLife, folder, rand)
	Build.Safe("giant", buildGiant, folder)
	Build.Safe("ruins", function()
		-- keep the view to the giant (angle pi = -Z) open
		Ruins.Ring(folder, { center = V(0, 0, 0), inner = 104, outer = 176, count = 24, seed = 21, gap = { math.pi, 0.62 } })
		Ruins.Skyline(folder, rand, V(0, 0, -40), 240, 380, 30)
	end)

	-- invisible fence: around the deck, with room to walk behind the workshop
	local function wall(size: Vector3, cf: CFrame)
		Build.Box(folder, size, cf, WHITE, M.SmoothPlastic, { Transparency = 1, CanQuery = false, CastShadow = false, Name = "Boundary" })
	end
	local zMid, zLen = (L.DeckZ0 + L.DeckZ1) / 2, L.DeckZ1 - L.DeckZ0
	for _, s in { -1, 1 } do
		wall(V(1, 60, zLen + 4), CFrame.new(s * (L.DeckX + 1.6), 30, zMid))
		wall(V(L.DeckX * 2 + 4, 60, 1), CFrame.new(0, 30, if s > 0 then L.DeckZ1 + 1.6 else L.DeckZ0 - 1))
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
	spawn.CFrame = CFrame.new(L.Spawn) -- faces -Z: straight down the runway
	spawn.Transparency = 1
	spawn.CanCollide = false
	spawn.CanQuery = false
	spawn.Parent = Workspace

	folder.Parent = Workspace
	return { folder = folder, pads = pads, prompts = prompts, rows = stands.rows or {} }
end

return LobbyBuilder
