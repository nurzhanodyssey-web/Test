--!nonstrict
-- A world on the client: aiming and scrubbing, hints, reactions to everything the server reports.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Config = require(Shared.Config)
local GiantDef = require(Shared.GiantDef)
local Net = require(Shared.Net)
local L = require(Shared.WorldLayout)
local Ambient = require(script.Parent.Ambient)
local Cam = require(script.Parent.Cam)
local Cinematics = require(script.Parent.Cinematics)
local Controls = require(script.Parent.Controls)
local Effects = require(script.Parent.Effects)
local Hud = require(script.Parent.Hud)
local Puppets = require(script.Parent.Puppets)
local Sounds = require(script.Parent.Sounds)
local Trailer = require(script.Parent.Trailer)
local Travel = require(script.Parent.Travel)
local UI = require(script.Parent.UIKit)
local Windows = require(script.Parent.Windows)
local WorldUI = require(script.Parent.WorldUI)

local WorldClient = {}

local V = Vector3.new
local C = UI.C
local UP = V(0, 1, 0)
local player = Players.LocalPlayer

local function attr(name: string)
	return ReplicatedStorage:GetAttribute(name)
end
local function rootOf(): BasePart?
	local c = player.Character
	local hum = c and c:FindFirstChildOfClass("Humanoid")
	local root = c and c:FindFirstChild("HumanoidRootPart")
	if hum and root and hum.Health > 0 then
		return root
	end
	return nil
end

------------------------------------------------------------------------
-- Dirt of the current zone
------------------------------------------------------------------------
local patches, patchZone, collected = {}, 0, 0
local function collect(zone: number)
	patches, patchZone, collected = {}, zone, os.clock()
	local world = Workspace:FindFirstChild("World")
	local dirt = world and world:FindFirstChild("Dirt")
	if not dirt then
		patchZone = 0
		return
	end
	for _, p in dirt:GetChildren() do
		if p:GetAttribute("Zone") == zone then
			table.insert(patches, p)
		end
	end
end

------------------------------------------------------------------------
-- Aiming: the best target near the pointer (mouse) or the middle of the screen (touch, gamepad)
------------------------------------------------------------------------
local aim = { target = nil, inRange = false, pos = nil, nearest = nil }

local function pointer(): (Vector3, Vector3, boolean)
	local camera = Workspace.CurrentCamera
	local kind = UserInputService:GetLastInputType()
	local free = UI.Touch or kind == Enum.UserInputType.Touch or kind == Enum.UserInputType.Gamepad1
	local point
	if free then
		point = camera.ViewportSize * Vector2.new(0.5, 0.45)
	else
		point = UserInputService:GetMouseLocation()
	end
	local ray = camera:ViewportPointToRay(point.X, point.Y)
	return ray.Origin, ray.Direction.Unit, free
end

-- lower = better. from = the camera
local function score(pos: Vector3, normal: Vector3?, origin: Vector3, direction: Vector3): number
	local to = pos - origin
	local d = to.Magnitude
	if d < 0.1 then
		return math.huge
	end
	local angle = math.acos(math.clamp(to:Dot(direction) / d, -1, 1))
	if normal and normal:Dot(to) > 0 then
		angle = angle * 1.6 + 0.25 -- turned away from us
	end
	return angle
end

