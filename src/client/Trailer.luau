--!nonstrict
-- The trailer: 28 seconds of the game's own robots, effects and map with a free camera, for the
-- video on the game page. Only the owner gets here: Settings -> TRAILER in the lobby opens a world
-- with the phase "Trailer". Roblox records the screen itself (CaptureService, up to 30 seconds)
-- and offers to save the video. Everything happens on this client and is put back afterwards,
-- so it can be filmed again and again.
local CaptureService = game:GetService("CaptureService")
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local StarterGui = game:GetService("StarterGui")
local UserInputService = game:GetService("UserInputService")
local Workspace = game:GetService("Workspace")

local Shared = game:GetService("ReplicatedStorage"):WaitForChild("Shared")
local Config = require(Shared.Config)
local GiantDef = require(Shared.GiantDef)
local Net = require(Shared.Net)
local Rig = require(Shared.Rig)
local L = require(Shared.WorldLayout)
local Cam = require(script.Parent.Cam)
local Effects = require(script.Parent.Effects)
local Hud = require(script.Parent.Hud)
local Puppets = require(script.Parent.Puppets)
local Sounds = require(script.Parent.Sounds)
local UI = require(script.Parent.UIKit)

local Trailer = {}

local V = Vector3.new
local C = UI.C
local New = UI.New
local WHITE = Color3.new(1, 1, 1)
local player = Players.LocalPlayer

------------------------------------------------------------------------
-- The set: the giant, its dirt, the Hunter, the lifts, and how they looked before
------------------------------------------------------------------------
local set = nil

local function prepare()
	local world = Workspace:WaitForChild("World")
	local model = world:WaitForChild("Giant")
	set = {
		world = world,
		hunter = world:WaitForChild("Hunter"),
		robot = {}, -- { part, spec, zone, color, material, transparency, home, left }
		dirt = {}, -- [zone] = { { part, bits, pos, normal, color, robot } }
		moss = {},
		lift4 = world:WaitForChild("Lift4", 10),
		lift8 = world:WaitForChild("Lift8", 10),
		gate = world:WaitForChild("Gate"):WaitForChild("Top"),
	}
	local byIndex = {}
	for _, p in Rig.Bind(GiantDef, model).parts do
		local i = p:GetAttribute("RigIndex")
		local item = {
			part = p,
			spec = GiantDef.parts[i],
			zone = p:GetAttribute("Zone"),
			color = p.Color,
			material = p.Material,
			transparency = p.Transparency,
			home = p.CFrame,
			left = 0, -- patches still to wash off this part
		}
		byIndex[i] = item
		table.insert(set.robot, item)
	end
	for i in GiantDef.Zones do
		set.dirt[i] = {}
	end
	for _, p in world:WaitForChild("Dirt"):GetChildren() do
		local bits = p:GetDescendants()
		table.insert(bits, p)
		table.insert(set.dirt[p:GetAttribute("Zone")], { bits = bits, pos = p.CFrame.Position, normal = p.CFrame.RightVector, color = p.Color, robot = byIndex[p:GetAttribute("PartIndex")] })
	end
	local moss = model:FindFirstChild("Moss")
	for _, d in if moss then moss:GetDescendants() else {} do
		if d:IsA("BasePart") then
			table.insert(set.moss, d)
		end
	end
end

-- dusty or clean look of one robot part; seconds = fade
local function paint(item, clean: boolean, seconds: number?)
	local tone = GiantDef.Tones[item.part:GetAttribute("Tone")]
	if not tone then
		return
	end
	item.part.Material = if clean then tone.cleanMaterial or item.material else item.material
	if clean and seconds then
		UI.Tween(item.part, seconds, { Color = tone.clean })
	else
		item.part.Color = if clean then tone.clean else item.color
	end
	if item.spec.kind == "fixed" then
		item.part.Transparency = if clean then 0 else item.transparency
	end
end

local function wipe(d)
	for _, b in d.bits do
		b.Transparency = 1
	end
	if d.robot then
		d.robot.left -= 1
		if d.robot.left <= 0 then
			paint(d.robot, true, 0.7)
		end
	end
end

-- a zone that is already done. keep = kinds of parts that stay as they are
local function finished(zone: number, keep: { [string]: boolean }?)
	for _, d in set.dirt[zone] do
		for _, b in d.bits do
			b.Transparency = 1
		end
	end
	for _, item in set.robot do
		if item.zone == zone and not (keep and keep[item.spec.kind]) then
			paint(item, true)
		end
	end
