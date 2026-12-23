--!nonstrict
-- The final fight from inside the giant's head: the camera behind the lens, the frame of the cockpit,
-- fists, block, laser, and everything the server reports about the fight.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Config = require(Shared.Config)
local Monsters = require(Shared.Monsters)
local Net = require(Shared.Net)
local Cam = require(script.Parent.Cam)
local Controls = require(script.Parent.Controls)
local Effects = require(script.Parent.Effects)
local Hud = require(script.Parent.Hud)
local Puppets = require(script.Parent.Puppets)
local Sounds = require(script.Parent.Sounds)
local UI = require(script.Parent.UIKit)
local WorldUI = require(script.Parent.WorldUI)

local Cockpit = { inside = false }

local New, C = UI.New, UI.C
local V = Vector3.new
local rgb = Color3.fromRGB
local M = Enum.Material
local B = Config.Boss
local CENTER = Enum.TextXAlignment.Center
local me = Players.LocalPlayer
local FOV = 72

local function attr(name: string)
	return ReplicatedStorage:GetAttribute(name)
end
local function pilot(...)
	Net.Get("Pilot"):FireServer(...)
end
local function monster()
	return Monsters.Get(attr("Difficulty"))
end

------------------------------------------------------------------------
-- The frame around the view: steel struts and a dashboard that move with the camera
------------------------------------------------------------------------
local frame = nil
local function buildFrame()
	local folder = Instance.new("Folder")
	folder.Name = "Cockpit"
	folder.Parent = Workspace
	frame = { folder = folder, parts = {} }
	local function add(color: Color3, material, place)
		local p = Instance.new("Part")
		p.Anchored = true
		p.CanCollide = false
		p.CanTouch = false
		p.CanQuery = false
		p.CastShadow = false
		p.TopSurface = Enum.SurfaceType.Smooth
		p.BottomSurface = Enum.SurfaceType.Smooth
		p.Color = color
		p.Material = material
		p.Parent = folder
		table.insert(frame.parts, { part = p, place = place })
		return p
	end
	local steel, dark, bone, amber = rgb(30, 34, 37), rgb(17, 19, 21), rgb(120, 114, 100), rgb(255, 180, 92)
	-- place(w, h): w, h = half of the view 3 studs in front of the eye; returns size and place
	add(dark, M.Metal, function(w, h)
		return V(w * 2 + 3, 1.2, 1.2), CFrame.new(0, -h - 0.28, -3) * CFrame.Angles(math.rad(-16), 0, 0)
	end)
	add(steel, M.Metal, function(w, h)
		return V(w * 1.1, 0.42, 0.7), CFrame.new(0, -h + 0.06, -2.9) * CFrame.Angles(math.rad(-26), 0, 0)
	end)
	add(amber, M.Neon, function(w, h)
		return V(w * 0.9, 0.025, 0.03), CFrame.new(0, -h + 0.31, -2.95)
	end)
	add(steel, M.Metal, function(w, h)
		return V(w * 2 + 3, 0.8, 0.9), CFrame.new(0, h + 0.27, -3)
	end)
	for _, s in { -1, 1 } do
		add(steel, M.Metal, function(w, h)
			return V(0.8, h * 2 + 3, 0.9), CFrame.new(s * (w + 0.3), 0, -3) * CFrame.Angles(0, 0, math.rad(s * 5))
		end)
		add(dark, M.Metal, function(w, h)
			return V(1.9, 0.34, 0.5), CFrame.new(s * (w - 0.32), h - 0.3, -3.02) * CFrame.Angles(0, 0, math.rad(s * -42))
		end)
		add(dark, M.Metal, function(w, h)
			return V(2.2, 0.4, 0.5), CFrame.new(s * (w - 0.3), -h + 0.36, -3.02) * CFrame.Angles(0, 0, math.rad(s * 38))
		end)
		add(bone, M.Metal, function(w, h)
			return V(0.12, 0.12, 0.3), CFrame.new(s * (w - 0.52), h - 0.48, -2.8) * CFrame.Angles(0, 0, math.rad(45))
		end)
		add(bone, M.Metal, function(w, h)
			return V(0.12, 0.12, 0.3), CFrame.new(s * (w - 0.6), -h + 0.6, -2.8) * CFrame.Angles(0, 0, math.rad(45))
		end)
	end