local function findTarget()
	aim.target, aim.inRange, aim.nearest = nil, false, nil
	local root = rootOf()
	local run = WorldUI.run
	if not root or not run then
		return
	end
	local phase = attr("Phase")
	local origin, direction, free = pointer()
	local me = root.Position
	if phase == "Clean" and attr("ZoneState") == "dirty" then
		local zone = attr("Zone")
		if patchZone ~= zone or os.clock() - collected > 5 then
			collect(zone) -- again now and then: on a slow connection some of the dirt comes late
		end
		local range = run.stats.range + 3
		local best, bestScore = nil, if free then math.huge else 0.62
		local far, farScore = nil, 0.3
		local close, closeD = nil, math.huge
		for i = #patches, 1, -1 do
			local p = patches[i]
			if not p.Parent then
				table.remove(patches, i)
				continue
			end
			local cf = p.CFrame
			local pos = cf.Position
			local d = (pos - me).Magnitude
			local s = score(pos, cf.RightVector, origin, direction)
			if d <= range then
				if free then
					s = s * 0.6 + d / range * 0.5
				end
				if s < bestScore then
					best, bestScore = p, s
				end
			elseif s < farScore then
				far, farScore = p, s
			end
			if d < closeD then
				close, closeD = p, d
			end
		end
		aim.target = best or far
		aim.inRange = best ~= nil
		aim.nearest = close
		aim.nearestDistance = closeD
	elseif phase == "Boss" then
		local hunter = Puppets.hunter
		if not hunter.weak then
			return
		end
		local flat = V(hunter.pos.X - me.X, 0, hunter.pos.Z - me.Z).Magnitude
		local best, bestScore = nil, if free then math.huge else 0.7
		for _, p in hunter.weak do
			local s = score(p.CFrame.Position, nil, origin, direction)
			if s < bestScore then
				best, bestScore = p, s
			end
		end
		aim.target = best
		aim.inRange = best ~= nil and flat <= run.stats.range + 29
	end
end

-- a ring on the target with the rest of its dirt
local reticle = nil
local function buildReticle()
	local gui = UI.New("BillboardGui", { Name = "Reticle", AlwaysOnTop = true, LightInfluence = 0, Size = UDim2.fromOffset(74, 74), Enabled = false, Parent = player:WaitForChild("PlayerGui") })
	local ring = UI.New("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromOffset(40, 40), BackgroundTransparency = 1, Parent = gui }, { UI.Corner(1, true) })
	local stroke = UI.Stroke(C.cyan, 2.4, 0)
	stroke.Parent = ring
	local bar = UI.Bar(gui, C.cyan, { AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -3), Size = UDim2.fromOffset(52, 6) })
	reticle = { gui = gui, ring = ring, stroke = stroke, bar = bar }
end
local function paintReticle(scrubbing: boolean)
	local t = aim.target
	local show = t ~= nil and not Hud.inCinema and (scrubbing or aim.inRange)
	reticle.gui.Enabled = show
	if not show then
		return
	end
	if reticle.gui.Adornee ~= t then
		reticle.gui.Adornee = t
		reticle.bar.Set((t:GetAttribute("HP") or 1) / (t:GetAttribute("MaxHP") or 1), true)
	end
	local color = if not aim.inRange then C.red elseif t:GetAttribute("WeakSpot") then C.orange else C.cyan
	reticle.stroke.Color = color
	reticle.bar.Color(color)
	local hp = t:GetAttribute("HP")
	reticle.bar.frame.Visible = hp ~= nil
	if hp then
		reticle.bar.Set(hp / t:GetAttribute("MaxHP"))
	end
	local s = if scrubbing and aim.inRange then 34 + 8 * math.abs(math.sin(os.clock() * 14)) else 40
	reticle.ring.Size = UDim2.fromOffset(s, s)
end

------------------------------------------------------------------------
-- The arm holds the tool in front, brushes also swing (standard Roblox animations)
------------------------------------------------------------------------
local arm = { character = nil, hold = nil, slash = nil }
local function loadArm()
	local c = player.Character
	if arm.character == c then
		return
	end
	local hum = c and c:FindFirstChildOfClass("Humanoid")
	local animator = hum and hum:FindFirstChildOfClass("Animator")
	if not animator then
		return
	end
	arm.character = c
	local r15 = hum.RigType == Enum.HumanoidRigType.R15
	local function track(id: number, priority: Enum.AnimationPriority)
		local a = Instance.new("Animation")
		a.AnimationId = "rbxassetid://" .. id
		local ok, t = pcall(function()
			return animator:LoadAnimation(a)
		end)
		if ok and t then
			t.Priority = priority
			return t
		end
		return nil
	end
	arm.hold = track(if r15 then 507768375 else 182393478, Enum.AnimationPriority.Action)
	arm.slash = track(if r15 then 522635514 else 129967390, Enum.AnimationPriority.Action2)
	if arm.hold then
		arm.hold.Looped = true
	end
