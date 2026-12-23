--!nonstrict
-- The robots move here, on the client: the giant (from the moment it wakes up), the monster
-- (follows its attributes) and the little cleaning drones around the players.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local GiantDef = require(Shared.GiantDef)
local Monsters = require(Shared.Monsters)
local Rig = require(Shared.Rig)
local Cam = require(script.Parent.Cam)
local Effects = require(script.Parent.Effects)
local Sounds = require(script.Parent.Sounds)

local Puppets = {}

local V = Vector3.new
local R = Rig.Rot
local rgb = Color3.fromRGB
local M = Enum.Material

local function serverTime(): number
	return Workspace:GetServerTimeNow()
end

------------------------------------------------------------------------
-- The monster (the model is called "Hunter"; which one it is says its attribute Kind)
------------------------------------------------------------------------
local hunter = {
	model = nil,
	puppet = nil,
	def = Monsters.Get(1),
	scale = 1,
	size = 1, -- its height compared with the first drawing: distances of jumps and falls
	pos = V(0, 0, 0),
	yaw = math.pi,
	phase = 0,
	anim = "",
	bones = nil,
	shown = false,
}
Puppets.hunter = hunter

local function hunterPose(name: string, t: number, root: CFrame)
	local def, scale, k0 = hunter.def, hunter.scale, hunter.size
	local function get(pose: string, at: CFrame?)
		return def.Pose(pose, at or root, scale)
	end
	local stand = get("Stand")
	if name == "Rise" then
		-- climbs out of the ground, hands first
		local k = Rig.Ease(t / 2.1)
		local r = root * CFrame.new(0, -92 * k0 * (1 - k), 0) * R(-16 * (1 - k), 0, 0)
		return Rig.Lerp(get("Roar", r), get("Stand", r), k * k)
	elseif name == "Roar" then
		local k = Rig.Ease(t / 0.4) * (1 - Rig.Ease((t - 2.3) / 0.5))
		local shiver = math.sin(t * 46) * 1.7 * k
		return Rig.Offset(Rig.Lerp(stand, get("Roar"), k), {
			Head = R(shiver, shiver * 0.6, 0),
			Torso = R(shiver * 0.4, 0, 0),
			ArmL = R(0, 0, shiver),
			ArmR = R(0, 0, -shiver),
		})
	elseif name == "Run" then
		return Rig.Offset(get("Stand", root * CFrame.new(0, (-0.8 - math.abs(math.cos(hunter.phase)) * 1.6) * k0, 0)), def.RunOffsets(hunter.phase))
	elseif name == "Windup" then
		-- slowly, slowly... and a tremble before the hit
		return Rig.Offset(Rig.Lerp(stand, get("SwipeA"), Rig.Ease(t / 0.8)), { Head = R(0, 0, math.sin(t * 34) * 2 * math.clamp(t - 0.5, 0, 1)) })
	elseif name == "Swipe" then
		if t < 0.26 then
			return Rig.Lerp(get("SwipeA"), get("SwipeB"), Rig.Ease(t / 0.26))
		end
		return Rig.Lerp(get("SwipeB"), stand, Rig.Ease((t - 0.55) / 0.6))
	elseif name == "Stomp" then
		if t < 0.42 then
			return Rig.Lerp(stand, get("Stomp"), Rig.Ease(t / 0.42))
		end
		return Rig.Lerp(get("Stomp"), get("Stand", root * CFrame.new(0, -2.4 * k0 * (1 - Rig.Ease((t - 0.7) / 0.6)), 0)), Rig.Ease((t - 0.42) / 0.13))
	elseif name == "Beam" then
		local k = Rig.Ease(t / 0.8) * (1 - Rig.Ease((t - 2) / 0.5))
		local kick = if t > 1.4 and t < 2 then math.sin(t * 60) * 1.2 - 4 else 0
		return Rig.Offset(Rig.Lerp(stand, get("Beam"), k), { Head = R(kick, 0, 0), Torso = R(kick * 0.5, 0, 0) })
	elseif name == "Stagger" then
		local k = Rig.Ease(t / 0.22) * (1 - Rig.Ease((t - 1.8) / 0.5))
		return Rig.Offset(get("Stand", root * CFrame.new(0, -2 * k0 * k, -5 * k0 * k) * R(-9 * k, 0, 0)), {
			Head = R(-24 * k, math.sin(t * 5) * 16 * k, math.sin(t * 7) * 12 * k),
			Torso = R(-12 * k, math.sin(t * 4) * 8 * k, 0),
			ArmL = R(-22 * k, 0, -36 * k),
			ArmR = R(-22 * k, 0, 36 * k),
		})
	elseif name == "Fall" then
		-- the legs give in, then it drops on its back
		local a = Rig.Ease(t / 0.9)
		local b = Rig.Ease((t - 0.9) / 1)
		local r = root * CFrame.new(0, (-13 * a - 13 * b) * k0, -20 * b * k0) * R(-(def.FallTilt or 78) * b, 0, 6 * b)
		return Rig.Offset(get("Stand", r), def.FallOffsets(a, b))
	end
	return stand
