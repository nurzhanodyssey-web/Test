-- Turns the pure-data Layout into real parts in Workspace: the robot, its dirt and the lifts.
local Workspace = game:GetService("Workspace")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Layout = require(ReplicatedStorage.Shared.Layout)
local Ruins = require(script.Parent.Ruins)

local MapBuilder = {}

local function rgb(c)
	return Color3.fromRGB(c[1], c[2], c[3])
end

local LIFT_COLOR = Color3.fromRGB(255, 190, 40)

local function part(props): Part
	local p = Instance.new("Part")
	p.Anchored = true
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	for k, v in props do
		p[k] = v
	end
	return p
end

-- A lift: yellow tower behind, a platform on a servo that players drive up and down.
local function buildLift(def, parent: Instance)
	local model = Instance.new("Model")
	model.Name = "Lift" .. def.id

	local base = Vector3.new(def.base[1], def.base[2], def.base[3])
	local size = Vector3.new(def.size[1], def.size[2], def.size[3])
	local out = Vector3.new(def.outward[1], 0, def.outward[2])
	local perp = Vector3.new(-out.Z, 0, out.X)
	local depth = if math.abs(out.X) > 0 then size.X else size.Z
	local length = if math.abs(out.X) > 0 then size.Z else size.X
	local towerH = def.height + 10

	-- tower: two posts with cross beams
	for _, s in { -1, 1 } do
		local p = base + out * (depth / 2 + 1.2) + perp * s * (length / 2 - 1)
		part({
			Name = "Post",
			Size = Vector3.new(2, towerH, 2),
			CFrame = CFrame.new(p.X, towerH / 2, p.Z),
			Color = LIFT_COLOR,
			Material = Enum.Material.Metal,
			Parent = model,
		})
	end
	local beamCenter = base + out * (depth / 2 + 1.2)
	local beamSize = if math.abs(out.X) > 0 then Vector3.new(1, 1, length) else Vector3.new(length, 1, 1)
	for y = 12, towerH, 12 do
		part({
			Name = "Beam",
			Size = beamSize,
			CFrame = CFrame.new(beamCenter.X, y, beamCenter.Z),
			Color = Color3.fromRGB(60, 60, 70),
			Material = Enum.Material.Metal,
			Parent = model,
		})
	end
	-- crane arm on top, just for the look
	local armLen = depth + 6
	local armCenter = base + out * (depth / 2 + 1.2 - armLen / 2)
	part({
		Name = "CraneArm",
		Size = if math.abs(out.X) > 0 then Vector3.new(armLen, 2, 2) else Vector3.new(2, 2, armLen),
		CFrame = CFrame.new(armCenter.X, towerH - 1, armCenter.Z),
		Color = LIFT_COLOR,
		Material = Enum.Material.Metal,
		Parent = model,
	})

	-- the moving part
	local up = CFrame.Angles(0, 0, math.rad(90)) -- attachment X axis -> world up
	local rail = part({
		Name = "Rail",
		Size = Vector3.new(1, 1, 1),
		CFrame = CFrame.new(base),
		Transparency = 1,
		CanCollide = false,
		CanQuery = false,
		Parent = model,
	})
	local a0 = Instance.new("Attachment")
	a0.CFrame = up
	a0.Parent = rail

	local platform = part({
		Name = "Platform",
		Anchored = false,
		Size = size,
		CFrame = CFrame.new(base),
		Color = Color3.fromRGB(80, 85, 95),
		Material = Enum.Material.DiamondPlate,
		Parent = model,
	})
	platform:SetAttribute("LiftId", def.id)
	local a1 = Instance.new("Attachment")
	a1.CFrame = up
	a1.Parent = platform

	local function railing(offset: Vector3, s: Vector3, color: Color3, material)
		local r = part({
			Name = "Railing",
			Anchored = false,
			Massless = true,
			Size = s,
			CFrame = CFrame.new(base + offset),
			Color = color,
			Material = material or Enum.Material.Metal,
			Parent = model,
		})
		r:SetAttribute("LiftId", def.id)
		local w = Instance.new("WeldConstraint")
		w.Part0 = platform
		w.Part1 = r
		w.Parent = r
		return r
	end
	-- back rail (tower side) and side rails; the robot side stays open
	local railLong = if math.abs(out.X) > 0 then Vector3.new(0.6, 3, length) else Vector3.new(length, 3, 0.6)
	railing(out * (depth / 2 - 0.3) + Vector3.new(0, 2, 0), railLong, LIFT_COLOR)
	local railShort = if math.abs(out.X) > 0 then Vector3.new(depth, 3, 0.6) else Vector3.new(0.6, 3, depth)
	for _, s in { -1, 1 } do
		railing(perp * s * (length / 2 - 0.3) + Vector3.new(0, 2, 0), railShort, LIFT_COLOR)
	end
	-- glowing safety stripe on the open edge
	local stripe = if math.abs(out.X) > 0 then Vector3.new(0.6, 0.2, length) else Vector3.new(length, 0.2, 0.6)
	local st = railing(-out * (depth / 2 - 0.3) + Vector3.new(0, 0.6, 0), stripe, Color3.fromRGB(80, 240, 255), Enum.Material.Neon)
	st.CanCollide = false

	local prism = Instance.new("PrismaticConstraint")
	prism.Attachment0 = a0
	prism.Attachment1 = a1
	prism.ActuatorType = Enum.ActuatorType.Servo
	prism.Speed = 14
	prism.ServoMaxForce = 1e9
	prism.LimitsEnabled = true
	prism.LowerLimit = 0
	prism.UpperLimit = def.height
	prism.TargetPosition = 0
	prism.Parent = platform

	model.Parent = parent
	platform:SetNetworkOwner(nil) -- server drives it, so everyone sees the same lift
	return { id = def.id, platform = platform, prism = prism, height = def.height }