end

-- Takes a thing off the set or puts it back (it stays where it is, only nobody sees it).
local function show(thing: Instance?, visible: boolean)
	for _, d in if thing then thing:GetDescendants() else {} do
		if d:IsA("BasePart") then
			d.LocalTransparencyModifier = if visible then 0 else 1
		elseif d:IsA("SurfaceGui") or d:IsA("Light") then
			d.Enabled = visible
		end
	end
end

-- the Hunter: movement + place. from = start this many seconds into the movement
local function hunter(anim: string, x: number, z: number, from: number?)
	local m = set.hunter
	m:SetAttribute("HX", x)
	m:SetAttribute("HZ", z)
	m:SetAttribute("HYaw", math.pi)
	if m:GetAttribute("HAnim") ~= anim or from then
		m:SetAttribute("HAnimStart", Workspace:GetServerTimeNow() - (from or 0))
		m:SetAttribute("HAnim", anim)
	end
end

------------------------------------------------------------------------
-- The hero: the owner's own character, moved by hand
------------------------------------------------------------------------
local hero = { pos = V(0, 0, 0) }

local function castHero(): boolean
	local c = player.Character
	local hum = c and c:FindFirstChildOfClass("Humanoid")
	local root = c and c:FindFirstChild("HumanoidRootPart")
	if not hum or not root then
		return false
	end
	hero.character, hero.root = c, root
	hero.pivot = root.CFrame:ToObjectSpace(c:GetPivot())
	local r15 = hum.RigType == Enum.HumanoidRigType.R15
	hero.height = if r15 then hum.HipHeight + root.Size.Y / 2 else 3
	root.Anchored = true
	if hero.owner ~= c then
		hero.owner = c
		hero.run = nil
		local animator = hum:FindFirstChildOfClass("Animator")
		if animator then
			local a = Instance.new("Animation")
			a.AnimationId = "rbxassetid://" .. (if r15 then 913376220 else 180426354)
			local ok, track = pcall(function()
				return animator:LoadAnimation(a)
			end)
			if ok and track then
				track.Priority = Enum.AnimationPriority.Movement
				track.Looped = true
				hero.run = track
			end
		end
	end
	return true
end
-- feet = where it stands, at = where it looks
local function stand(feet: Vector3, at: Vector3)
	hero.pos = feet
	local p = feet + V(0, hero.height, 0)
	hero.character:PivotTo(CFrame.lookAt(p, V(at.X, p.Y, at.Z)) * hero.pivot)
end
local function running(on: boolean)
	if hero.run then
		if on then
			hero.run:Play(0.1)
			hero.run:AdjustSpeed(1.5)
		else
			hero.run:Stop(0.1)
		end
	end
end
local function tool(id: string)
	Net.Get("Shop"):FireServer("Film", id)
	hero.fx = Config.GetTool(id).fx
end
local function near(x: number, y: number, z: number)
	return function(): Vector3
		return hero.pos + V(x, y, z)
	end
end

