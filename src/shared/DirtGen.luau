--!nonstrict
-- Places dirt patches on the faces of a part-built robot. Pure math (no physics engine), so the
-- server and the offline tests get exactly the same layout. A patch is kept only if it is
-- visible (not buried under another part) and a player can reach it with the starting tool,
-- standing on the ground or riding the lift of the patch's zone.
local DirtGen = {}

DirtGen.Tile = 5.5 -- patch size on big faces
DirtGen.Reach = 18.5 -- max studs from the player's root part to a patch (starting tool range is 20)
DirtGen.RootHeight = 3 -- root part height above the floor the player stands on
DirtGen.EyeHeight = 5 -- camera above the root part
DirtGen.Thickness = 0.3

local CELL = 8
local EPS = 0.03

local function cellKey(x: number, y: number, z: number): number
	return (x + 512) * 1048576 + (y + 512) * 1024 + (z + 512)
end

local function axisValue(v: Vector3, i: number): number
	if i == 1 then
		return v.X
	elseif i == 2 then
		return v.Y
	end
	return v.Z
end

local AXES = { Vector3.new(1, 0, 0), Vector3.new(0, 1, 0), Vector3.new(0, 0, 1) }
local CORNERS = { { -1, -1 }, { 1, -1 }, { -1, 1 }, { 1, 1 } }

------------------------------------------------------------------------
-- Spatial index of solids: { cf, size, shape = "Block" | "Ball" | "Cylinder" }
------------------------------------------------------------------------
local Index = {}
Index.__index = Index

function DirtGen.NewIndex(solids)
	local grid = {}
	for _, s in solids do
		local cf, h = s.cf, s.size / 2
		local r, u, l = cf.RightVector, cf.UpVector, cf.LookVector
		local ex = math.abs(r.X) * h.X + math.abs(u.X) * h.Y + math.abs(l.X) * h.Z
		local ey = math.abs(r.Y) * h.X + math.abs(u.Y) * h.Y + math.abs(l.Y) * h.Z
		local ez = math.abs(r.Z) * h.X + math.abs(u.Z) * h.Y + math.abs(l.Z) * h.Z
		local p = cf.Position
		s.lo = p - Vector3.new(ex, ey, ez)
		s.hi = p + Vector3.new(ex, ey, ez)
		s.half = h
		if s.shape == "Ball" then
			s.radius = math.min(s.size.X, s.size.Y, s.size.Z) / 2
		elseif s.shape == "Cylinder" then
			s.radius = math.min(s.size.Y, s.size.Z) / 2
		end
		for x = math.floor(s.lo.X / CELL), math.floor(s.hi.X / CELL) do
			for y = math.floor(s.lo.Y / CELL), math.floor(s.hi.Y / CELL) do
				for z = math.floor(s.lo.Z / CELL), math.floor(s.hi.Z / CELL) do
					local k = cellKey(x, y, z)
					local list = grid[k]
					if not list then
						list = {}
						grid[k] = list
					end
					table.insert(list, s)
				end
			end
		end
	end
	return setmetatable({ grid = grid, solids = solids }, Index)
end

local function pointInside(s, p: Vector3): boolean
	if p.X < s.lo.X or p.X > s.hi.X or p.Y < s.lo.Y or p.Y > s.hi.Y or p.Z < s.lo.Z or p.Z > s.hi.Z then
		return false
	end
	if s.shape == "Ball" then
		return (p - s.cf.Position).Magnitude < s.radius - EPS
	end
	local l = s.cf:PointToObjectSpace(p)
	local h = s.half
	if s.shape == "Cylinder" then
		local r = s.radius - EPS
		return math.abs(l.X) < h.X - EPS and (l.Y * l.Y + l.Z * l.Z) < r * r
	end
	return math.abs(l.X) < h.X - EPS and math.abs(l.Y) < h.Y - EPS and math.abs(l.Z) < h.Z - EPS
end

-- Is the point inside any solid (or under the ground)? Returns the solid.
function Index:Inside(p: Vector3)
	if p.Y < 0.15 then
		return true
	end
	local list = self.grid[cellKey(math.floor(p.X / CELL), math.floor(p.Y / CELL), math.floor(p.Z / CELL))]
	if not list then
		return nil
	end
	for _, s in list do
		if pointInside(s, p) then
			return s
		end
	end
	return nil
