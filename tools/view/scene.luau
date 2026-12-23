-- Collects everything visible in the fake Roblox (parts, signs, lights, beams, players and the
-- interface of one client) into build/view/<name>.json for tools/view/index.html.
local fs = require("@lune/fs")
local serde = require("@lune/serde")
local CFrame = require("../test/cframe")
local Gui = require("../test/gui")
local V3 = require("@lune/roblox").Vector3

local Scene = {}

local SHAPES = { Block = 0, Ball = 1, Cylinder = 2 }
local function r(n: number): number
	return math.floor(n * 1000 + 0.5) / 1000
end
function Scene.Shape(d): number
	return if d:FindFirstChildOfClass("SpecialMesh") then 1 elseif d:IsA("WedgePart") then 3 elseif d:IsA("CornerWedgePart") then 4 elseif d:IsA("Part") then SHAPES[d.Shape.Name] or 0 else 0
end
-- a sign painted on a part
function Scene.Surface(d)
	local s, face = d.Parent.Size, d.Face.Name
	local w = if face == "Left" or face == "Right" then s.Z else s.X
	local h = if face == "Top" or face == "Bottom" then s.Z else s.Y
	local px = d.PixelsPerStud
	local row = { kind = "surface", face = face, size = { s.X, s.Y, s.Z }, cf = {}, w = w * px, h = h * px, draw = Gui.Layout(d, w * px, h * px) }
	for _, c in { d.Parent.CFrame:GetComponents() } do
		table.insert(row.cf, r(c))
	end
	return row
end
-- A sign that faces the camera. Big ones stand in the scene (first result), small ones are drawn
-- over the picture (second result: a list for gui.js).
function Scene.Billboard(Mock, d, ctx, W: number, H: number)
	local a = d.Adornee or d.Parent
	if not a or not (a:IsA("BasePart") or a:IsA("Attachment")) or not d.Enabled then
		return nil, nil
	end
	local _, hidden = pcall(function()
		return d.PlayerToHideFrom
	end)
	if ctx and hidden == ctx.player then
		return nil, nil
	end
	local camera = ctx and ctx.camera
	local cf = Mock.G.__get(a, if a:IsA("Attachment") then "WorldCFrame" else "CFrame")
	local s = d.Size
	if s.X.Offset == 0 and s.Y.Offset == 0 and s.X.Scale > 0 then
		local p = cf.Position + d.StudsOffset
		local px = 40
		return { kind = "billboard", pos = { r(p.X), r(p.Y), r(p.Z) }, sw = s.X.Scale, sh = s.Y.Scale, w = s.X.Scale * px, h = s.Y.Scale * px, draw = Gui.Layout(d, s.X.Scale * px, s.Y.Scale * px) }, nil
	elseif camera then
		local p = cf.Position + d.StudsOffsetWorldSpace + camera.CFrame:VectorToWorldSpace(d.StudsOffset)
		local v, on = camera:WorldToViewportPoint(p)
		if on and (d.MaxDistance == 0 or d.MaxDistance == math.huge or v.Z < d.MaxDistance) then
			local size = camera.ViewportSize
			local perStud = size.Y / (2 * math.tan(math.rad(camera.FieldOfView) / 2) * v.Z)
			local w, h = s.X.Scale * perStud + s.X.Offset, s.Y.Scale * perStud + s.Y.Offset
			return nil, Gui.Layout(d, w, h, v.X * W / size.X - w / 2, v.Y * H / size.Y - h / 2)
		end
	end
	return nil, nil