-- Washes a list of patches one after another, share = 0..1 of the list
local work = { list = {}, parts = {}, done = 0, painted = 0, spray = 0 }
local function wash(share: number)
	while work.painted < math.min(#work.parts, math.floor(share * #work.parts)) do
		work.painted += 1
		paint(work.parts[work.painted], true, 0.5)
	end
	local n = math.min(#work.list, math.floor(share * #work.list))
	while work.done < n do
		work.done += 1
		local d = work.list[work.done]
		wipe(d)
		Effects.DirtGone(d.pos, d.normal, d.color, true)
		if work.done % 2 == 0 then
			local crit = work.done % 10 == 0
			Effects.Number(d.pos + d.normal * 2, "+" .. Config.FormatNumber(work.pay * (if crit then 4 else 1)), if crit then C.orange else C.gold, if crit then 34 else 24)
		end
	end
	local d = work.list[work.done + 1] or work.list[#work.list]
	if d and os.clock() > work.spray and share < 1 then
		work.spray = os.clock() + 0.09
		Effects.Spray(player, hero.character, d.pos, d.normal, hero.fx, true)
	end
end
-- keep(d) picks the patches, order(position) sorts them. The parts under them turn clean with
-- their last patch, the bare ones on the way.
local function startWash(zone: number, pay: number, keep, order)
	work.list, work.parts, work.done, work.painted, work.spray, work.pay = {}, {}, 0, 0, 0, pay
	for _, item in set.robot do
		item.left = 0
	end
	for _, d in set.dirt[zone] do
		if keep(d) then
			table.insert(work.list, d)
			if d.robot then
				d.robot.left += 1
			end
		end
	end
	for _, item in set.robot do
		local kind = item.spec.kind
		if item.zone == zone and item.left == 0 and kind ~= "socket" and kind ~= "fixed" and kind ~= "eye" then
			table.insert(work.parts, item)
		end
	end
	table.sort(work.list, function(a, b)
		return order(a.pos) < order(b.pos)
	end)
	table.sort(work.parts, function(a, b)
		return order(a.home.Position) < order(b.home.Position)
	end)
end

------------------------------------------------------------------------
-- Words on the screen
------------------------------------------------------------------------
local words = nil
local function caption(text: string, color: Color3, seconds: number)
	if words then
		words:Destroy()
	end
	local g = New("CanvasGroup", {
		Name = "Caption",
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.905),
		Size = UDim2.fromOffset(980, 76),
		BackgroundTransparency = 1,
		GroupTransparency = 1,
		ZIndex = 7,
		Parent = Hud.front,
	})
	words = g
	New("Frame", { BackgroundColor3 = C.ink, BackgroundTransparency = 0.25, Size = UDim2.fromScale(1, 1), Parent = g }, { UI.Gradient(WHITE, WHITE, 0, UI.FadeSides) })
	UI.Label(g, text, { Position = UDim2.fromOffset(60, 8), Size = UDim2.new(1, -120, 0, 52), Font = UI.BLACK, TextScaled = true, TextXAlignment = Enum.TextXAlignment.Center })
	local line = UI.Line(g, color, { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 64), Size = UDim2.fromOffset(0, 4) })
	local scale = New("UIScale", { Scale = 1.3, Parent = g })
	UI.Tween(g, 0.12, { GroupTransparency = 0 })
	UI.Tween(scale, 0.28, { Scale = 1 }, Enum.EasingStyle.Back)
	UI.Tween(line, 0.5, { Size = UDim2.fromOffset(620, 4) })
	task.delay(seconds, function()
		if words == g then
			UI.Tween(g, 0.18, { GroupTransparency = 1 })
			task.wait(0.2)
			if words == g then
				words = nil
				g:Destroy()
			end
		end
	end)
end

local function logo()
	local g = New("CanvasGroup", {
		Name = "Logo",
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.75),
		Size = UDim2.fromOffset(1100, 270),
		BackgroundTransparency = 1,
		GroupTransparency = 1,
		ZIndex = 7,
		Parent = Hud.front,
	})
	words = g
	New("Frame", { BackgroundColor3 = C.ink, BackgroundTransparency = 0.3, Size = UDim2.fromScale(1, 1), Parent = g }, { UI.Gradient(WHITE, WHITE, 0, UI.FadeSides) })
	local function line(text: string, y: number, h: number, color: Color3, gradient)
		local l = UI.Label(g, text, { Position = UDim2.fromOffset(40, y), Size = UDim2.new(1, -80, 0, h), Font = UI.BLACK, TextScaled = true, TextColor3 = color, TextXAlignment = Enum.TextXAlignment.Center })
		UI.Stroke(C.ink, 4, 0, true).Parent = l
		if gradient then
			gradient.Parent = l
		end
	end
	line("CLEAN THE", 16, 58, C.text, nil)
	line("GIANT ROBOT", 76, 112, WHITE, UI.Gradient(Color3.fromRGB(255, 238, 150), Color3.fromRGB(255, 150, 40), 90))
	UI.Line(g, C.cyan, { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 202), Size = UDim2.fromOffset(760, 4) })
	line("PLAY SOLO OR WITH FRIENDS", 216, 32, C.cyan, nil)
	local scale = New("UIScale", { Scale = 1.6, Parent = g })
	UI.Tween(g, 0.15, { GroupTransparency = 0 })
	UI.Tween(scale, 0.35, { Scale = 1 }, Enum.EasingStyle.Back)
end