end

-- The client starts the wind-up before the server's "Swipe".
function Puppets.Windup(seconds: number)
	hunter.windup = os.clock()
	hunter.windupEnd = os.clock() + seconds
end
function Puppets.HunterBone(name: string): CFrame
	local bones = hunter.bones
	return if bones then bones[name] or bones.Pelvis else CFrame.new(hunter.pos)
end
local function hunterPoint(p): Vector3
	return (Puppets.HunterBone(p[1]) * CFrame.new(p[2] * hunter.scale)).Position
end
function Puppets.HunterEye(): Vector3
	return hunterPoint(hunter.def.Eye)
end
function Puppets.HunterChest(): Vector3
	return hunterPoint(hunter.def.Chest)
end

local function bindHunter()
	local world = Workspace:FindFirstChild("World")
	local model = world and world:FindFirstChild("Hunter")
	if not model or #model:GetChildren() < (model:GetAttribute("Parts") or math.huge) then
		return false
	end
	hunter.model = model
	hunter.def = Monsters.Get(model:GetAttribute("Kind"))
	hunter.puppet = Rig.Bind(hunter.def, model)
	hunter.scale = model:GetAttribute("HScale") or 1
	return true
end

local function updateHunter(dt: number)
	if not hunter.puppet and not bindHunter() then
		return
	end
	local m = hunter.model
	local def = hunter.def
	local anim = m:GetAttribute("HAnim")
	local goal = V(m:GetAttribute("HX"), 0, m:GetAttribute("HZ"))
	local want = m:GetAttribute("HScale") or 1
	if anim == "Hidden" then
		hunter.scale = want
		if hunter.shown then
			hunter.shown = false
			hunter.anim = "Hidden"
			hunter.pose = nil
			hunter.puppet.Apply(def.Pose("Stand", CFrame.new(0, -140, 700)))
		end
		return
	end
	hunter.scale += math.clamp(want - hunter.scale, -dt * 0.3, dt * 0.3)
	local scale = hunter.scale
	hunter.size = scale * def.RootHeight / 33.8
	local t = serverTime() - (m:GetAttribute("HAnimStart") or 0)
	if not hunter.shown or (goal - hunter.pos).Magnitude > 60 or (hunter.snap or 0) > os.clock() then
		hunter.pos = goal
		hunter.yaw = m:GetAttribute("HYaw")
		if not hunter.shown then
			hunter.scale = want
		end
		hunter.shown = true
	end
	-- the server moves it 10 times a second: glide between the points
	local before = hunter.pos
	hunter.pos = hunter.pos:Lerp(goal, 1 - math.exp(-9 * dt))
	local moved = (hunter.pos - before).Magnitude
	local turn = (m:GetAttribute("HYaw") - hunter.yaw + math.pi) % (2 * math.pi) - math.pi
	hunter.yaw += turn * math.min(1, dt * 5)

	local name = anim
	if anim == "Run" then
		-- the legs stop when it stops
		local old = hunter.phase
		hunter.phase += moved / (def.Step * scale) * math.pi
		hunter.speed = (hunter.speed or 0) + (moved / math.max(dt, 1e-3) - (hunter.speed or 0)) * math.min(1, dt * 6)
		if hunter.speed < 1.5 then
			name = "Stand"
		elseif math.floor(old / math.pi + 0.5) ~= math.floor(hunter.phase / math.pi + 0.5) then
			hunter.step = (hunter.step or 0) % #def.Feet + 1
			local foot = Puppets.HunterBone(def.Feet[hunter.step]).Position
			local at = V(foot.X, 0.5, foot.Z)
			Effects.Burst("dust", at, 9)
			Cam.Shake(0.34, at, 210)
			Sounds.Play("Step", { at = at, near = 40, far = 420 })
		end
	elseif hunter.windupEnd and os.clock() < hunter.windupEnd and anim ~= "Swipe" then
		name = "Windup"
		t = os.clock() - hunter.windup
	end
	if name ~= hunter.anim then
		hunter.anim = name
		hunter.from = hunter.pose
		hunter.blend = 0
	end
	local root = CFrame.new(hunter.pos + V(0, def.RootHeight * scale, 0)) * CFrame.Angles(0, hunter.yaw, 0)
	if name == "Stand" then
		root *= CFrame.new(0, (math.sin(os.clock() * 1.6) * 0.5 - 0.5) * scale, 0)
	end
	local pose = hunterPose(name, math.max(0, t), root)
	if hunter.from then
		hunter.blend += dt / 0.18
		if hunter.blend >= 1 or name == "Rise" then
			hunter.from = nil
		else
			hunter.from.root = root
			pose = Rig.Lerp(hunter.from, pose, Rig.Ease(hunter.blend))
		end
	end
	hunter.pose = pose
	local camera = Workspace.CurrentCamera
	if camera and (camera.CFrame.Position - hunter.pos).Magnitude > 900 then
		return
	end
	hunter.bones = hunter.puppet.Apply(pose, scale)