end
local function dropFrame()
	if frame then
		frame.folder:Destroy()
		frame = nil
	end
end
local function moveFrame()
	local camera = Workspace.CurrentCamera
	if not frame or not camera then
		return
	end
	local hidden = Hud.inCinema or not Cockpit.inside
	local view = camera.ViewportSize
	local h = math.tan(math.rad(camera.FieldOfView / 2)) * 3
	local w = h * view.X / math.max(1, view.Y)
	local parts, frames = {}, {}
	for i, f in frame.parts do
		local size, place = f.place(w, h)
		if (f.part.Size - size).Magnitude > 0.01 then
			f.part.Size = size
		end
		parts[i] = f.part
		frames[i] = if hidden then CFrame.new(0, -300, 0) else camera.CFrame * place
	end
	Workspace:BulkMoveTo(parts, frames, Enum.BulkMoveMode.FireCFrameChanged)
end

------------------------------------------------------------------------
-- Interface
------------------------------------------------------------------------
local ui = nil
local ADVICE = {
	Swipe = { "BLOCK", "raise the arms" },
	Beam = { "STEP ASIDE", "leave the light" },
	Stomp = { "STEP BACK", "get away from it" },
}
local function buildUI()
	local root = UI.Screen("Cockpit", 6)
	table.insert(Hud.hideInCinema, root)
	ui = { root = root }
	local fight = New("Frame", { Name = "Fight", BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Parent = root })
	ui.fight = fight
	-- the monster: a name and a thin line
	ui.name = UI.Label(fight, "", { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 12), Size = UDim2.fromOffset(460, 22), Font = UI.TITLE, TextSize = 19, TextXAlignment = CENTER })
	ui.boss = UI.Bar(fight, C.red, { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 40), Size = UDim2.fromOffset(460, 5) })
	ui.info = UI.Label(fight, "", { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 50), Size = UDim2.fromOffset(460, 18), TextSize = 13, TextColor3 = C.dim, TextXAlignment = CENTER })
	-- what comes now
	local call = New("Frame", { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 176), Size = UDim2.fromOffset(420, 84), BackgroundTransparency = 1, Visible = false, Parent = fight })
	ui.call = call
	ui.callText = UI.Label(call, "", { Size = UDim2.new(1, 0, 0, 50), Font = UI.TITLE, TextSize = 46, TextColor3 = C.gold, TextXAlignment = CENTER })
	UI.Stroke(C.ink, 2, 0.25, true).Parent = ui.callText
	ui.callSub = UI.Label(call, "", { Position = UDim2.fromOffset(0, 50), Size = UDim2.new(1, 0, 0, 18), TextSize = 15, TextXAlignment = CENTER })
	ui.callBar = UI.Bar(call, C.gold, { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 74), Size = UDim2.fromOffset(220, 4) })
	-- our giant
	local titan = New("Frame", { Name = "Titan", AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -20), Size = UDim2.fromOffset(330, 46), BackgroundTransparency = 1, Parent = fight })
	UI.Label(titan, "TITAN", { Size = UDim2.fromOffset(120, 24), Font = UI.TITLE, TextSize = 17 })
	ui.titanText = UI.Label(titan, "", { AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), Size = UDim2.fromOffset(160, 24), Font = UI.TITLE, TextSize = 22, TextXAlignment = Enum.TextXAlignment.Right })
	ui.titan = UI.Bar(titan, C.text, { Position = UDim2.fromOffset(0, 30), Size = UDim2.new(1, 0, 0, 5) })
	ui.shield = UI.Label(titan, "", { Position = UDim2.fromOffset(76, 3), Size = UDim2.fromOffset(120, 20), TextSize = 13, TextColor3 = C.gold })
	-- buttons
	local pad = New("Frame", { Name = "Buttons", AnchorPoint = Vector2.new(1, 1), Position = UDim2.new(1, -20, 1, -18), Size = UDim2.fromOffset(290, 250), BackgroundTransparency = 1, Parent = fight })
	local function round(name: string, x: number, y: number, size: number, text: string, key: string, color: Color3)
		local b = New("TextButton", {
			Name = name,
			AutoButtonColor = false,
			Text = "",
			AnchorPoint = Vector2.new(0.5, 0.5),
			Position = UDim2.fromOffset(x, y),
			Size = UDim2.fromOffset(size, size),
			BackgroundColor3 = C.glass,
			BackgroundTransparency = 0.3,
			Parent = pad,
		}, { UI.Corner(1, true), UI.Stroke(color, 2.5, 0.15) })
		UI.Label(b, text, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, if UI.Touch then 0.5 else 0.44), Size = UDim2.new(1, 0, 0, 24), Font = UI.TITLE, TextSize = math.floor(size * 0.17), TextXAlignment = CENTER })
		UI.Label(b, key, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.68), Size = UDim2.new(1, 0, 0, 16), TextSize = 12, TextColor3 = C.dim, TextXAlignment = CENTER, Visible = not UI.Touch })
		return b
	end
	ui.punch = round("PunchButton", 210, 170, 134, "PUNCH", "CLICK", C.gold)
	ui.block = round("BlockButton", 92, 200, 98, "BLOCK", "HOLD F", C.text)
	ui.laser = round("LaserButton", 118, 82, 98, "LASER", "E", C.red)
	ui.charge = UI.Bar(ui.laser, C.red, { AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -16), Size = UDim2.fromOffset(48, 4) })
	UI.Hold(ui.punch, function(down)
		Cockpit.punching = down
	end, fight)
	UI.Hold(ui.block, function(down)
		Cockpit.Block(down)
	end, fight)
	UI.Hold(ui.laser, function(down)
		if down then
			Cockpit.Laser()
		end
	end, fight)