end
local function swing(fx: string)
	if arm.slash and fx == "bubbles" and not arm.slash.IsPlaying then
		arm.slash:Play(0.05, 0.6, 1.6)
	end
end
local function holdTool()
	loadArm()
	if arm.hold and not arm.hold.IsPlaying and arm.character:FindFirstChild("CleaningTool") then
		arm.hold:Play(0.1)
	end
end

------------------------------------------------------------------------
-- Scrubbing
------------------------------------------------------------------------
local lastScrub = 0
local cleanedAny = false

local function normalOf(t: BasePart): Vector3
	if t:GetAttribute("WeakSpot") then
		local camera = Workspace.CurrentCamera
		return (camera.CFrame.Position - t.CFrame.Position).Unit
	end
	return t.CFrame.RightVector
end

local function scrub()
	local run = WorldUI.run
	local t = os.clock()
	if not run or t - lastScrub < run.stats.cooldown or not aim.target or not aim.inRange then
		return
	end
	lastScrub = t
	local target = aim.target
	Net.Get("Scrub"):FireServer(target)
	local fx = Config.GetTool(run.stats.tool).fx
	Effects.Spray(player, player.Character, target.CFrame.Position, normalOf(target), fx, true)
	swing(fx)
	-- turn the body to the work
	local root = rootOf()
	local hum = player.Character:FindFirstChildOfClass("Humanoid")
	if root and hum and hum.MoveDirection.Magnitude < 0.1 then
		local to = target.CFrame.Position - root.Position
		local flat = V(to.X, 0, to.Z)
		if flat.Magnitude > 2 then
			root.CFrame = root.CFrame:Lerp(CFrame.lookAt(root.Position, root.Position + flat), 0.35)
		end
	end
end

------------------------------------------------------------------------
-- What the server answers
------------------------------------------------------------------------
local function money(n: number): string
	return "+" .. (if n < 10 then string.format("%.1f", n) else Config.FormatNumber(n))
end

local function onHit(hit)
	WorldUI.Coins(hit.total)
	if hit.spot then
		local eye = if aim.target and aim.target:GetAttribute("WeakSpot") then aim.target.CFrame.Position else Puppets.HunterBone("ShinL").Position
		if hit.drone then
			Effects.Number(eye + V(math.random(-4, 4), 3, 0), Config.FormatNumber(hit.d), C.cyan, 15)
		else
			Effects.Number(eye, Config.FormatNumber(hit.d) .. (if hit.crit then "!" else ""), if hit.crit then C.orange else C.text, if hit.crit then 32 else 22)
			Effects.Burst("sparks", eye, if hit.crit then 14 else 6)
			Sounds.Play(if hit.crit then "Crit" else "Clang", { volume = 0.5, gap = 0.12 })
		end
		return
	end
	local first = hit.hits and hit.hits[1]
	if not first then
		return
	end
	if hit.drone then
		for _, h in hit.hits do
			Puppets.DroneShot(player, h.drone, h.p)
		end
		Effects.Number(first.p, money(hit.coins), C.steel, 14)
		return
	end
	cleanedAny = true
	WorldUI.Combo(hit.combo or 0)
	local color = Color3.fromRGB(150, 130, 100)
	local normal = UP
	if aim.target and (aim.target:GetAttribute("HP") ~= nil) then
		color = aim.target.Color
		normal = aim.target.CFrame.RightVector
	end
	for _, h in hit.hits do
		if not h.c then
			Effects.DirtHit(h.p, normal, color)
		end
	end
	if hit.crit then
		Effects.Number(first.p + normal, money(hit.coins) .. " CRIT!", C.orange, 30)
		Effects.Burst("gold", first.p + normal, 8)
		Sounds.Play("Crit")
	else
		Effects.Number(first.p + normal, money(hit.coins), C.gold, 21)
	end
end