------------------------------------------------------------------------
-- The scenes. camera = { second, from, look, fov } (points or functions), from the start of the scene.
------------------------------------------------------------------------
local START = V(0, 0.2, 350) -- the run along the street: z and the x of the free lane
local LANE = { { 350, 0 }, { 328, 0 }, { 300, 6 }, { 280, 7 }, { 252, 4 }, { 216, -4 }, { 180, -2 }, { 100, 0 } }
local SPEED = 28
local function lane(z: number): number
	for i = 1, #LANE - 1 do
		local a, b = LANE[i], LANE[i + 1]
		if z <= a[1] and z >= b[1] then
			return a[2] + (b[2] - a[2]) * Rig.Ease((a[1] - z) / (a[1] - b[1]))
		end
	end
	return 0
end
local function chest(x: number, y: number, z: number)
	return function(): Vector3
		return (Puppets.GiantBone("Torso") * CFrame.new(x, 15 + y, 11 + z)).Position
	end
end
local function between(share: number, y: number)
	return function(): Vector3
		return Puppets.GiantBone("Torso").Position:Lerp(Puppets.HunterChest(), share) + V(0, y, 0)
	end
end

local SCENES = {
	-- 1: someone small in front of someone very big
	{
		seconds = 3,
		text = "FIND THE SLEEPING GIANT",
		color = C.cyan,
		camera = {
			{ 0, V(13, 2.8, 95), V(4, 9, 50), 60 },
			{ 3, V(13, 3.6, 104), V(0, 40, 0), 76 },
		},
		start = function()
			tool("Hose")
			stand(V(7, 0.2, 81), V(0, 0, 0))
			Sounds.Play("Rumble", { volume = 0.5 })
		end,
	},
	-- 2: the chase
	{
		seconds = 5.4,
		text = "RUN FROM THE HUNTER!",
		color = C.red,
		camera = {
			{ 0, near(-3, 1.6, -13), near(1, 9, 22), 74 },
			{ 1.8, near(4.5, 1.5, -10.5), near(-1, 9, 22), 74 },
			{ 1.8, V(-20, 4, 262), near(0, 13, 16), 66 },
			{ 3.4, V(-20, 6, 246), near(0, 13, 18), 74 },
			{ 3.4, near(3, 9, 19), near(-1, 7, -60), 76 },
			{ 5.4, near(1, 7, 14), near(0, 6, -60), 88 },
		},
		start = function()
			running(true)
			Sounds.Music("Chase")
			Sounds.Play("Roar")
			hunter("Run", 0, START.Z + 62)
		end,
		step = function(t: number)
			local z = START.Z - SPEED * t
			local x = lane(z)
			stand(V(x, 0.2, z), V(lane(z - 6), 0.2, z - 6))
			hunter("Run", 0, z + 62 - t * 2.6)
		end,
		cues = {
			{
				0.4,
				function()
					Effects.ThrowCar(Puppets.HunterChest(), V(-13, 0.4, 328), 1) -- comes down right behind the hero
				end,
			},
			{
				2,
				function()
					Sounds.Play("Roar", { pitch = 1.15 })
					Effects.ThrowCar(Puppets.HunterChest(), V(14, 0.4, 258), 1)
				end,
			},
			{
				3.3,
				function()
					Effects.ThrowCar(hero.pos + V(-12, 40, 30), V(-13, 0.4, 206), 0.9)
				end,
			},
			{
				4.1,
				function()
					Effects.ThrowCar(hero.pos + V(14, 40, 30), V(13, 0.4, 182), 0.9)
				end,
			},
		},
		stop = function()
			running(false)
			hunter("Hidden", L.HunterHidden.X, L.HunterHidden.Z)
		end,
	},
	-- 3: a leg, from the ground
	{
		seconds = 2.2,
		text = "WASH AWAY 100 YEARS OF DIRT",
		textSeconds = 4.2,
		color = C.cyan,
		camera = {
			{ 0, V(-7, 3, 61), V(11, 11, 22), 66 },
			{ 2.2, V(-4, 3.4, 59), V(12, 14, 22), 64 },
		},
		start = function()
			stand(V(6, 0.2, 42), V(13, 0, 24))
			startWash(2, 125, function(d)
				return d.pos.Y < 40 and (d.normal.Z > 0.3 or d.normal.X < -0.3)
			end, function(p)
				return p.Y + math.abs(p.X - 14) * 0.5
			end)
		end,
		step = function(t: number)
			wash(t / 2.05)
		end,
		stop = function()
			tool("Washer")
		end,
	},
	-- 4: the chest, from the lift
	{
		seconds = 2.4,
		camera = {
			{ 0, V(27, 60, 43), V(-4, 51, 17), 62 },
			{ 2.4, V(22, 64, 38), V(-3, 53, 15), 64 },
		},
		start = function()
			finished(2)
			show(set.lift4, true)
			startWash(4, 2400, function(d)
				return d.normal.Z > 0.2
			end, function(p)
				return p.Y + math.abs(p.X) * 0.2
			end)
		end,
		step = function(t: number)
			stand(V(-3 + math.sin(t * 1.4) * 2, 44.6, 24), V(0, 0, 0))
			wash(t / 2.25)
		end,
		stop = function()
			show(set.lift4, false)
			tool("Nano")
		end,
	},
	-- 5: the face
	{
		seconds = 2.4,
		text = "UPGRADE YOUR TOOLS",
		color = C.violet,
		camera = {
			{ 0, V(22, 85, 40), V(-1, 80, 22), 62 },
			{ 2.4, V(16, 83, 35), V(-1, 81, 20), 58 },
		},
		start = function()
			finished(4, { socket = true, fixed = true })
			show(set.lift8, true)
			startWash(8, 88000, function(d)
				return d.normal.Z > -0.3
			end, function(p)
				return p.X * 0.6 + p.Y
			end)
		end,
		step = function(t: number)
			stand(V(-2, 75.6, 33), V(0, 0, 14))
			wash(t / 2.2)
		end,
		stop = function()
			show(set.lift8, false)
			tool("Laser")
		end,
	},
	-- 6: the reactor core
	{
		seconds = 2.2,
		text = "REPAIR IT",
		color = C.green,
		camera = {
			{ 0, chest(5, -3, 20), chest(0, 0, 0), 52 },
			{ 1, chest(3, -2, 17), chest(0, 0, 0), 46 },
			{ 2.2, chest(-4, 3, 42), chest(0, 3, 0), 60 },
		},
		start = function()
			stand(V(-14, 0.2, 84), V(0, 0, 0))
			for _, item in set.robot do
				if item.zone == 4 and item.spec.kind == "fixed" then
					item.part.CFrame = item.home - item.home.RightVector * 9 -- in front of its place
					UI.Tween(item.part, 0.35, { Transparency = 0 })
					UI.Tween(item.part, 0.95, { CFrame = item.home }, Enum.EasingStyle.Quart, Enum.EasingDirection.In)
				end
			end
			Sounds.Play("Servo", { pitch = 0.8, volume = 1.4 })
		end,
		cues = {
			{
				0.95,
				function()
					local pos = chest(0, 0, 1)()
					finished(4)
					Effects.Burst("sparks", pos, 34)
					Effects.Burst("shine", pos, 30)
					Effects.Bubble(pos, 11, C.cyan, 0.8)
					Hud.Flash(C.cyan, 0.35, 0.5)
					Sounds.Play("Repair", { volume = 1.6 })
					Cam.Shake(0.5)
				end,
			},
		},
	},
	-- 7: the eyes light up ...
	{
		seconds = 1.1,
		text = "WAKE IT UP",
		textSeconds = 3.4,
		color = C.cyan,
		camera = {
			{ 0, V(13, 73, 52), V(0, 77, 17), 46 },
			{ 1.1, V(7, 74, 46), V(0, 78, 18), 38 },
		},
		start = function()
			for zone in GiantDef.Zones do
				finished(zone, { eye = true })
			end
			for _, d in set.moss do
				d.Transparency = 1
			end
			Puppets.Giant("Awaken", 0)
			Sounds.Music(nil)
			Sounds.Play("Awaken")
		end,
		cues = {
			{
				0.4,
				function()
					for _, item in set.robot do
						if item.spec.kind == "eye" then
							paint(item, true)
						end
					end
					Hud.Flash(C.cyan, 0.5, 0.6)
					Effects.Burst("shine", Puppets.GiantEyes(), 26)
					Sounds.Play("Level")
				end,
			},
		},
	},
	-- 8: ... and it stands up
	{
		seconds = 2.6,
		camera = {
			{ 0, V(-38, 4, 66), V(0, 44, 2), 72 },
			{ 1.6, V(-31, 4, 71), V(0, 60, 0), 77 },
			{ 2.6, V(-26, 4, 73), V(0, 64, 0), 78 },
		},
		start = function()
			Puppets.Giant("Awaken", 2.1, 1.85)
			stand(V(40, 0.2, -50), V(0, 0, 0)) -- out of the picture
			Sounds.Music("Boss")
		end,
		cues = {
			{
				0.35,
				function()
					Sounds.Play("Servo", { pitch = 0.6, volume = 1.6 })
					Effects.Burst("dust", V(14, 1, 12), 16)
					Cam.Shake(0.5)
				end,
			},
			{
				1,
				function()
					Sounds.Play("Servo", { pitch = 0.7, volume = 1.6 })
					Effects.Burst("dust", V(-14, 1, 8), 16)
					Cam.Shake(0.5)
				end,
			},
			{
				1.6,
				function()
					Sounds.Play("Boom")
					Effects.Burst("dust", V(-12, 1, 10), 20)
					Effects.Burst("dust", V(12, 1, 10), 20)
					Cam.Shake(0.9)
				end,
			},
		},
	},
	-- 9: sword against blades
	{
		seconds = 1.6,
		text = "FIGHT THE HUNTER TOGETHER",
		textSeconds = 3.7,
		color = C.red,
		camera = {
			{ 0, V(-92, 26, 40), between(0.5, 4), 66 },
			{ 1.6, V(-78, 20, 50), between(0.55, 0), 60 },
		},
		start = function()
			show(set.gate, false)
			hunter("Swipe", 0, L.HunterBossZ, 0)
			Puppets.Giant("Slash", 0.35)
			stand(V(-40, 0.2, 64), V(0, 0, 90))
			Sounds.Play("Swish")
		end,
		cues = {
			{
				0.62,
				function()
					local pos = Puppets.HunterChest()
					Effects.Burst("sparks", pos, 60)
					Effects.Explosion(pos, 1.6)
					Effects.Number(pos + V(0, 12, 0), "84.5K", C.cyan, 46)
					Hud.Flash(WHITE, 0.4, 0.25)
					Sounds.Play("Clang", { volume = 1.8, pitch = 0.7 })
					Cam.Shake(0.9)
				end,
			},
		},
	},
	-- 10: beam against laser
	{
		seconds = 1.2,
		camera = {
			{ 0, V(-18, 90, 148), V(0, 54, 40), 64 },
			{ 1.2, V(-13, 82, 140), V(0, 56, 40), 62 },
		},
		start = function()
			Puppets.Giant("Stand", 5)
			hunter("Beam", 0, L.HunterBossZ, 0.95)
			Sounds.Play("GiantLaser", { volume = 1.4 })
		end,
		cues = {
			{
				0.2,
				function()
					Effects.Ray(Puppets.HunterEye, chest(0, 6, 4), C.red, 3.6, 0.8)
					Effects.Ray(Puppets.GiantEyes, Puppets.HunterChest, C.cyan, 3.6, 0.8)
					Effects.Explosion(chest(0, 6, 4)(), 1.4)
					Effects.Explosion(Puppets.HunterChest(), 1.8, true)
					Puppets.GiantStagger()
					Sounds.Play("Beam", { volume = 1.5 })
				end,
			},
		},
	},
	-- 11: the players burn the red joints
	{
		seconds = 1.3,
		camera = {
			{ 0, near(9, 2.4, -18), near(-8, 15, 20), 80 },
			{ 1.3, near(6, 2, -14), near(-9, 15, 20), 84 },
		},
		start = function()
			hunter("Stomp", 0, L.HunterBossZ, 0)
			work.spray, work.number = 0, 0
		end,
		step = function(t: number)
			stand(V(20 - t * 3, 0.2, 74), V(6, 0, 98))
			local joint = Puppets.HunterBone("ShinL").Position
			local out = (hero.pos - joint).Unit
			if os.clock() > work.spray then
				work.spray = os.clock() + 0.1
				Effects.Spray(player, hero.character, joint + out * 2, out, hero.fx, true)
				Effects.Burst("sparks", joint + out * 2, 5)
			end
			if os.clock() > work.number then
				work.number = os.clock() + 0.24
				Effects.Number(joint + out * 3, Config.FormatNumber(2140 + math.random(0, 900)) .. "!", C.orange, 30)
			end
		end,
		cues = {
			{
				0.55,
				function()
					local p = V(0, 0.4, L.HunterBossZ)
					Effects.Ring(p, 46, 34, C.red, 1.7)
					Effects.Burst("dust", p + V(0, 1, 0), 20)
					Cam.Shake(0.7)
					Sounds.Play("Boom")
				end,
			},
		},
	},
	-- 12: victory and the name of the game
	{
		seconds = 2.6,
		camera = {
			{ 0, V(8, 3, 86), V(0, 60, 0), 66 },
			{ 2.6, V(3, 4, 98), V(0, 61, 0), 63 },
		},
		start = function()
			hunter("Hidden", L.HunterHidden.X, L.HunterHidden.Z)
			Puppets.Giant("Cheer", 0.5)
			stand(V(40, 0.2, -50), V(0, 0, 0))
			Sounds.Music("Victory")
			Hud.Flash(WHITE, 0.8, 0.5)
			logo()
		end,
		cues = {
			{
				0.1,
				function()
					Effects.Burst("gold", V(-22, 84, 26), 40)
				end,
			},
			{
				0.5,
				function()
					Effects.Burst("gold", V(24, 92, 26), 40)
				end,
			},
			{
				1,
				function()
					Effects.Burst("gold", V(0, 74, 34), 40)
				end,
			},
			{
				2.2,
				function()
					Hud.Fade(1, 0.35)
				end,
			},
		},
	},
}