end

local function callOut(kind: string, seconds: number)
	local text = ADVICE[kind]
	ui.callText.Text = text[1]
	ui.callSub.Text = if kind == "Swipe" and not UI.Touch then "hold F" else text[2]
	ui.call.Visible = true
	Cockpit.warn = { start = os.clock(), time = seconds }
end
local function verdict(text: string, color: Color3)
	Cockpit.warn = nil
	ui.call.Visible = true
	ui.callText.Text = text
	ui.callText.TextColor3 = color
	ui.callSub.Text = ""
	ui.callBar.frame.Visible = false
	local mine = {}
	Cockpit.said = mine
	task.delay(0.9, function()
		if Cockpit.said == mine and not Cockpit.warn then
			ui.call.Visible = false
		end
	end)
end

------------------------------------------------------------------------
-- What the pilot does
------------------------------------------------------------------------
local lastPunch, blocking = 0, false
local function fighting(): boolean
	return Cockpit.inside and attr("Phase") == "Boss" and not Hud.inCinema and (attr("BossHP") or 0) > 0
end
function Cockpit.Block(on: boolean)
	if on and not fighting() then
		return
	end
	if blocking ~= on then
		blocking = on
		pilot("Block", on)
		if on then
			Sounds.Play("Servo", { pitch = 1.3 })
		end
	end
end
function Cockpit.Laser()
	if fighting() and (attr("GCharge") or 0) >= 100 then
		pilot("Laser")
	end
end
local function punch()
	if blocking or os.clock() - lastPunch < B.punchEvery then
		return
	end
	lastPunch = os.clock()
	pilot("Punch")
end

-- the stick or WASD: x = right, z = towards the monster
local controls = nil
local function stick(): (number, number)
	if not controls then
		controls = false
		task.spawn(function()
			pcall(function()
				local module = me:WaitForChild("PlayerScripts"):WaitForChild("PlayerModule", 5)
				controls = require(module):GetControls()
			end)
		end)
	end
	if controls then
		local ok, v = pcall(function()
			return controls:GetMoveVector()
		end)
		if ok and v then
			return v.X, -v.Z
		end
	end
	local x, z = 0, 0
	local function key(code: Enum.KeyCode): number
		return if UserInputService:IsKeyDown(code) then 1 else 0
	end
	x = key(Enum.KeyCode.D) - key(Enum.KeyCode.A)
	z = key(Enum.KeyCode.W) - key(Enum.KeyCode.S)
	return x, z