local on = {} -- reactions to Effect(name, data)

function on.Cinematic(d)
	WorldUI.Hint(nil)
	Cinematics.Play(d.scene)
end
function on.Spray(d)
	if d.player ~= player and d.player.Character then
		local from = d.player.Character:GetPivot().Position
		Effects.Spray(d.player, d.player.Character, d.pos, (from - d.pos).Unit, d.fx, false)
	end
end
function on.Cleaned(d)
	local camera = Workspace.CurrentCamera
	local root = rootOf()
	local near = root ~= nil and (root.Position - d.pos).Magnitude < 45
	Effects.DirtGone(d.pos, (camera.CFrame.Position - d.pos).Unit, d.color, near)
end
function on.Caught(d)
	-- thrown forward by the Hunter
	local root = rootOf()
	Hud.Flash(C.red, 0.6, 0.7)
	Cam.Shake(0.9)
	Sounds.Play("Crash")
	Hud.Toast("The Hunter hit you! KEEP RUNNING!", "bad")
	if root then
		root.AssemblyLinearVelocity = V(0, 52, -(d.ahead or 45) * 1.9)
	end
end
function on.Knock(d)
	local root = rootOf()
	Hud.Flash(C.red, 0.4, 0.4)
	Cam.Shake(0.6)
	if root and d.dir then
		root.AssemblyLinearVelocity = d.dir * 58 + V(0, 38, 0)
	end
end
function on.ZoneStart(d)
	local def = Config.Zones[d.zone]
	collect(d.zone)
	Hud.Announce(string.format("ZONE %d:  %s", d.zone, string.upper(def.name)), C.cyan, 2.4)
	Sounds.Play("Lift", { length = 3.5 })
end
function on.Repaired(d)
	Effects.Burst("sparks", d.pos, 26)
	Effects.Burst("gold", d.pos, 20)
	Effects.Bubble(d.pos, 7, C.green, 0.8)
	Sounds.Play("Repair", { at = d.pos, near = 40, far = 300 })
	Cam.Shake(0.3, d.pos, 150)
end
function on.ZoneDone(d)
	local def = Config.Zones[d.zone]
	Hud.Announce(string.upper(d.text), C.green, 2.6)
	Sounds.Play("ZoneDone")
	Effects.Tint(Color3.fromRGB(232, 255, 244), 0.18, 0.04, 0.3)
	task.delay(1.2, function()
		Effects.Tint(Color3.new(1, 1, 1), 0, 0, 1)
	end)
	Hud.Toast(string.format("%s restored:  +%s coins for everyone", def.name, Config.FormatNumber(d.coins)), "good")
	-- the zone shines: stars run over its armour
	local world = Workspace:FindFirstChild("World")
	local model = world and world:FindFirstChild("Giant")
	if model then
		local n = 0
		for _, p in model:GetChildren() do
			if p:IsA("BasePart") and p:GetAttribute("Zone") == d.zone and n < 16 then
				n += 1
				task.delay(n * 0.07, function()
					Effects.Burst("shine", p.CFrame.Position + V(0, p.Size.Y * 0.3, 0), 6)
				end)
			end
		end
	end
end
function on.FoamBomb()
	-- foam covers the whole zone
	Sounds.Play("Whoosh")
	for i, p in patches do
		if p.Parent and i % 2 == 0 then
			local pos, normal = p.CFrame.Position, p.CFrame.RightVector
			task.delay(0.5 + math.random() * 1.4, function()
				Effects.Burst("foam", pos + normal, 16, normal)
				Effects.Bubble(pos, 3 + math.random() * 2, Color3.fromRGB(244, 252, 255), 1.1, Enum.Material.SmoothPlastic, 0.15)
				Sounds.Play("Pop", { gap = 0.1 })
			end)
		end
	end
	Cam.Shake(0.4)
