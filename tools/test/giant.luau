-- Offline checks of the giant's layout: lifts must not cut through the robot, every zone needs
-- enough reachable dirt, every repair spot must be reachable. Run: lune run tools/test/giant
local Loader = require("./loader")
local roblox = require("@lune/roblox")
local Vector3 = roblox.Vector3
local CFrame = roblox.CFrame

local Rig = Loader.Shared("Rig")
local GiantDef = Loader.Shared("GiantDef")
local DirtGen = Loader.Shared("DirtGen")

local failures = 0
local function check(ok: boolean, msg: string)
	if not ok then
		failures += 1
		print("FAIL: " .. msg)
	end
end
local function fmt(v)
	return string.format("(%.1f, %.1f, %.1f)", v.X, v.Y, v.Z)
end

local pose = GiantDef.Poses.Kneel
local solids, bones = GiantDef.Solids(pose)
print("parts:", #GiantDef.parts, "solids:", #solids)

-- key points
local function at(bone, offset)
	return (bones[bone] * CFrame.new(offset or Vector3.zero)).Position
end
print("hip L", fmt(at("ThighL")), "knee L", fmt(at("ShinL")), "ankle L", fmt(at("FootL")))
print("hip R", fmt(at("ThighR")), "knee R", fmt(at("ShinR")), "ankle R", fmt(at("FootR")))
print("shoulder L", fmt(at("UpperArmL")), "elbow L", fmt(at("ForearmL")), "wrist L", fmt(at("HandL")), "fingers L", fmt(at("HandL", Vector3.new(0, -9, 0))))
print("shoulder R", fmt(at("UpperArmR")), "elbow R", fmt(at("ForearmR")), "wrist R", fmt(at("HandR")), "grip", fmt(at("Sword")))
print("sword tip", fmt(at("Sword", Vector3.new(0, -54, 0))), "head", fmt(at("Head", Vector3.new(0, 9, 1))), "head top", fmt(at("Head", Vector3.new(0, 21, 0))))

-- overall bounds
local index = DirtGen.NewIndex(solids)
local lo, hi = Vector3.new(1e9, 1e9, 1e9), Vector3.new(-1e9, -1e9, -1e9)
for _, s in solids do
	lo = Vector3.new(math.min(lo.X, s.lo.X), math.min(lo.Y, s.lo.Y), math.min(lo.Z, s.lo.Z))
	hi = Vector3.new(math.max(hi.X, s.hi.X), math.max(hi.Y, s.hi.Y), math.max(hi.Z, s.hi.Z))
end
print("bounds", fmt(lo), fmt(hi))

-- lifts: platform + rider space over the whole travel, plus the pylon, must be empty
local function liftBox(lift)
	local pad = 1.5
	local x0, x1 = lift.x - lift.sx / 2, lift.x + lift.sx / 2
	local z0, z1 = lift.z - lift.sz / 2, lift.z + lift.sz / 2
	if lift.pylon == "-X" then
		x0 -= pad
	elseif lift.pylon == "+X" then
		x1 += pad
	elseif lift.pylon == "-Z" then
		z0 -= pad
	else
		z1 += pad
	end
	return x0, x1, 0.5, lift.h + 8, z0, z1
end
for zi, zone in GiantDef.Zones do
	local x0, x1, y0, y1, z0, z1 = liftBox(zone.lift)
	local hits = {}
	local count = 0
	for x = x0, x1, 1 do
		for y = y0, y1, 1 do
			for z = z0, z1, 1 do
				local s = index:Inside(Vector3.new(x, y, z))
				if s and type(s) == "table" then
					count += 1
					local name = if s.spec then s.spec.bone .. "/" .. s.spec.kind else "prop"
					hits[name] = (hits[name] or 0) + 1
				end
			end
		end
	end
	local list = {}
	for k, v in hits do
		table.insert(list, k .. "=" .. v)
	end
	check(count == 0, string.format("lift %d %s collides: %s", zi, zone.id, table.concat(list, ", ")))
end

-- dirt
local lifts = {}
for zi, zone in GiantDef.Zones do
	lifts[zi] = zone.lift
end
local t0 = os.clock()
local patches = DirtGen.Generate({ solids = solids, lifts = lifts, zoneOf = GiantDef.ZoneOf })
local elapsed = os.clock() - t0
local perZone = {}
for _, p in patches do
	perZone[p.zone] = (perZone[p.zone] or 0) + 1
end
print(string.format("patches: %d in %.2fs", #patches, elapsed))
for zi, zone in GiantDef.Zones do
	local n = perZone[zi] or 0
	print(string.format("  zone %d %-9s %3d patches", zi, zone.id, n))
	check(n >= 18, "zone " .. zone.id .. " has only " .. n .. " patches")
end

-- repair sockets: reachable from the zone's lift or the ground (prompt distance 16)
for i, spec in GiantDef.parts do
	if spec.kind == "socket" then
		local p = (bones[spec.bone] * spec.cf).Position
		local zone = GiantDef.Zones[spec.zone]
		local v = DirtGen.LiftVolume(zone.lift)
		local q = Vector3.new(math.clamp(p.X, v.lo.X, v.hi.X), math.clamp(p.Y, v.lo.Y, v.hi.Y), math.clamp(p.Z, v.lo.Z, v.hi.Z))
		local fromLift = (q - p).Magnitude
		local fromGround = if p.Y < 14 then 0 else math.huge
		print(string.format("  socket zone %d %-9s at %s: %.1f from lift", spec.zone, zone.id, fmt(p), fromLift))
		check(math.min(fromLift, fromGround) <= 14, "socket of zone " .. zone.id .. " is out of reach")
	end
end

-- sanity of other poses: nothing goes far underground
for name, p in GiantDef.Poses do
	local b = Rig.Solve(GiantDef, p)
	local lowest = math.huge
	for _, spec in GiantDef.parts do
		if spec.bone ~= "Sword" then
			lowest = math.min(lowest, (b[spec.bone] * spec.cf).Position.Y)
		end
	end
	print(string.format("pose %-7s lowest part centre y=%.1f  head=%s  grip=%s", name, lowest, fmt((b.Head * CFrame.new(0, 9, 1)).Position), fmt(b.Sword.Position)))
end

print(if failures == 0 then "ALL OK" else failures .. " FAILURES")