end
-- everything a player has on the screen, a list for gui.js
function Scene.Interface(Mock, ctx, W: number, H: number)
	local out, screens = {}, {}
	for _, d in ctx.player.PlayerGui:GetDescendants() do
		if d:IsA("ScreenGui") and d.Enabled then
			table.insert(screens, d)
		elseif d:IsA("BillboardGui") then
			local _, list = Scene.Billboard(Mock, d, ctx, W, H)
			table.move(list or {}, 1, #(list or {}), #out + 1, out)
		end
	end
	table.sort(screens, function(a, b)
		return a.DisplayOrder < b.DisplayOrder
	end)
	for _, s in screens do
		local list = Gui.Layout(s, W, H)
		table.move(list, 1, #list, #out + 1, out)
	end
	return out
end

-- A simple Roblox character where the fake one stands: shirt colour by user id, tool in the hand.
local SHIRTS = { { 47, 127, 224 }, { 226, 74, 92 }, { 72, 190, 120 }, { 240, 170, 50 } }
local SKIN = { 240, 196, 154 }
local function avatar(add, player, character, moving: number?)
	local root = character:FindFirstChild("HumanoidRootPart")
	local hum = character:FindFirstChildOfClass("Humanoid")
	if not root or hum.Health <= 0 then
		return
	end
	local at = root.CFrame * CFrame.new(0, -0, 0)
	local shirt = SHIRTS[player.UserId % #SHIRTS + 1]
	local swing = if moving and moving > 0 then math.sin(moving * 9) * 0.8 else 0
	local pants = { 43, 51, 80 }
	local function box(size, cf, color, shape, mat)
		add(shape or 0, mat or "SmoothPlastic", color, 0, size, at * cf)
	end
	box(V3.new(2, 2, 1), CFrame.new(0, 0, 0), shirt)
	box(V3.new(1.2, 1.25, 1.25), CFrame.new(0, 1.62, 0) * CFrame.Angles(0, 0, math.pi / 2), SKIN, 2)
	box(V3.new(0.5, 1.34, 1.34), CFrame.new(0, 2.12, 0.02) * CFrame.Angles(0, 0, math.pi / 2), { 74, 44, 28 }, 2)
	box(V3.new(1.3, 0.9, 0.5), CFrame.new(0, 1.85, 0.45), { 74, 44, 28 })
	for _, x in { -0.24, 0.24 } do
		box(V3.new(0.14, 0.3, 0.08), CFrame.new(x, 1.74, -0.62), { 24, 24, 30 })
	end
	local tool = character:FindFirstChild("CleaningTool")
	for _, side in { -1, 1 } do
		box(V3.new(0.96, 2, 0.98), CFrame.new(side * 0.5, -1, 0) * CFrame.Angles(swing * side, 0, 0) * CFrame.new(0, -1, 0), pants)
		local shoulder = CFrame.new(side * 1.5, 0.6, 0) * CFrame.Angles(if side == 1 and tool then math.rad(88) else -swing * side, 0, 0)
		box(V3.new(0.96, 1.1, 0.98), shoulder * CFrame.new(0, -0.15, 0), shirt)
		box(V3.new(0.95, 0.9, 0.97), shoulder * CFrame.new(0, -1.15, 0), SKIN)
		if side == 1 and tool then
			local grip = at * shoulder * CFrame.new(0, -1.6, 0) * CFrame.Angles(math.rad(-90), 0, 0)
			for _, p in tool:GetChildren() do
				local w = p:FindFirstChildOfClass("Weld")
				if p:IsA("BasePart") and p.Transparency < 0.98 and w and w.Part0 and w.Part0.Name == "Grip" then
					add(if p:IsA("Part") then SHAPES[p.Shape.Name] or 0 else 0, p.Material.Name, { p.Color.R * 255, p.Color.G * 255, p.Color.B * 255 }, p.Transparency, p.Size, grip * w.C0)
				end
			end
		end
	end
end

-- opts: ctx (client whose camera and interface are saved), w, h, note
function Scene.Save(Mock, name: string, opts)
	opts = opts or {}
	local materials, matIndex = {}, {}
	local parts, texts, lights, beams, ui = {}, {}, {}, {}, {}
	local function add(shape: number, material: string, color, transparency: number, size, cf)
		if not matIndex[material] then
			table.insert(materials, material)
			matIndex[material] = #materials - 1
		end
		local row = { shape, matIndex[material], math.floor(color[1] + 0.5), math.floor(color[2] + 0.5), math.floor(color[3] + 0.5), r(transparency), r(size.X), r(size.Y), r(size.Z) }
		for _, c in { cf:GetComponents() } do
			table.insert(row, r(c))
		end
		table.insert(parts, row)
	end
	local characters = {}
	for player, c in Mock.characters do
		characters[c.model] = player
	end
	local camera = opts.ctx and opts.ctx.camera
	local W, H = opts.w or 1280, opts.h or 720

	for _, d in Mock.workspace:GetDescendants() do
		local alpha = if d:IsA("BasePart") then 1 - (1 - d.Transparency) * (1 - Mock.Hidden(d)) else 1
		if alpha < 0.98 and d.ClassName ~= "Terrain" then
			local owner = d:FindFirstAncestorOfClass("Model")
			local inside = false
			while owner do
				if characters[owner] then
					inside = true
				end
				owner = owner:FindFirstAncestorOfClass("Model")
			end
			if not inside then
				add(Scene.Shape(d), d.Material.Name, { d.Color.R * 255, d.Color.G * 255, d.Color.B * 255 }, alpha, d.Size, d.CFrame)
			end
		end
		if d:IsA("Light") and d.Parent:IsA("BasePart") and d.Enabled then
			local p = d.Parent.CFrame.Position
			table.insert(lights, { r(p.X), r(p.Y), r(p.Z), d.Color:ToHex(), d.Range, d.Brightness })
		end
		if d:IsA("SurfaceGui") and d.Enabled and d.Parent:IsA("BasePart") then
			table.insert(texts, Scene.Surface(d))
		elseif d:IsA("BillboardGui") then
			local sign, list = Scene.Billboard(Mock, d, opts.ctx, W, H)
			if sign then
				table.insert(texts, sign)
			end
			table.move(list or {}, 1, #(list or {}), #ui + 1, ui)
		elseif d:IsA("Beam") and d.Attachment0 and d.Attachment1 and d.Enabled then
			local c0, c1 = Mock.G.__get(d.Attachment0, "WorldCFrame"), Mock.G.__get(d.Attachment1, "WorldCFrame")
			local along = c1.Position - c0.Position
			if along.Magnitude > 0.05 then
				along = along.Unit
				local side
				if d.FaceCamera and camera then
					side = along:Cross(camera.CFrame.Position - c0.Position).Unit
				else
					side = along:Cross(c0:VectorToWorldSpace(d.Attachment0.SecondaryAxis))
				end
				local t = d.Transparency.Keypoints
				table.insert(beams, {
					r(c0.Position.X),
					r(c0.Position.Y),
					r(c0.Position.Z),
					r(c1.Position.X),
					r(c1.Position.Y),
					r(c1.Position.Z),
					r(side.X),
					r(side.Y),
					r(side.Z),
					math.max(d.Width0, d.Width1),
					d.Color.Keypoints[1].Value:ToHex(),
					1 - t[1].Value,
					1 - t[#t].Value,
				})
			end
		end
	end
	for character, player in characters do
		if character.Parent then
			local hum = character:FindFirstChildOfClass("Humanoid")
			avatar(add, player, character, if hum and hum.MoveDirection.Magnitude > 0.1 then Mock.now else 0)
		end
	end

	local L = Mock.game:GetService("Lighting")
	local atmosphere = L:FindFirstChild("Atmosphere")
	local out = {
		materials = materials,
		parts = parts,
		texts = texts,
		beams = beams,
		lights = lights,
		mood = {
			clock = L.ClockTime,
			ambient = L.OutdoorAmbient:ToHex(),
			haze = if atmosphere then atmosphere.Color:ToHex() else "c0d0e0",
			density = if atmosphere then atmosphere.Density else 0.3,
		},
	}
	if camera then
		local cf = camera.CFrame
		local at, look = cf.Position, cf.Position + cf.LookVector * 20
		out.camera = { cam = { r(at.X), r(at.Y), r(at.Z) }, look = { r(look.X), r(look.Y), r(look.Z) }, fov = camera.FieldOfView, up = { r(cf.UpVector.X), r(cf.UpVector.Y), r(cf.UpVector.Z) } }
		local screens = Scene.Interface(Mock, opts.ctx, W, H)
		table.move(screens, 1, #screens, #ui + 1, ui)
		out.ui = { w = W, h = H, draw = ui }
	end
	fs.writeDir("build/view")
	fs.writeFile("build/view/" .. name .. ".json", serde.encode("json", out))
	print(string.format("saved %s: %d parts, %d lights, %d texts, %d interface items", name, #parts, #lights, #texts, #ui))
end

return Scene
