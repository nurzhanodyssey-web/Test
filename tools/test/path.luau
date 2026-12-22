-- Can people walk where they have to? A flood fill over the solid parts of both maps:
-- the street of the chase, every lift of the giant, the squares and stalls of the lobby.
--   lune run tools/test/path [-v]
local process = require("@lune/process")
local roblox = require("@lune/roblox")
local Mock = require("./mock")
local V3 = roblox.Vector3
local verbose = table.find(process.args, "-v") ~= nil

local mode = if table.find(process.args, "lobby") then "lobby" else "world"
local ok = true
local function check(cond, text: string)
	if not cond then
		ok = false
	end
	if not cond or verbose then
		print((if cond then "  ok   " else "FAIL ") .. text)
	end
end

Mock.Setup({ world = mode == "world" })
Mock.Players.CharacterAutoLoads = false
Mock.Run(Mock.TestScript(string.format(
	[[
	local Net = require(game:GetService("ReplicatedStorage").Shared.Net)
	Net.Create(Net.Names)
	require(game:GetService("ServerScriptService").Server.%s).Start()
]],
	if mode == "world" then "WorldServer" else "LobbyServer"
)))
Mock.Wait(1)

-- the highest thing one can stand on in a column, and whether a body fits above it.
-- STEP: what a character climbs without jumping; JUMP: with a jump.
local STEP, JUMP, BODY = 2.2, 6.5, 5
local function build(x0: number, x1: number, z0: number, z1: number)
	local grid = { x0 = x0, z0 = z0, nx = math.floor(x1 - x0), nz = math.floor(z1 - z0), solids = {} }
	for _, p in Mock.workspace:GetDescendants() do
		if p:IsA("BasePart") and p.CanCollide and not p:IsA("Terrain") then
			local cf, s = p.CFrame, p.Size
			local r, u, l = cf.RightVector, cf.UpVector, cf.LookVector
			local hx = (math.abs(r.X) * s.X + math.abs(u.X) * s.Y + math.abs(l.X) * s.Z) / 2
			local hy = (math.abs(r.Y) * s.X + math.abs(u.Y) * s.Y + math.abs(l.Y) * s.Z) / 2
			local hz = (math.abs(r.Z) * s.X + math.abs(u.Z) * s.Y + math.abs(l.Z) * s.Z) / 2
			local c = cf.Position
			if c.Y - hy < 9 and c.Y + hy > -1 and c.X + hx > x0 and c.X - hx < x1 and c.Z + hz > z0 and c.Z - hz < z1 then
				-- inside test in the part's own space (boxes; good enough for wedges and cylinders)
				for ix = math.max(0, math.floor(c.X - hx - x0)), math.min(grid.nx - 1, math.ceil(c.X + hx - x0)) do
					for iz = math.max(0, math.floor(c.Z - hz - z0)), math.min(grid.nz - 1, math.ceil(c.Z + hz - z0)) do
						local key = ix * 10000 + iz
						local x, z = x0 + ix + 0.5, z0 + iz + 0.5
						-- the vertical span of the part over this point
						local low, high = nil, nil
						for y = c.Y - hy, c.Y + hy + 0.01, math.max(0.25, hy / 12) do
							local d = V3.new(x, y, z) - c
							if math.abs(d:Dot(r)) <= s.X / 2 + 0.45 and math.abs(d:Dot(u)) <= s.Y / 2 + 0.05 and math.abs(d:Dot(l)) <= s.Z / 2 + 0.45 then
								low = low or y
								high = y
							end
						end
						if low then
							grid.solids[key] = grid.solids[key] or {}
							table.insert(grid.solids[key], { low, high, p })
						end
					end
				end
			end
		end
	end
	-- floors of a column where a body fits
	function grid.Floors(ix: number, iz: number)
		local list = grid.solids[ix * 10000 + iz] or {}
		local floors = {}
		for _, a in list do
			local y = a[2]
			if y < 7 then
				local free = true
				for _, b in list do
					if b ~= a and b[1] < y + BODY and b[2] > y + 0.15 then
						free = false
						break
					end
				end
				if free then
					table.insert(floors, y)
				end
			end
		end
		return floors
	end
	return grid
end