end

------------------------------------------------------------------------
-- Giant
------------------------------------------------------------------------
local giant = { puppet = nil, bones = nil, action = nil, start = 0, rate = 1, hit = 0, pos = V(0, 0, 0), yaw = 0, phase = 0, walk = 0, block = 0 }
Puppets.giant = giant
local POSES = GiantDef.Poses

local function bindGiant(): boolean
	local world = Workspace:FindFirstChild("World")
	local model = world and world:FindFirstChild("Giant")
	if not model then
		return false
	end
	giant.model = model
	giant.puppet = Rig.Bind(GiantDef, model)
	return true
end

-- name = Kneel | Awaken | Stand | Fight | Cheer | Defeat
-- from = jump to this second of the movement at once, rate = its speed (both for the trailer)
function Puppets.Giant(name: string, from: number?, rate: number?)
	if not giant.puppet then
		bindGiant()
	end
	giant.action = name
	giant.rate = rate or 1
	giant.start = os.clock() - (from or 0) / giant.rate
	giant.from = if from then nil else giant.pose
end
-- a blow: the giant staggers
function Puppets.GiantStagger(strength: number?)
	giant.hit = os.clock()
	giant.hitPower = strength or 1
end
function Puppets.GiantPunch(hand: string)
	giant.punch = { hand = hand, start = os.clock() }
end
function Puppets.GiantLaser()
	giant.laser = os.clock()
end
-- Both robots jump to where the server has them (for a cut).
function Puppets.Snap(seconds: number?)
	hunter.snap = os.clock() + (seconds or 0.5)
	giant.snap = hunter.snap
end
function Puppets.GiantBone(name: string): CFrame
	local bones = giant.bones or Rig.Solve(GiantDef, POSES.Kneel)
	return bones[name]
end
function Puppets.GiantEyes(): Vector3
	return (Puppets.GiantBone("Head") * CFrame.new(0, 9.6, 12)).Position
end

local function giantPose(t: number)
	local a = giant.action
	local ease = Rig.Ease
	if a == "Awaken" then
		-- 0-2: the lens lights up, 2-4.6: gets up from the knee, 4.6-6.4: stands and roars
		if t < 2 then
			return Rig.Offset(POSES.Kneel, { Head = R(-16 * ease(t / 1.6), math.sin(t * 9) * 1.2, 0) })
		elseif t < 4.6 then
			return Rig.Lerp(Rig.Offset(POSES.Kneel, { Head = R(-16, 0, 0) }), POSES.Rise, ease((t - 2) / 2.6))
		elseif t < 6.4 then
			return Rig.Lerp(POSES.Rise, POSES.Stand, ease((t - 4.6) / 1.8))
		end
		local k = ease((t - 6.4) / 0.6) * (1 - ease((t - 8.6) / 0.8))
		return Rig.Offset(Rig.Lerp(POSES.Stand, POSES.Roar, k), { Head = R(math.sin(t * 44) * 1.4 * k, 0, 0) })
	elseif a == "Fight" then
		local pose = Rig.Lerp(POSES.Guard, POSES.Block, ease(giant.block))
		local now = os.clock()
		local p = giant.punch
		if p then
			local s = now - p.start
			if s > 0.6 then
				giant.punch = nil
			else
				local k = if s < 0.18 then (s / 0.18) ^ 2 elseif s < 0.28 then 1 else 1 - ease((s - 0.28) / 0.32)
				pose = Rig.Lerp(pose, if p.hand == "L" then POSES.PunchL else POSES.PunchR, k)
			end
		end
		if giant.laser then
			local s = now - giant.laser
			if s > 1.5 then
				giant.laser = nil
			else
				pose = Rig.Lerp(pose, POSES.Laser, ease(s / 0.35) * (1 - ease((s - 1.15) / 0.35)))
			end
		end
		return pose
	elseif a == "Cheer" then
		return Rig.Lerp(POSES.Stand, POSES.Roar, ease(t / 0.9))
	elseif a == "Defeat" then
		return Rig.Lerp(POSES.Stand, Rig.Offset(POSES.Rise, { Head = R(26, 0, 0), Torso = R(10, 0, 0) }), ease(t / 1.8))
	elseif a == "Kneel" then
		return POSES.Kneel
	end
	return POSES.Stand