end

local function slab(o: number, d: number, h: number, t0: number, t1: number): (number?, number?)
	if math.abs(d) < 1e-9 then
		if o < -h or o > h then
			return nil, nil
		end
		return t0, t1
	end
	local ta = (-h - o) / d
	local tb = (h - o) / d
	if ta > tb then
		ta, tb = tb, ta
	end
	if ta > t0 then
		t0 = ta
	end
	if tb < t1 then
		t1 = tb
	end
	if t0 > t1 then
		return nil, nil
	end
	return t0, t1
end

local function segmentHits(s, a: Vector3, b: Vector3): boolean
	if s.shape == "Ball" then
		local c = s.cf.Position
		local ab = b - a
		local len2 = ab:Dot(ab)
		local t = if len2 > 0 then math.clamp((c - a):Dot(ab) / len2, 0, 1) else 0
		return (a + ab * t - c).Magnitude < s.radius - EPS
	end
	local la = s.cf:PointToObjectSpace(a)
	local d = s.cf:PointToObjectSpace(b) - la
	local h = s.half
	local t0, t1 = slab(la.X, d.X, h.X - EPS, 0, 1)
	if not t0 then
		return false
	end
	t0, t1 = slab(la.Y, d.Y, h.Y - EPS, t0, t1)
	if not t0 then
		return false
	end
	t0, t1 = slab(la.Z, d.Z, h.Z - EPS, t0, t1)
	return t0 ~= nil
end

-- Does the segment a -> b pass through any solid (or the ground)?
function Index:Blocked(a: Vector3, b: Vector3): boolean
	local lo = a:Min(b)
	local hi = a:Max(b)
	if lo.Y < 0.1 then
		return true
	end
	local seen = {}
	for x = math.floor(lo.X / CELL), math.floor(hi.X / CELL) do
		for y = math.floor(lo.Y / CELL), math.floor(hi.Y / CELL) do
			for z = math.floor(lo.Z / CELL), math.floor(hi.Z / CELL) do
				local list = self.grid[cellKey(x, y, z)]
				if list then
					for _, s in list do
						if not seen[s] then
							seen[s] = true
							if s.hi.X >= lo.X and s.lo.X <= hi.X and s.hi.Y >= lo.Y and s.lo.Y <= hi.Y and s.hi.Z >= lo.Z and s.lo.Z <= hi.Z and segmentHits(s, a, b) then
								return true
							end
						end
					end
				end
			end
		end
	end
	return false
end

------------------------------------------------------------------------
-- Lift volumes: where a player's root part can be while riding a lift.
------------------------------------------------------------------------
function DirtGen.LiftVolume(lift)
	local r = DirtGen.RootHeight
	return {
		lo = Vector3.new(lift.x - lift.sx / 2 + 1, 1 + r, lift.z - lift.sz / 2 + 1),
		hi = Vector3.new(lift.x + lift.sx / 2 - 1, lift.h + 1 + r, lift.z + lift.sz / 2 - 1),
	}
end

local function clampToVolume(v, p: Vector3): Vector3
	return Vector3.new(math.clamp(p.X, v.lo.X, v.hi.X), math.clamp(p.Y, v.lo.Y, v.hi.Y), math.clamp(p.Z, v.lo.Z, v.hi.Z))
end

-- Can a player whose root is at `root` scrub the spot c (face normal n)?
local function canScrubFrom(index, root: Vector3, c: Vector3, n: Vector3): boolean
	local d = root - c
	local dist = d.Magnitude
	if dist > DirtGen.Reach then
		return false
	end
	local target = c + n * 0.25
	local eye = root + Vector3.new(0, DirtGen.EyeHeight, 0)
	if (eye - c):Dot(n) > 0.1 and not index:Blocked(eye, target) then
		return true
	end
	return d:Dot(n) > 0.15 * dist and not index:Blocked(root, target)
end

local function reachFromVolume(index, v, c: Vector3, n: Vector3): boolean
	local q = clampToVolume(v, c)
	local mid = (v.lo + v.hi) / 2
	local tries = {
		q,
		clampToVolume(v, c + n * 4),
		Vector3.new(mid.X, q.Y, mid.Z),
		clampToVolume(v, Vector3.new(q.X, c.Y - 4, q.Z)),
	}
	for _, p in tries do
		if canScrubFrom(index, p, c, n) then
			return true
		end
	end
	return false