end
function on.GateBreak(d)
	Effects.Explosion(d.pos + V(0, 12, 0), 2.4)
	-- the beam over the street comes down
	for x = -20, 20, 10 do
		Effects.Crumbs(d.pos + V(x, 20, 0), V(0, 0.3, -1), Color3.fromRGB(66, 70, 84), 4, 2.8, 1.6, Enum.Material.Metal)
	end
	Effects.Explosion(d.pos + V(-14, 20, 0), 1.2, true)
	Effects.Explosion(d.pos + V(14, 20, 0), 1.2, true)
	Effects.Bubble(d.pos, 26, C.cyan, 0.7)
	for _ = 1, 4 do
		Effects.Burst("sparks", d.pos + V(math.random(-18, 18), math.random(4, 26), 0), 14)
	end
	Hud.Toast("The Hunter broke the shield!", "bad")
end

-- the fight
function on.Laser()
	Sounds.Play("GiantLaser")
	Effects.Burst("nano", Puppets.GiantEyes(), 12)
	task.delay(0.45, function()
		Effects.Ray(Puppets.GiantEyes, Puppets.HunterChest, C.cyan, 3.2, 0.7)
		Cam.Shake(0.2)
	end)
end
function on.Slash()
	Puppets.Giant("Slash")
	task.delay(0.7, function()
		Sounds.Play("Swish")
	end)
end
function on.Fist()
	Puppets.Giant("Punch")
	Sounds.Play("Rocket")
	local from = (Puppets.GiantBone("HandL") * CFrame.new(0, -8, 0)).Position
	task.delay(0.3, function()
		-- the fist is a burning ball that flies in an arc
		local ball = Effects.Bubble(from, 4, Color3.fromRGB(255, 190, 90), 0.75, Enum.Material.Neon, 0)
		Effects.Animate(0.7, function(k)
			local to = Puppets.HunterChest()
			ball.CFrame = CFrame.new(from:Lerp(to, k) + V(0, math.sin(k * math.pi) * 14, 0))
			if math.random() < 0.5 then
				Effects.Burst("smoke", ball.CFrame.Position, 1)
			end
		end)
	end)
end
function on.BossHit(d)
	local pos = Puppets.HunterChest()
	Effects.Number(pos + V(0, 8, 0), Config.FormatNumber(d.damage), C.cyan, 34)
	if d.by == "Laser" then
		Effects.Burst("sparks", pos, 26)
		Sounds.Play("Explosion", { volume = 0.5 })
	elseif d.by == "Slash" then
		Effects.Burst("sparks", pos, 40)
		Sounds.Play("Clang", { volume = 1.5, pitch = 0.7 })
		Cam.Shake(0.5)
	else
		Effects.Explosion(pos, 1.6)
	end
end
function on.ShieldUp()
	Effects.Bubble(V(0, 60, 0), 62, C.cyan, 0.9, Enum.Material.ForceField, 0.55)
	Sounds.Play("Shield")
	Hud.Toast("Energy shield charged", "good")
end
function on.ShieldBlock()
	Effects.Ray(Puppets.HunterEye, function()
		return V(0, 74, 34)
	end, C.red, 3.4, 0.6)
	Effects.Bubble(V(0, 60, 0), 62, C.cyan, 0.8, Enum.Material.ForceField, 0.2)
	Effects.Burst("sparks", V(0, 74, 36), 30)
	Sounds.Play("Shield", { volume = 1.6 })
	Hud.Toast("BLOCKED by the shield!", "good")
end
function on.Beam()
	Sounds.Play("Awaken", { pitch = 2.2, length = 1.4, volume = 0.6 })
	Hud.Toast("The Hunter charges its beam!", "bad")
end
function on.GiantHit(d)
	Effects.Ray(Puppets.HunterEye, function()
		return (Puppets.GiantBone("Torso") * CFrame.new(0, 18, 10)).Position
	end, C.red, 3.4, 0.7)
	Puppets.GiantStagger()
	local chest = (Puppets.GiantBone("Torso") * CFrame.new(0, 18, 12)).Position
	Effects.Explosion(chest, 1.6)
	Effects.Number(chest + V(0, 12, 0), "-" .. math.floor(d.damage), C.red, 34)
	Sounds.Play("Beam")
