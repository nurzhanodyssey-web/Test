-- Turns the pure-data Layout into real parts in Workspace.
local Workspace = game:GetService("Workspace")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Layout = require(ReplicatedStorage.Shared.Layout)

local MapBuilder = {}

local function rgb(c)
	return Color3.fromRGB(c[1], c[2], c[3])
end

function MapBuilder.Build()
	local robotModel = Instance.new("Model")
	robotModel.Name = "Robot"
	local dirtFolder = Instance.new("Folder")
	dirtFolder.Name = "Dirt"
	local obbyFolder = Instance.new("Folder")
	obbyFolder.Name = "Obby"

	local result = { dirt = {}, checkpoints = {}, eyes = {}, antennaBall = nil, robotParts = {} }

	for _, b in Layout.Build() do
		local p = Instance.new("Part")
		p.Anchored = true
		p.Size = Vector3.new(b.size[1], b.size[2], b.size[3])
		p.CFrame = CFrame.new(b.pos[1], b.pos[2], b.pos[3]) * CFrame.Angles(0, math.rad(b.ry or 0), 0)
		p.Color = rgb(b.color)
		p.Material = Enum.Material[b.material]
		p.TopSurface = Enum.SurfaceType.Smooth
		p.BottomSurface = Enum.SurfaceType.Smooth

		if b.kind == "dirt" then
			p.Name = "Dirt"
			p.CastShadow = false
			table.insert(result.dirt, p)
			p.Parent = dirtFolder
		elseif b.kind == "checkpoint" then
			p.Name = "Checkpoint" .. b.stage
			p:SetAttribute("Stage", b.stage)
			local light = Instance.new("PointLight")
			light.Color = rgb(b.color)
			light.Range = 10
			light.Parent = p
			table.insert(result.checkpoints, p)
			p.Parent = obbyFolder
		elseif b.kind == "obby" or b.kind == "bridge" then
			p.Name = if b.kind == "obby" then "Platform" else "Bridge"
			p.Parent = obbyFolder
		elseif b.kind == "eye" then
			p.Name = "Eye"
			table.insert(result.eyes, p)
			p.Parent = robotModel
		else
			p.Name = if b.kind == "antenna" then "Antenna" else "RobotPart"
			if b.kind == "antenna" and b.material == "Neon" then
				result.antennaBall = p
			end
			table.insert(result.robotParts, p)
			p.Parent = robotModel
		end
	end

	-- Start checkpoint = the spawn area
	local spawn = Workspace:FindFirstChild("SpawnLocation")
	if spawn then
		spawn:SetAttribute("Stage", 1)
		table.insert(result.checkpoints, 1, spawn)
	end

	robotModel.Parent = Workspace
	dirtFolder.Parent = Workspace
	obbyFolder.Parent = Workspace
	result.dirtFolder = dirtFolder
	return result
end

return MapBuilder