-- flood fill; width = how many studs must be free on each side
local function reach(grid, sx: number, sz: number, climb: number)
	local floors = {}
	local function at(ix, iz)
		local key = ix * 10000 + iz
		if floors[key] == nil then
			floors[key] = grid.Floors(ix, iz)
		end
		return floors[key]
	end
	local seen, queue = {}, {}
	local ix, iz = math.floor(sx - grid.x0), math.floor(sz - grid.z0)
	local first = at(ix, iz)
	table.sort(first)
	assert(first[1], "the start is blocked")
	seen[ix * 10000 + iz] = first[1]
	table.insert(queue, { ix, iz, first[1] })
	local head = 1
	while queue[head] do
		local c = queue[head]
		head += 1
		for _, d in { { 1, 0 }, { -1, 0 }, { 0, 1 }, { 0, -1 } } do
			local nx, nz = c[1] + d[1], c[2] + d[2]
			local key = nx * 10000 + nz
			if nx >= 0 and nz >= 0 and nx < grid.nx and nz < grid.nz and not seen[key] then
				for _, y in at(nx, nz) do
					if y - c[3] <= climb then
						seen[key] = y
						table.insert(queue, { nx, nz, y })
						break
					end
				end
			end
		end
	end
	return seen
end

if mode == "world" then
	local L = Mock.RequireShared("WorldLayout")
	local GiantDef = Mock.RequireShared("GiantDef")
	-- the street, without a single jump
	local grid = build(-L.StreetHalfWidth, L.StreetHalfWidth, L.GateZ - 6, L.StreetSpawn.Z + 12)
	local seen = reach(grid, L.StreetSpawn.X, L.StartLineZ - 4, STEP) -- the start gate opens later
	local narrow, narrowZ = math.huge, 0
	local blockedCentre = {}
	for z = L.GateZ + 1, L.StartLineZ - 4, 1 do
		local iz = math.floor(z - grid.z0)
		local best, run = 0, 0
		for ix = 0, grid.nx - 1 do
			if seen[ix * 10000 + iz] then
				run += 1
				best = math.max(best, run)
			else
				run = 0
			end
		end
		if best < narrow then
			narrow, narrowZ = best, z
		end
		if not seen[math.floor(-grid.x0) * 10000 + iz] then
			table.insert(blockedCentre, z)
		end
	end
	check(narrow >= 6, string.format("the street is free: the narrowest lane is %d studs at z %d", narrow, narrowZ))
	if verbose then
		print("  the middle of the street is blocked at " .. #blockedCentre .. " of " .. (L.StartLineZ - L.GateZ) .. " studs")
	end
	-- the plaza: from the spawn to every lift
	local plaza = build(-90, 90, -90, 108)
	local seenPlaza = reach(plaza, L.PlazaSpawn.X, L.PlazaSpawn.Z, STEP)
	for i, zone in GiantDef.Zones do
		local lift = zone.lift
		local near = false
		for ix = math.floor(lift.x - lift.sx / 2 - 3 - plaza.x0), math.ceil(lift.x + lift.sx / 2 + 3 - plaza.x0) do
			for iz = math.floor(lift.z - lift.sz / 2 - 3 - plaza.z0), math.ceil(lift.z + lift.sz / 2 + 3 - plaza.z0) do
				if seenPlaza[ix * 10000 + iz] then
					near = true
				end
			end
		end
		check(near, "zone " .. i .. ": one can walk to the lift")
	end
else
	local L = Mock.RequireShared("LobbyLayout")
	local grid = build(-60, 60, -80, 80)
	local seen = reach(grid, L.Spawn.X, L.Spawn.Z, STEP)
	local function reached(x: number, z: number, near: number): boolean
		for dx = -near, near do
			for dz = -near, near do
				if seen[math.floor(x + dx - grid.x0) * 10000 + math.floor(z + dz - grid.z0)] then
					return true
				end
			end
		end
		return false
	end
	for _, x in { -L.PadX, L.PadX } do
		for i, z in L.PadZ do
			check(reached(x, z, 1), string.format("square at %d, %d can be entered", x, z))
		end
	end
	for _, d in Mock.workspace:GetDescendants() do
		if d:IsA("ProximityPrompt") and d.Parent then
			local at = if d.Parent:IsA("Attachment") then d.Parent.WorldPosition else d.Parent.CFrame.Position
			check(reached(at.X, at.Z, math.floor(d.MaxActivationDistance * 0.7)), "prompt " .. d.ObjectText .. " / " .. d.ActionText .. " can be reached")
		end
	end
end

ok = Mock.Summary() and ok
print(if ok then "ALL OK" else "FAILED")
process.exit(if ok then 0 else 1)