end

-- walks where the pilots drive it
local function driveGiant(dt: number)
	local goal = V(ReplicatedStorage:GetAttribute("GX") or 0, 0, ReplicatedStorage:GetAttribute("GZ") or 0)
	local yaw = ReplicatedStorage:GetAttribute("GYaw") or 0
	giant.block += math.clamp((if ReplicatedStorage:GetAttribute("GBlock") then 1 else 0) - giant.block, -dt * 6, dt * 6)
	if (giant.snap or 0) > os.clock() then
		giant.pos, giant.yaw, giant.walk = goal, yaw, 0
		return
	end
	local before = giant.pos
	giant.pos = giant.pos:Lerp(goal, 1 - math.exp(-8 * dt))
	giant.yaw += ((yaw - giant.yaw + math.pi) % (2 * math.pi) - math.pi) * math.min(1, dt * 5)
	local moved = (giant.pos - before).Magnitude
	local speed = moved / math.max(dt, 1e-3)
	giant.walk += (math.clamp(speed / 16, 0, 1) - giant.walk) * math.min(1, dt * 6)
	local old = giant.phase
	giant.phase += moved / 19 * math.pi
	if giant.walk > 0.15 and math.floor(old / math.pi) ~= math.floor(giant.phase / math.pi) then
		local foot = Puppets.GiantBone(if math.floor(giant.phase / math.pi) % 2 == 0 then "FootL" else "FootR").Position
		Effects.Burst("dust", V(foot.X, 1, foot.Z), 10)
		Cam.Shake(0.2)
		Sounds.Play("Step", { pitch = 0.7, volume = 1.2 })
	end
end

local function updateGiant(dt: number)
	if not giant.puppet or not giant.action then
		return
	end
	local t = (os.clock() - giant.start) * giant.rate
	driveGiant(dt)
	local pose = giantPose(t)
	if giant.from and t < 0.25 then
		pose = Rig.Lerp(giant.from, pose, Rig.Ease(t / 0.25))
	end
	-- breathing and the stagger after a blow
	local breathe = math.sin(os.clock() * 1.5)
	local extra = { Torso = R(breathe * 0.7, 0, 0), UpperArmL = R(0, 0, -breathe * 0.8), Head = R(breathe * 0.9, 0, 0) }
	local h = os.clock() - giant.hit
	if h < 0.9 then
		local k = math.sin(math.min(1, h / 0.9) * math.pi) * (1 - h / 0.9) * 2 * (giant.hitPower or 1)
		extra.Torso = R(-13 * k, 5 * k, 0)
		extra.Head = R(-10 * k, 0, 6 * k)
	end
	if giant.walk > 0.01 then
		local s, c, w = math.sin(giant.phase), math.cos(giant.phase), giant.walk
		extra.ThighL = R(-s * 22 * w, 0, 0)
		extra.ShinL = R(math.max(0, c) * 26 * w, 0, 0)
		extra.ThighR = R(s * 22 * w, 0, 0)
		extra.ShinR = R(math.max(0, -c) * 26 * w, 0, 0)
		pose = { root = pose.root * CFrame.new(0, (math.abs(c) - 1) * 2 * w, 0) * R(0, 0, s * 1.6 * w), rot = pose.rot }
	end
	if giant.action ~= "Kneel" and (giant.action ~= "Awaken" or t > 5) then
		pose = Rig.Offset(pose, extra)
	end
	giant.pose = pose
	-- poses are drawn at the origin; giant.from must stay there too
	giant.bones = giant.puppet.Apply({ root = CFrame.new(giant.pos) * CFrame.Angles(0, giant.yaw, 0) * pose.root, rot = pose.rot })
end

------------------------------------------------------------------------
-- Drones: every player has as many as the "Drones" attribute says (up to a few are drawn)
------------------------------------------------------------------------
local drones = {} -- [player] = list of { parts, offsets, pos }

