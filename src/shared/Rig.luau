--!nonstrict
-- A tiny skeleton for robots built from parts: bones (joints) + anchored parts glued to bones.
-- The server builds the parts once in some pose; anyone can re-pose them by moving every part.
-- Clients animate locally (BulkMoveTo every frame) so big robots move smoothly.
--
-- def.bones: parent-first list of { name, parent?, joint = CFrame } (joint = where the bone sits in its parent's frame)
-- def.parts: list of { bone, cf = CFrame (in the bone's frame), size, shape?, color, material?, ... }
-- pose: { root = CFrame, rot = { [boneName] = CFrame } } (rot = rotation of the bone around its joint)

local Rig = {}

local rad = math.rad

function Rig.Rot(x: number?, y: number?, z: number?): CFrame
	return CFrame.Angles(rad(x or 0), rad(y or 0), rad(z or 0))
end

-- World CFrame of every bone.
-- scale: the same skeleton, this much bigger
function Rig.Solve(def, pose, scale: number?)
	local out = {}
	local rot = pose.rot
	for _, b in def.bones do
		local parentCF = if b.parent then out[b.parent] else pose.root
		local joint = if scale and scale ~= 1 then b.joint + b.joint.Position * (scale - 1) else b.joint
		out[b.name] = parentCF * joint * (rot[b.name] or CFrame.identity)
	end
	return out
end

-- Builds a pose from angles in degrees. world = { [bone] = {x, y, z} } forces a bone's world
-- rotation (e.g. a sword that must point straight down whatever the arm does).
function Rig.MakePose(def, root: CFrame, angles, world)
	local rot = {}
	for name, a in angles do
		rot[name] = Rig.Rot(a[1], a[2], a[3])
	end
	if world then
		local solved = {}
		for _, b in def.bones do
			local parentCF = if b.parent then solved[b.parent] else root
			local w = world[b.name]
			if w then
				local base = parentCF * b.joint
				local baseRot = base - base.Position
				rot[b.name] = baseRot:Inverse() * Rig.Rot(w[1], w[2], w[3])
			end
			solved[b.name] = parentCF * b.joint * (rot[b.name] or CFrame.identity)
		end
	end
	return { root = root, rot = rot }
end

-- Blend two poses: local rotations and the root are interpolated, so joints stay connected.
function Rig.Lerp(a, b, t: number)
	local rot = {}
	for name, r in a.rot do
		rot[name] = r:Lerp(b.rot[name] or CFrame.identity, t)
	end
	for name, r in b.rot do
		if not a.rot[name] then
			rot[name] = CFrame.new():Lerp(r, t)
		end
	end
	return { root = a.root:Lerp(b.root, t), rot = rot }
end

-- Adds extra rotations on top of a pose (used for walk cycles, breathing, attacks).
function Rig.Offset(pose, extra)
	local rot = table.clone(pose.rot)
	for name, r in extra do
		rot[name] = (rot[name] or CFrame.identity) * r
	end
	return { root = pose.root, rot = rot }
end

-- World CFrame of one part spec in a pose.
function Rig.PartCFrame(bones, spec): CFrame
	return bones[spec.bone] * spec.cf
end

-- An "Oval" is a block with a round mesh in it: the only way to get a stretched ball.
local function dress(p: BasePart, spec)
	if spec.shape == "Oval" then
		local mesh = Instance.new("SpecialMesh")
		mesh.MeshType = Enum.MeshType.Sphere
		mesh.Parent = p
	end
	if spec.transparency then
		p.Transparency = spec.transparency
		p.CastShadow = false
	end
	local l = spec.light
	if l then
		local light = Instance.new(l.kind)
		light.Color = l.color
		light.Range = l.range
		light.Brightness = l.brightness
		if l.kind == "SpotLight" then
			light.Angle = l.angle
			light.Face = Enum.NormalId.Back -- +Z, where the robots look
			light.Shadows = true
		end
		light.Parent = p
	end
end

-- Creates the parts (server side). decorate(part, spec, index) can tweak each part.
function Rig.Build(def, pose, parent: Instance, decorate)
	local bones = Rig.Solve(def, pose)
	local parts = {}
	for i, spec in def.parts do
		if spec.skipBuild then
			continue
		end
		local p
		if spec.shape == "Wedge" then
			p = Instance.new("WedgePart")
		else
			p = Instance.new("Part")
			if spec.shape == "Ball" then
				p.Shape = Enum.PartType.Ball
			elseif spec.shape == "Cylinder" then
				p.Shape = Enum.PartType.Cylinder
			end
		end
		p.Name = spec.name or "Part"
		p.Anchored = true
		p.Size = spec.size
		p.CFrame = bones[spec.bone] * spec.cf
		if spec.color then
			p.Color = spec.color
		end
		p.Material = spec.material or Enum.Material.Metal
		p.TopSurface = Enum.SurfaceType.Smooth
		p.BottomSurface = Enum.SurfaceType.Smooth
		p:SetAttribute("RigIndex", i)
		dress(p, spec)
		if decorate then
			decorate(p, spec, i)
		end
		p.Parent = parent
		parts[i] = p
	end
	return parts, bones
end

-- Moves already built parts into a pose (server: instant; client: call every frame for animation).
-- Returns a puppet: puppet.Apply(pose). Parts that get destroyed are skipped automatically.
function Rig.Bind(def, container: Instance)
	local list = {}
	local specs = {}
	for _, d in container:GetDescendants() do
		if d:IsA("BasePart") then
			local i = d:GetAttribute("RigIndex")
			if i and def.parts[i] then
				table.insert(list, d)
				table.insert(specs, def.parts[i])
			end
		end
	end
	local puppet = { parts = list, specs = specs }
	local size = 1 -- the size the parts have now
	function puppet.Apply(pose, scale: number?)
		local k = scale or 1
		local bones = Rig.Solve(def, pose, k)
		if math.abs(k - size) > 1e-3 then
			size = k
			for i, part in list do
				part.Size = specs[i].size * k
			end
		end
		local moveParts = {}
		local moveCFrames = {}
		for i, part in list do
			if part.Parent then
				local cf = specs[i].cf
				table.insert(moveParts, part)
				table.insert(moveCFrames, bones[specs[i].bone] * (if k == 1 then cf else cf + cf.Position * (k - 1)))
			end
		end
		workspace:BulkMoveTo(moveParts, moveCFrames, Enum.BulkMoveMode.FireCFrameChanged)
		return bones
	end
	return puppet
end

-- Smooth step 0..1
function Rig.Ease(t: number): number
	t = math.clamp(t, 0, 1)
	return t * t * (3 - 2 * t)
end

return Rig