end

function MapBuilder.Build()
	local robotModel = Instance.new("Model")
	robotModel.Name = "Robot"
	local dirtFolder = Instance.new("Folder")
	dirtFolder.Name = "Dirt"
	local liftFolder = Instance.new("Folder")
	liftFolder.Name = "Lifts"

	local result = { dirt = {}, eyes = {}, core = nil, antennaBall = nil, robotParts = {}, lifts = {} }

	for _, b in Layout.Build() do
		local p = part({
			Size = Vector3.new(b.size[1], b.size[2], b.size[3]),
			CFrame = CFrame.new(b.pos[1], b.pos[2], b.pos[3])
				* CFrame.Angles(math.rad(b.rx or 0), math.rad(b.ry or 0), math.rad(b.rz or 0)),
			Color = rgb(b.color),
			Material = Enum.Material[b.material],
		})
		if b.shape then
			p.Shape = Enum.PartType[b.shape]
		end

		if b.kind == "dirt" then
			p.Name = "Dirt"
			p.CastShadow = false
			table.insert(result.dirt, p)
			p.Parent = dirtFolder
		elseif b.kind == "eye" then
			p.Name = "Eye"
			table.insert(result.eyes, p)
			p.Parent = robotModel
		elseif b.kind == "core" then
			p.Name = "Core"
			result.core = p
			p.Parent = robotModel
		else
			p.Name = if b.kind == "antenna" then "Antenna" elseif b.kind == "trim" then "Detail" else "Armor"
			if b.kind == "antenna" and b.material == "Neon" then
				result.antennaBall = p
			end
			table.insert(result.robotParts, p)
			p.Parent = robotModel
		end
	end

	robotModel.Parent = Workspace
	dirtFolder.Parent = Workspace
	liftFolder.Parent = Workspace
	for _, def in Layout.Lifts() do
		result.lifts[def.id] = buildLift(def, liftFolder)
	end

	-- abandoned city around the giant
	-- (a free corridor behind the robot: that is where the Hunter comes from)
	Ruins.Build(Workspace, {
		center = Vector3.new(0, 0, 0),
		inner = 90,
		outer = 240,
		count = 34,
		seed = 7,
		gap = { math.pi, 0.35 },
		avoid = { Vector3.new(0, 0, 70) },
	})

	result.robotModel = robotModel
	result.dirtFolder = dirtFolder
	return result
end

return MapBuilder