end

------------------------------------------------------------------------
-- What the server reports
------------------------------------------------------------------------
local on = {}
Cockpit.on = on
local function chest(x: number?, y: number?, z: number?): Vector3
	return (Puppets.GiantBone("Torso") * CFrame.new(x or 0, 18 + (y or 0), 12 + (z or 0))).Position
end

function on.Attack(d)
	ui.callText.TextColor3 = C.gold
	ui.callBar.frame.Visible = true
	if Cockpit.inside then
		callOut(d.kind, d.time)
	end
	if d.kind == "Swipe" then
		Puppets.Windup(d.time + 0.1)
		Sounds.Play("Servo", { pitch = 0.6, volume = 1.5 })
	elseif d.kind == "Beam" then
		Sounds.Play("Awaken", { pitch = 2.2, length = 1.4, volume = 0.6 })
	else
		Sounds.Play("Rumble", { length = 1.4 })
	end
end
function on.Punch(d)
	Puppets.GiantPunch(d.hand)
	Sounds.Play("Swish", { pitch = 0.8, volume = 0.8 })
	if d.player == me and not d.hit then
		Hud.Toast("Too far!  Step closer", "bad")
	end
end
function on.Laser()
	Puppets.GiantLaser()
	Sounds.Play("GiantLaser", { volume = 1.4 })
	task.delay(0.45, function()
		local eye = function()
			return Puppets.GiantEyes() - V(0, 2.5, 0)
		end
		Effects.Ray(eye, Puppets.HunterChest, C.gold, 4, 0.7)
		Cam.Shake(0.45)
		if Cockpit.inside then
			Hud.Flash(C.gold, 0.25, 0.5)
		end
	end)
end
function on.BossHit(d)
	local pos = Puppets.HunterChest()
	local side = V(math.random(-9, 9), math.random(-3, 9), 0)
	if d.by == "Drones" then
		Effects.Burst("nano", pos + side, 4)
		return
	end
	local camera = Workspace.CurrentCamera
	local front = pos + (camera.CFrame.Position - pos).Unit * 9
	Effects.Number(front + side + V(0, 6, 0), Config.FormatNumber(d.damage) .. (if d.crit then "!" else ""), if d.crit then C.orange else C.text, if d.by == "Laser" then 46 elseif d.crit then 40 else 28)
	Effects.Burst("sparks", front, if d.crit then 30 else 16)
	if d.by == "Laser" then
		Effects.Explosion(front, 2)
	else
		Sounds.Play("Clang", { volume = 1.2, pitch = 0.62 })
		Sounds.Play("Boom", { volume = 0.35, pitch = 1.5 })
		Cam.Shake(if d.player == me then 0.32 else 0.15)
	end
end
function on.MonsterBeam(d)
	local ground = V(d.x, 40, d.z)
	Effects.Ray(Puppets.HunterEye, function()
		return ground
	end, monster().beam, 5, 0.6)
	Sounds.Play("Beam", { volume = 1.4 })
	Effects.Explosion(V(d.x, 4, d.z), 1.4, true)
end
function on.GiantHit(d)
	local r = d.result
	if r == "Miss" then
		verdict("DODGED", C.text)
		return
	elseif r == "Shield" then
		Effects.Bubble(chest(0, 0, -12), 58, C.gold, 0.7, M.ForceField, 0.2)
		Sounds.Play("Shield", { volume = 1.6 })
		verdict("SHIELD", C.gold)
		return
	end
	if d.kind == "Beam" then
		Effects.Explosion(chest(), 1.4)
	end
	if r == "Perfect" then
		Sounds.Play("Clang", { volume = 1.8, pitch = 0.8 })
		Sounds.Play("Crit")
		Effects.Burst("sparks", chest(0, 10, 16), 40)
		Cam.Shake(0.4)
		verdict("PERFECT!  HIT IT", C.gold)
		return
	end
	local hard = r == "Hit"
	Puppets.GiantStagger(if hard then 1 else 0.35)
	Cam.Shake(if hard then 1 else 0.4)
	Sounds.Play(if hard then "Crash" else "Clang", { volume = 1.3, pitch = if hard then 1 else 0.7 })
	Effects.Burst("sparks", chest(0, 8, 14), if hard then 34 else 18)
	if Cockpit.inside and hard then
		Hud.Flash(C.red, 0.45, 0.6)
	end
	verdict(if hard then "-" .. math.floor((d.damage or 0) / B.giantMaxHP * 100 + 0.5) .. "%" else "BLOCKED", if hard then C.red else C.text)