local function newDrone(color: Color3)
	local d = { parts = {}, offsets = {}, pos = nil, seed = math.random() * 10 }
	local function add(shape, size: Vector3, cf: CFrame, c: Color3, material)
		local p = Instance.new("Part")
		p.Shape = shape
		p.Size = size
		p.Anchored = true
		p.CanCollide = false
		p.CanTouch = false
		p.CanQuery = false
		p.CastShadow = false
		p.TopSurface = Enum.SurfaceType.Smooth
		p.BottomSurface = Enum.SurfaceType.Smooth
		p.Color = c
		p.Material = material
		p.Parent = Effects.folder
		table.insert(d.parts, p)
		table.insert(d.offsets, cf)
	end
	add(Enum.PartType.Ball, V(1, 1, 1), CFrame.identity, rgb(226, 232, 242), M.SmoothPlastic)
	add(Enum.PartType.Ball, V(0.5, 0.5, 0.5), CFrame.new(0, 0, -0.34), color, M.Neon)
	add(Enum.PartType.Block, V(2.1, 0.12, 0.3), CFrame.new(0, 0.42, 0), rgb(56, 62, 80), M.Metal)
	for _, s in { -1, 1 } do
		add(Enum.PartType.Cylinder, V(0.1, 0.9, 0.9), CFrame.new(s * 1, 0.55, 0) * CFrame.Angles(0, 0, math.pi / 2), color, M.Neon)
	end
	return d
end

local function updateDrones(dt: number)
	local parts, frames = {}, {}
	local me = Players.LocalPlayer
	for _, player in Players:GetPlayers() do
		local list = drones[player]
		if not list then
			list = {}
			drones[player] = list
		end
		local want = math.min(player:GetAttribute("Drones") or 0, if player == me then 6 else 3)
		while #list < want do
			table.insert(list, newDrone(rgb(255, 190, 110)))
		end
		while #list > want do
			for _, p in table.remove(list).parts do
				p:Destroy()
			end
		end
		local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
		if root then
			local base = (root :: BasePart).Position
			for i, d in list do
				local a = os.clock() * 0.7 + i / math.max(1, #list) * math.pi * 2
				local goal = base + V(math.cos(a) * 4.6, 3.6 + math.sin(os.clock() * 2 + d.seed) * 0.6, math.sin(a) * 4.6)
				if d.work and os.clock() < d.workEnd then
					goal = goal:Lerp(d.work, 0.45)
				else
					d.work = nil
				end
				if not d.pos or (d.pos - goal).Magnitude > 60 then
					d.pos = goal
				end
				d.pos = d.pos:Lerp(goal, math.min(1, dt * 5))
				local look = d.work or (d.pos + V(-math.sin(a), 0, math.cos(a)))
				local cf = if (look - d.pos).Magnitude > 0.1 then CFrame.lookAt(d.pos, look) else CFrame.new(d.pos)
				for k, p in d.parts do
					table.insert(parts, p)
					table.insert(frames, cf * d.offsets[k])
				end
			end
		end
	end
	if #parts > 0 then
		Workspace:BulkMoveTo(parts, frames, Enum.BulkMoveMode.FireCFrameChanged)
	end
end

-- drone number i of a player shoots at a point
function Puppets.DroneShot(player: Player, i: number, pos: Vector3)
	local list = drones[player]
	if not list or #list == 0 then
		return
	end
	local d = list[(i - 1) % #list + 1]
	d.work = pos
	d.workEnd = os.clock() + 0.7
	if d.pos then
		Effects.Ray(d.pos, pos, rgb(255, 214, 150), 0.22, 0.28)
		Effects.Burst("nano", pos, 3)
	end
end

-- Puts both robots into their pose now, not in the next frame (for a cut in the trailer).
function Puppets.Refresh()
	updateHunter(1 / 60)
	updateGiant(1 / 60)
end

function Puppets.Start()
	Players.PlayerRemoving:Connect(function(player)
		for _, d in drones[player] or {} do
			for _, p in d.parts do
				p:Destroy()
			end
		end
		drones[player] = nil
		Effects.Forget(player)
	end)
	if ReplicatedStorage:GetAttribute("GiantAwake") then
		Puppets.Giant("Stand") -- joined late
	end
	RunService.RenderStepped:Connect(function(dt)
		dt = math.min(dt, 0.1)
		updateHunter(dt)
		updateGiant(dt)
		updateDrones(dt)
	end)
end

return Puppets