end

local GROUND_DIRS = {}
for k = 0, 7 do
	local a = k * math.pi / 4
	table.insert(GROUND_DIRS, Vector3.new(math.cos(a), 0, math.sin(a)))
end

local function standable(index, root: Vector3): boolean
	return not index:Inside(root) and not index:Inside(root - Vector3.new(0, 2, 0)) and not index:Inside(root + Vector3.new(0, 2, 0))
end

local function reachFromGround(index, c: Vector3, n: Vector3): boolean
	if c.Y > DirtGen.Reach + DirtGen.RootHeight then
		return false
	end
	local r = DirtGen.RootHeight
	local flat = Vector3.new(n.X, 0, n.Z)
	if flat.Magnitude > 0.25 then
		flat = flat.Unit
		for _, back in { 3, 6, 10, 14 } do
			local p = Vector3.new(c.X + flat.X * back, r, c.Z + flat.Z * back)
			if standable(index, p) and canScrubFrom(index, p, c, n) then
				return true
			end
		end
	end
	for _, dir in GROUND_DIRS do
		for _, back in { 5, 9 } do
			local p = Vector3.new(c.X + dir.X * back, r, c.Z + dir.Z * back)
			if standable(index, p) and canScrubFrom(index, p, c, n) then
				return true
			end
		end
	end
	return false
end

------------------------------------------------------------------------
-- Generate. opts = { solids, lifts = { [zone] = lift }, zoneOf = function(spec, normal) -> zone }
-- Returns patches: { zone, partIndex, spec, center, normal, cf, size }
------------------------------------------------------------------------
function DirtGen.Generate(opts)
	local index = DirtGen.NewIndex(opts.solids)
	local volumes = {}
	for zone, lift in opts.lifts do
		volumes[zone] = DirtGen.LiftVolume(lift)
	end
	local patches = {}

	for _, s in opts.solids do
		local spec = s.spec
		if not spec or spec.kind ~= "armor" then
			continue
		end
		local tile = spec.tile or DirtGen.Tile
		local cf, size = s.cf, s.size
		for axisIndex = 1, 3 do
			local uIndex = axisIndex % 3 + 1
			local vIndex = (axisIndex + 1) % 3 + 1
			local du = axisValue(size, uIndex)
			local dv = axisValue(size, vIndex)
			if du < 2 or dv < 2 then
				continue
			end
			local nu = math.max(1, math.floor(du / tile + 0.5))
			local nv = math.max(1, math.floor(dv / tile + 0.5))
			local cu, cv = du / nu, dv / nv
			local uAxis = cf:VectorToWorldSpace(AXES[uIndex])
			local vAxis = cf:VectorToWorldSpace(AXES[vIndex])
			for _, sign in { -1, 1 } do
				local nLocal = AXES[axisIndex] * sign
				local n = cf:VectorToWorldSpace(nLocal)
				if n.Y < -0.55 then
					continue -- faces looking down are hard to see and aim at
				end
				local zone = opts.zoneOf(spec, n)
				local vol = volumes[zone]
				local faceCenter = cf * (nLocal * (axisValue(size, axisIndex) / 2))
				local lift = n * 0.3
				for iu = 1, nu do
					for iv = 1, nv do
						local c = faceCenter + uAxis * (-du / 2 + cu * (iu - 0.5)) + vAxis * (-dv / 2 + cv * (iv - 0.5))
						if c.Y < 0.9 or index:Inside(c + lift) then
							continue
						end
						local covered = 0
						for _, k in CORNERS do
							if index:Inside(c + uAxis * (k[1] * cu * 0.35) + vAxis * (k[2] * cv * 0.35) + lift) then
								covered += 1
							end
						end
						if covered > 1 then
							continue
						end
						if reachFromGround(index, c, n) or (vol and reachFromVolume(index, vol, c, n)) then
							table.insert(patches, {
								zone = zone,
								partIndex = s.index,
								spec = spec,
								center = c,
								normal = n,
								cf = CFrame.fromMatrix(c + n * 0.12, uAxis, n:Cross(uAxis), n),
								size = Vector3.new(cu * 0.94, cv * 0.94, DirtGen.Thickness),
							})
						end
					end
				end
			end
		end
	end
	return patches, index
end

return DirtGen