end
function on.Shock(d)
	Effects.Ring(d.pos + V(0, 0.4, 0), 120, d.reach, monster().color, 3)
	for i = 0, 7 do
		local a = i * math.pi / 4
		Effects.Burst("dust", d.pos + V(math.sin(a) * 14, 1, math.cos(a) * 14), 6)
	end
	Cam.Shake(0.7)
	Sounds.Play("Boom", { volume = 1.3 })
end
function on.ShieldUp()
	Sounds.Play("Shield")
end
function on.Rage()
	Sounds.Play("Roar")
	Sounds.Play("Scream", { volume = 0.7 })
	Cam.Shake(0.6)
	Hud.Announce(monster().name .. " IS FURIOUS", C.red, 2.4)
end
function on.GiantHeal()
	for i = 1, 6 do
		task.delay(i * 0.1, function()
			Effects.Burst("nano", chest(math.random(-14, 14), math.random(-10, 14), 2), 12)
		end)
	end
	if Cockpit.inside then
		Hud.Flash(C.green, 0.2, 0.7)
	end
	Sounds.Play("Repair")
end

------------------------------------------------------------------------
-- The camera behind the lens
------------------------------------------------------------------------
local shot = nil
local look = nil
local roll = 0
local function camera(dt: number)
	if Hud.inCinema then
		look = nil
		return -- a cutscene owns the camera
	end
	if not Cam.Owns(shot) then
		shot = Cam.Hold()
	end
	local head = Puppets.GiantBone("Head")
	local eye = (head * CFrame.new(0, 10, 15.5)).Position
	local goal = if Puppets.hunter.shown then Puppets.HunterChest():Lerp(Puppets.HunterEye(), 0.8) else eye + V(0, -6, 80)
	-- never straight down: the monster has to be in front of the glass
	local flat = V(goal.X - eye.X, 0, goal.Z - eye.Z).Magnitude
	goal = V(goal.X, math.max(goal.Y, eye.Y - flat * 0.52), goal.Z)
	look = if look then look:Lerp(goal, 1 - math.exp(-7 * dt)) else goal
	local want = -head.RightVector.Y * 0.8
	roll += (want - roll) * math.min(1, dt * 10)
	-- the punch throws the view a little to the side
	local p = Puppets.giant.punch
	local kick = 0
	if p then
		local s = os.clock() - p.start
		kick = math.sin(math.clamp(s / 0.45, 0, 1) * math.pi) * (if p.hand == "L" then 1 else -1)
	end
	shot.cf = CFrame.lookAt(eye, look) * CFrame.Angles(math.sin(os.clock() * 1.3) * 0.004, 0, roll + kick * 0.03)
	shot.fov = FOV - math.abs(kick) * 3
end

local function enter()
	if Cockpit.inside then
		return
	end
	Cockpit.inside = true
	Puppets.Giant("Fight")
	buildFrame()
	Sounds.Play("Door")
	Hud.Fade(1, 0)
	Hud.Fade(0, 0.8)
	look, roll = nil, 0
end
local function leave()
	if not Cockpit.inside then
		return
	end
	Cockpit.inside = false
	Cockpit.punching = false
	Cockpit.Block(false)
	dropFrame()
	if Cam.Owns(shot) then
		Cam.Stop()
	end
	shot = nil
	ui.fight.Visible = false
end