end
function on.SwipeWarn(d)
	Effects.Circle(d.pos, d.radius, d.time)
	Puppets.Windup(d.time)
	local root = rootOf()
	if root and V(root.Position.X - d.pos.X, 0, root.Position.Z - d.pos.Z).Magnitude < d.radius + 4 then
		Hud.Announce("GET OUT OF THE RED CIRCLE!", C.red, 1.4)
	end
	Sounds.Play("Servo", { pitch = 0.6, volume = 1.5 })
end
function on.Swipe(d)
	Sounds.Play("Swish", { pitch = 0.7, volume = 1.3 })
	task.delay(0.15, function()
		for i = 0, 7 do
			local a = i / 8 * math.pi * 2
			Effects.Burst("sparks", d.pos + V(math.sin(a) * d.radius * 0.8, 2, math.cos(a) * d.radius * 0.8), 6)
		end
		Cam.Shake(0.5, d.pos, 160)
		Sounds.Play("Clang", { pitch = 0.6 })
	end)
end
local jumpHint = 0
function on.Shock(d)
	Effects.Ring(d.pos + V(0, 0.2, 0), d.speed, d.max, C.red, 1.7)
	Effects.Burst("dust", d.pos + V(0, 1, 0), 16)
	Cam.Shake(0.6, d.pos, 200)
	Sounds.Play("Boom")
	jumpHint += 1
	if jumpHint <= 4 then
		Hud.Announce("JUMP OVER THE WAVE!", C.orange, 1.5)
	end
end
function on.GiantHeal()
	for i = 1, 6 do
		task.delay(i * 0.1, function()
			Effects.Burst("nano", Puppets.GiantBone("Torso").Position + V(math.random(-14, 14), math.random(-6, 24), 12), 12)
		end)
	end
	Effects.Bubble(V(0, 58, 0), 50, C.green, 1, Enum.Material.ForceField, 0.4)
	Sounds.Play("Repair")
end

------------------------------------------------------------------------
-- Advice: one line that always says what to do next, and a marker in the world
------------------------------------------------------------------------
local liftMark, fixMark, dirtMarks = nil, nil, {}
local mouse = if UI.Touch then "Hold CLEAN" else "Hold the LEFT MOUSE BUTTON"

local function liftNow()
	local world = Workspace:FindFirstChild("World")
	local model = world and world:FindFirstChild("Lift" .. (attr("Zone") or 1))
	local platform = model and model:FindFirstChild("Platform")
	return platform, GiantDef.Zones[attr("Zone") or 1].lift
end