Trailer.Scenes = SCENES
Trailer.Length = 0
for _, s in SCENES do
	Trailer.Length += s.seconds
end

------------------------------------------------------------------------
-- Playing it
------------------------------------------------------------------------
local function reset()
	show(set.lift4, false)
	show(set.lift8, false)
	show(set.gate, true)
	for _, item in set.robot do
		paint(item, false)
		item.part.Transparency = item.transparency
	end
	for _, list in set.dirt do
		for _, d in list do
			for _, b in d.bits do
				b.Transparency = 0
			end
		end
	end
	for _, d in set.moss do
		d.Transparency = 0
	end
	if words then
		words:Destroy()
		words = nil
	end
	hunter("Hidden", L.HunterHidden.X, L.HunterHidden.Z)
	Puppets.Giant("Kneel", 0)
	Sounds.Music(nil)
end

-- Plays the whole trailer; yields until it is over.
function Trailer.Play()
	reset()
	if not castHero() then
		return
	end
	Hud.Fade(1, 0)
	local keys = {}
	local from = 0
	for _, s in SCENES do
		for i, k in s.camera do
			local before = s.camera[i - 1]
			table.insert(keys, { t = from + k[1], from = k[2], look = k[3], fov = k[4], cut = i == 1 or before[1] == k[1] })
		end
		from += s.seconds
	end
	local shot = Cam.Hold()
	local t0 = os.clock()
	local index, sceneStart, cue = 0, 0, 1
	local function nextScene()
		local old = SCENES[index]
		if old then
			sceneStart += old.seconds
			if old.stop then
				old.stop()
			end
		end
		index += 1
		cue = 1
		local s = SCENES[index]
		if s then
			if s.start then
				s.start()
			end
			if s.text then
				caption(s.text, s.color, (s.textSeconds or s.seconds) - 0.35)
			end
		end
	end
	-- one step for the actors and the camera: a cut shows everything of the new scene at once
	RunService:BindToRenderStep("Trailer", Enum.RenderPriority.Camera.Value + 4, function()
		local now = os.clock() - t0
		local cut = false
		while index <= #SCENES and (index == 0 or now >= sceneStart + SCENES[index].seconds) do
			nextScene()
			cut = true
		end
		local s = SCENES[index]
		if not s then
			return
		end
		local t = now - sceneStart
		if s.step then
			s.step(t)
		end
		if cut then
			Puppets.Refresh()
		end
		while s.cues and s.cues[cue] and t >= s.cues[cue][1] do
			local fn = s.cues[cue][2]
			cue += 1
			fn()
		end
		shot.cf, shot.fov = Cam.At(keys, now)
	end)
	Hud.Fade(0, 0.5)
	while os.clock() - t0 < Trailer.Length do
		task.wait()
	end
	RunService:UnbindFromRenderStep("Trailer")
	Trailer.view()
	reset()
	Hud.Fade(0, 0.4)