local lastSent, sentX, sentZ = 0, 0, 0
local function update(dt: number)
	if not Cockpit.inside then
		return
	end
	camera(dt)
	local fight = attr("Phase") == "Boss"
	if ui.fight.Visible ~= fight then
		ui.fight.Visible = fight
	end
	if not fight then
		return
	end
	-- input
	local x, z = 0, 0
	if fighting() then
		x, z = stick()
		local run = WorldUI.run
		if (Cockpit.punching or Controls.held or (run ~= nil and run.stats.auto)) and not WorldUI.ShopOpen() then
			punch()
		end
	elseif blocking then
		Cockpit.Block(false)
	end
	local t = os.clock()
	if t - lastSent > 0.1 and (math.abs(x - sentX) + math.abs(z - sentZ) > 0.05) then
		lastSent, sentX, sentZ = t, x, z
		pilot("Move", x, z)
	end
	-- numbers
	local def = monster()
	local hp, max = attr("BossHP") or 0, math.max(1, attr("BossMaxHP") or 1)
	local g = (attr("GiantHP") or 0) / math.max(1, attr("GiantMaxHP") or 1)
	ui.name.Text = def.name
	ui.boss.Set(hp / max)
	local left = math.max(0, (attr("PhaseEnd") or 0) - Workspace:GetServerTimeNow())
	ui.info.Text = string.format("%d%%   ·   %s", math.ceil(hp / max * 100), Config.FormatTime(left))
	ui.info.TextColor3 = if left < 30 then C.red else C.dim
	ui.titan.Set(g)
	ui.titan.Color(if g < 0.3 then C.red else C.text)
	ui.titanText.Text = math.ceil(g * 100) .. "%"
	ui.titanText.TextColor3 = if g < 0.3 then C.red else C.text
	local shields = attr("GiantShield") or 0
	ui.shield.Text = if shields > 0 then "SHIELD x" .. shields else ""
	local charge = (attr("GCharge") or 0) / 100
	ui.charge.Set(charge)
	local full = charge >= 1
	ui.laser.BackgroundColor3 = if full then C.red:Lerp(C.ink, 0.35 + 0.2 * math.sin(t * 8)) else C.glass
	ui.laser.BackgroundTransparency = if full then 0.1 else 0.45
	ui.block.BackgroundColor3 = if blocking then C.text:Lerp(C.ink, 0.45) else C.glass
	local ready = math.clamp((t - lastPunch) / B.punchEvery, 0, 1)
	ui.punch.BackgroundTransparency = 0.55 - 0.25 * ready
	local size = if ready < 0.3 then 124 else 134
	ui.punch.Size = UDim2.fromOffset(size, size)
	local w = Cockpit.warn
	if w then
		local k = (t - w.start) / w.time
		ui.callBar.Set(1 - math.clamp(k, 0, 1), true)
		if k > 1.6 then
			Cockpit.warn = nil
			ui.call.Visible = false
		end
	end
end

-- keys that mean something else inside the giant; true = used
function Cockpit.Key(name: string, down: boolean): boolean
	if not fighting() then
		return false
	end
	if name == "F" or name == "Space" or name == "MouseButton2" or name == "ButtonL2" then
		Cockpit.Block(down)
		return true
	elseif name == "E" or name == "Q" or name == "ButtonX" then
		if down then
			Cockpit.Laser()
		end
		return true
	end
	return false
end

function Cockpit.Start()
	buildUI()
	ui.fight.Visible = false
	local function changed()
		if me:GetAttribute("Cockpit") then
			enter()
		else
			leave()
		end
	end
	me:GetAttributeChangedSignal("Cockpit"):Connect(changed)
	changed()
	local function nameOf(input: InputObject): string
		return if input.UserInputType == Enum.UserInputType.MouseButton2 then "MouseButton2" else input.KeyCode.Name
	end
	UserInputService.InputBegan:Connect(function(input, processed)
		if not processed or input.KeyCode == Enum.KeyCode.Space then
			Cockpit.Key(nameOf(input), true)
		end
	end)
	UserInputService.InputEnded:Connect(function(input)
		local name = nameOf(input)
		if name ~= "E" and name ~= "Q" and name ~= "ButtonX" then
			Cockpit.Key(name, false)
		end
	end)
	RunService.RenderStepped:Connect(update)
	RunService:BindToRenderStep("CockpitFrame", Enum.RenderPriority.Camera.Value + 6, moveFrame)
end

return Cockpit