local function advice()
	local phase = attr("Phase")
	local root = rootOf()
	local run = WorldUI.run
	local text, color = nil, C.text
	local liftAt, fixAt = nil, nil
	local marks = 0
	local height = nil -- how high the lift under the player is, 0..1
	WorldClient.onLift = false
	if not root or not run or Hud.inCinema then
		text = nil
	elseif phase == "Clean" then
		local state = attr("ZoneState")
		local platform, def = liftNow()
		if platform then
			local d = root.Position - platform.CFrame.Position
			WorldClient.onLift = math.abs(d.X) <= def.sx / 2 + 1 and math.abs(d.Z) <= def.sz / 2 + 1 and d.Y > 0 and d.Y < 7.5
			height = if WorldClient.onLift then math.clamp((platform.CFrame.Position.Y - 1.1) / def.h, 0, 1) else nil
		end
		local goal = nil -- where the player has to go
		if state == "repair" then
			local world = Workspace:FindFirstChild("World")
			local model = world and world:FindFirstChild("Giant")
			for _, p in if model then model:GetChildren() else {} do
				if p:GetAttribute("Repair") then
					goal = p.CFrame.Position
					fixAt = goal
					break
				end
			end
			local name = Config.Zones[attr("Zone")].repair
			color = C.orange
			if goal and (goal - root.Position).Magnitude < 17 then
				text = (if UI.Touch then "Hold the button:  " else "Hold F:  ") .. name
			else
				text = "Go to the red light:  " .. name
			end
		elseif state == "dirty" then
			local near = aim.nearest
			if aim.inRange then
				local index = Config.ToolIndex(run.equipped)
				local nextTool = Config.Tools[index + 1]
				if nextTool and not run.owned[nextTool.id] and run.coins >= nextTool.price then
					text = if UI.Touch then string.format("You can buy the %s: tap it below", nextTool.name) else string.format("You can buy the %s: press %d", nextTool.name, index + 1)
					color = C.green
				elseif not cleanedAny then
					text = mouse .. " to wash off the dirt"
					color = C.cyan
				end
			elseif near and near.Parent then
				goal = near.CFrame.Position
				-- show where the last bits are
				if #patches <= 8 or (goal - root.Position).Magnitude < 60 then
					marks = 1
				end
			end
		end
		if goal and (goal - root.Position).Magnitude > (if state == "repair" then 16 else run.stats.range) then
			local dy = goal.Y - root.Position.Y
			if WorldClient.onLift then
				if math.abs(dy) > 6 then
					text = if UI.Touch then (if dy > 0 then "Hold ▲ to go up" else "Hold ▼ to go down") else (if dy > 0 then "Hold E to go up" else "Hold Q to go down")
					color = C.cyan
				elseif state == "dirty" then
					text = "The rest is out of reach: go around"
				end
			elseif platform and (dy > 14 or state == "dirty" and goal.Y > run.stats.range) then
				liftAt = platform.CFrame.Position
				if state == "dirty" or dy > 14 then
					text = "Step on the glowing lift"
					color = C.cyan
				end
			elseif state == "dirty" then
				text = "Come closer to the dirt"
			end
		end
	elseif phase == "Prep" then
		text = if WorldUI.ShopOpen() then nil elseif UI.Touch then "Open the SHOP and upgrade the giant" else "Press B: upgrade the giant before the fight"
		color = C.gold
	elseif phase == "Boss" then
		text = if aim.inRange then mouse .. " on the red joints!" elseif attr("BossHP") > 0 then "Come closer and hit the red joints of the Hunter" else nil
	elseif phase == "Chase" then
		text = if UI.Touch then "Run along the street!" else "Hold W and do not stop!"
		color = C.gold
	end
	WorldUI.Lift(height)
	WorldUI.Hint(text, color)
	liftMark.Set(if liftAt then liftAt + V(0, 8, 0) else nil, "LIFT")
	fixMark.Set(if fixAt then fixAt + V(0, 2.5, 0) else nil, "REPAIR")
	for i, m in dirtMarks do
		local p = if marks > 0 then (if i == 1 then aim.nearest else patches[i]) else nil
		m.Set(if p and p.Parent and #patches >= i then p.CFrame.Position else nil, if i == 1 and p and root then string.format("%d m", (p.CFrame.Position - root.Position).Magnitude) else "")
	end
end

------------------------------------------------------------------------
-- The Hunter hurls cars over the runner. They land ahead beside the lane: a show, no damage.
------------------------------------------------------------------------
local nextCar = 0
local function throwCars()
	local t = os.clock()
	local root = rootOf()
	if attr("Phase") ~= "Chase" or Hud.inCinema then
		nextCar = t + 1.6
		return
	end
	if t < nextCar or not root then
		return
	end
	nextCar = t + 3 + math.random() * 1.6
	local z = root.Position.Z - 48 - math.random() * 22
	if z > L.GateZ + 24 then
		Effects.ThrowCar(Puppets.HunterChest(), V((if math.random() < 0.5 then -1 else 1) * (11 + math.random() * 6), 0.4, z), 1.25)
		Sounds.Play("Swish", { pitch = 0.45, volume = 1.4 })
	end
end

------------------------------------------------------------------------
-- Danger frame, lift sound
------------------------------------------------------------------------
local liftSound, lastLiftY = nil, nil
local function feel(dt: number)
	local phase = attr("Phase")
	local root = rootOf()
	if phase == "Chase" and root then
		local gap = Puppets.hunter.pos.Z - root.Position.Z
		Hud.Danger(if root.Position.Z < L.GateZ then 0 else math.clamp((62 - gap) / 48, 0, 1))
	else
		local hum = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
		Hud.Danger(if phase == "Boss" and hum and hum.Health > 0 and hum.Health < 40 then 0.6 else 0)
	end
	local moving = false
	if WorldClient.onLift then
		local platform = liftNow()
		if platform then
			local y = platform.CFrame.Position.Y
			moving = lastLiftY ~= nil and math.abs(y - lastLiftY) > 2 * dt
			lastLiftY = y
		end
	else
		lastLiftY = nil
	end
	if moving and not liftSound then
		liftSound = Sounds.Loop("Lift")
	elseif not moving and liftSound then
		liftSound.Stop()
		liftSound = nil
	end
end

------------------------------------------------------------------------
local function onPhase()
	local phase = attr("Phase")
	Controls.frozen = phase == "Intro" or phase == "Arrive" or phase == "Awaken" or phase == "Trailer"
	Controls.boost = if phase == "Chase" then Config.Chase.runBoost else 1
	if phase == "Chase" then
		Sounds.Music("Chase")
	elseif phase == "Clean" then
		Sounds.Music("Clean")
	elseif phase == "Prep" then
		Sounds.Music("Prep")
		WorldUI.OpenShop("Giant")
	elseif phase == "Boss" then
		WorldUI.ToggleShop(false)
	elseif phase == "Victory" or phase == "Defeat" then
		WorldUI.ToggleShop(false)
		UI.CloseWindow()
	elseif phase == "Trailer" then
		Trailer.Start()
	end
end

function WorldClient.Start()
	Hud.Start("World")
	Windows.Start()
	WorldUI.Start()
	Travel.Start()
	Effects.Start()
	Puppets.Start()
	Cam.Start()
	Cam.shakeOn = function()
		return Windows.Shake
	end
	Controls.Start()
	Ambient.Start()
	buildReticle()
	liftMark = Effects.Marker(C.cyan, "⬆️")
	fixMark = Effects.Marker(C.orange, "🔧")
	for i = 1, 4 do
		dirtMarks[i] = Effects.Marker(C.gold, "🧽")
	end
	pcall(function()
		player.DevCameraOcclusionMode = Enum.DevCameraOcclusionMode.Invisicam -- the lift never blocks the view
	end)

	Net.Get("RunUpdate").OnClientEvent:Connect(function(run)
		Controls.baseSpeed = run.stats.walkSpeed
		WorldUI.Run(run)
	end)
	Net.Get("Hit").OnClientEvent:Connect(onHit)
	Net.Get("Effect").OnClientEvent:Connect(function(name, data)
		local fn = on[name]
		if fn then
			fn(data)
		end
	end)
	Net.Get("EndScreen").OnClientEvent:Connect(function(data)
		Effects.Tint(Color3.new(1, 1, 1), 0, 0, 1)
		WorldUI.End(data)
	end)
	ReplicatedStorage:GetAttributeChangedSignal("Phase"):Connect(onPhase)
	onPhase()

	Controls.On("Tool", WorldUI.PickTool)
	Controls.On("Cycle", WorldUI.CycleTool)
	Controls.On("Shop", WorldUI.ToggleShop)
	Controls.On("Lift", function(direction: number)
		Net.Get("LiftControl"):FireServer(direction)
	end)

	RunService.RenderStepped:Connect(function(dt)
		if attr("Phase") == "Trailer" then
			holdTool()
			return
		end
		findTarget()
		local run = WorldUI.run
		local working = not Hud.inCinema and (Controls.Scrubbing() or (run ~= nil and run.stats.auto))
		if working then
			scrub()
		end
		holdTool()
		paintReticle(working)
		advice()
		throwCars()
		feel(dt)
	end)

	Net.Get("Ready"):FireServer()
	if not player.Character then
		player.CharacterAdded:Wait()
	end
	player:SetAttribute("Loaded", true)
end

return WorldClient
