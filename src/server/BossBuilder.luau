-- The Hunter: the evil robot of the final fight. Dark armour, one big red eye,
-- red weak spots on its legs that players scrub with their tools.
local BossBuilder = {}

local GUN = Color3.fromRGB(45, 45, 52)
local STEEL = Color3.fromRGB(90, 92, 100)
local RED = Color3.fromRGB(255, 40, 40)

local function add(parent, name, size: Vector3, cf: CFrame, color: Color3, material, shape)
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = true
	p.Size = size
	p.CFrame = cf
	p.Color = color
	p.Material = material or Enum.Material.Metal
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	if shape then
		p.Shape = shape
	end
	p.Parent = parent
	return p
end

-- Built around the origin facing +Z; move it with Model:PivotTo.
function BossBuilder.Build()
	local model = Instance.new("Model")
	model.Name = "Hunter"
	local spots = Instance.new("Folder")
	spots.Name = "WeakSpots"
	spots.Parent = model

	local root = add(model, "Root", Vector3.new(2, 2, 2), CFrame.new(0, 1, 0), GUN)
	root.Transparency = 1
	root.CanCollide = false
	model.PrimaryPart = root

	local result = { model = model, spots = {}, eye = nil, root = root }

	for _, s in { -1, 1 } do
		local x = 11 * s
		-- clawed foot
		add(model, "Foot", Vector3.new(10, 3, 14), CFrame.new(x, 1.5, 2), GUN, Enum.Material.DiamondPlate)
		for i = -1, 1 do
			add(model, "Claw", Vector3.new(1.6, 1.6, 5), CFrame.new(x + i * 3.5, 1, 10) * CFrame.Angles(math.rad(-20), 0, 0), STEEL)
		end
		-- shin leaning back, knee forward, thigh leaning forward
		add(model, "Shin", Vector3.new(6, 18, 6), CFrame.new(x, 12, -2) * CFrame.Angles(math.rad(-15), 0, 0), STEEL)
		add(model, "Knee", Vector3.new(9, 9, 9), CFrame.new(x, 21, 0), GUN, Enum.Material.Metal, Enum.PartType.Ball)
		add(model, "Thigh", Vector3.new(8, 18, 8), CFrame.new(x, 30, -2) * CFrame.Angles(math.rad(15), 0, 0), GUN)
		add(model, "Piston", Vector3.new(16, 1.6, 1.6), CFrame.new(x + 4 * s, 20, -5) * CFrame.Angles(0, 0, math.rad(90)), STEEL, Enum.Material.Metal, Enum.PartType.Cylinder)
		-- arms ending in blades
		add(model, "Shoulder", Vector3.new(11, 11, 11), CFrame.new(18 * s, 50, 0), GUN, Enum.Material.Metal, Enum.PartType.Ball)
		add(model, "Arm", Vector3.new(6, 20, 6), CFrame.new(20 * s, 38, 3) * CFrame.Angles(math.rad(-25), 0, 0), STEEL)
		add(model, "Blade", Vector3.new(1.2, 22, 6), CFrame.new(21 * s, 26, 12) * CFrame.Angles(math.rad(-55), 0, 0), Color3.fromRGB(200, 205, 215), Enum.Material.Metal)
		add(model, "BladeEdge", Vector3.new(1.4, 22, 0.8), CFrame.new(21 * s, 26, 12) * CFrame.Angles(math.rad(-55), 0, 0) * CFrame.new(0, 0, 3), RED, Enum.Material.Neon)

		-- weak spots: low enough to reach from the ground
		local spotDefs = {
			{ Vector3.new(4, 4, 1), CFrame.new(x, 8, 1.6) * CFrame.Angles(math.rad(-15), 0, 0) },
			{ Vector3.new(4, 4, 1), CFrame.new(x, 15, -0.2) * CFrame.Angles(math.rad(-15), 0, 0) },
			{ Vector3.new(4, 4, 1), CFrame.new(x, 21, 4.6) },
		}
		for _, d in spotDefs do
			local spot = add(spots, "WeakSpot", d[1], d[2], RED, Enum.Material.Neon)
			local light = Instance.new("PointLight")
			light.Color = RED
			light.Range = 8
			light.Parent = spot
			table.insert(result.spots, spot)
		end
	end

	-- body and head
	add(model, "Hips", Vector3.new(26, 6, 12), CFrame.new(0, 39, -2), GUN)
	add(model, "Body", Vector3.new(24, 18, 14), CFrame.new(0, 50, -2), STEEL, Enum.Material.DiamondPlate)
	add(model, "Spine", Vector3.new(4, 26, 4), CFrame.new(0, 50, -10), GUN)
	for i = 0, 3 do
		add(model, "Plate", Vector3.new(6, 2, 6), CFrame.new(0, 40 + i * 6, -12) * CFrame.Angles(math.rad(30), 0, 0), RED, Enum.Material.Metal)
	end
	add(model, "Neck", Vector3.new(6, 6, 6), CFrame.new(0, 61, 0), GUN)
	add(model, "Head", Vector3.new(16, 12, 14), CFrame.new(0, 68, 2), GUN, Enum.Material.Metal)
	add(model, "Jaw", Vector3.new(12, 3, 8), CFrame.new(0, 62.5, 6), STEEL)
	for _, s in { -1, 1 } do
		add(model, "Horn", Vector3.new(1.6, 10, 1.6), CFrame.new(6 * s, 77, 0) * CFrame.Angles(0, 0, math.rad(-25 * s)), STEEL)
	end
	local eye = add(model, "Eye", Vector3.new(1.4, 7, 7), CFrame.new(0, 69, 9.2) * CFrame.Angles(0, math.rad(90), 0), RED, Enum.Material.Neon, Enum.PartType.Cylinder)
	local light = Instance.new("PointLight")
	light.Color = RED
	light.Range = 30
	light.Brightness = 3
	light.Parent = eye
	result.eye = eye

	return result
end

return BossBuilder