end

------------------------------------------------------------------------
-- The owner's panel: film, look, leave
------------------------------------------------------------------------
local function hideRoblox(hidden: boolean)
	UserInputService.MouseIconEnabled = not hidden
	pcall(function()
		StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.All, not hidden)
	end)
end

-- Records the trailer. Returns the video or nil and the reason.
local function film()
	Hud.Fade(1, 0) -- the film starts in the dark
	local video, over = nil, false
	local ok, started = pcall(function()
		return CaptureService:StartVideoCaptureAsync(function(_, capture)
			video, over = capture, true
		end, {})
	end)
	if not ok or started.Name ~= "Success" then
		Hud.Fade(0, 0.3)
		return nil, if ok then started.Name else tostring(started)
	end
	Trailer.Play()
	pcall(function()
		CaptureService:StopVideoCapture()
	end)
	local t0 = os.clock()
	while not over and os.clock() - t0 < 15 do
		task.wait(0.1)
	end
	return video, if video then nil else "no video"
end

function Trailer.Start()
	prepare()
	Hud.Cinema(true)
	for _, b in Hud.bars do
		b.Visible = false -- the video fills the whole screen
	end
	local root = UI.Screen("Trailer", 30)
	local panel = UI.Panel(root, { AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -34), Size = UDim2.fromOffset(620, 178) }, C.cyan)
	UI.Label(panel, "🎬  РЕЖИМ ТРЕЙЛЕРА", { Position = UDim2.fromOffset(22, 14), Size = UDim2.new(1, -44, 0, 26), TextSize = 22, Font = UI.BLACK, TextColor3 = C.cyan })
	local status = UI.Label(panel, "", { Position = UDim2.fromOffset(22, 44), Size = UDim2.new(1, -44, 0, 56), TextSize = 15, TextWrapped = true, TextYAlignment = Enum.TextYAlignment.Top, TextColor3 = C.dim })
	status.Text =
		"Ролик длится 28 секунд. Открой игру на весь экран и нажми «ЗАПИСАТЬ»: Roblox сам снимет видео и предложит его сохранить. Этот режим видишь только ты, владелец игры."
	local last = nil
	local busy = false
	local share

	function Trailer.view()
		local shot = Cam.Hold()
		shot.cf, shot.fov = CFrame.lookAt(V(-46, 20, 96), V(0, 46, 0)), 66
	end
	local function during(fn)
		if busy then
			return
		end
		busy = true
		root.Visible = false
		hideRoblox(true)
		local ok, err = pcall(fn)
		hideRoblox(false)
		root.Visible = true
		busy = false
		if not ok then
			warn("[Trailer]", err)
			status.Text = "Ошибка: " .. tostring(err)
		end
	end
	local function button(name: string, text: string, color: Color3, x: number, w: number, onClick)
		return UI.Button(panel, { Name = name, Text = text, Color = color, Position = UDim2.fromOffset(x, 116), Size = UDim2.fromOffset(w, 44), TextSize = 16, OnClick = onClick })
	end
	button("TrailerFilm", "●  ЗАПИСАТЬ", C.red, 22, 180, function()
		during(function()
			local video, reason = film()
			last = video
			share.Visible = video ~= nil
			if video then
				status.Text =
					"Готово! Сохрани видео и посмотри его. Нужен файл? Нажми «СКАЧАТЬ». Загрузить на страницу игры: create.roblox.com → игра → Places → Videos."
				CaptureService:PromptSaveCapturesToGallery({ video }, function() end)
			else
				status.Text = "Roblox не смог записать видео на этом устройстве ("
					.. tostring(reason)
					.. "). Включи запись экрана телефона или компьютера и нажми «СМОТРЕТЬ»."
			end
		end)
	end)
	button("TrailerPlay", "▶  СМОТРЕТЬ", C.cyan, 212, 160, function()
		during(Trailer.Play)
	end)
	share = button("TrailerShare", "СКАЧАТЬ", C.green, 382, 110, function()
		if last then
			pcall(function()
				CaptureService:PromptShareCapture(Content.fromObject(last), "", function() end, function() end)
			end)
		end
	end)
	share.Visible = false
	button("TrailerExit", "ВЫЙТИ", C.steel, 502, 96, function()
		Net.Get("EndChoice"):FireServer("Lobby")
	end)
	Trailer.view()
end

return Trailer
