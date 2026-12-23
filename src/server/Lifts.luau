--!nonstrict
-- Mag-lifts: one hovering platform per zone of the giant, on a pylon with glowing rails.
-- Only the lift of the zone being cleaned exists; when the zone is done it sinks and fades away
-- and the next one rises next to the next zone.
-- Riders hold E / Q (or the on-screen buttons); a PrismaticConstraint servo moves the platform.
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local Config = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared").Config)
local Build = require(script.Parent.Build)

local Lifts = {}

local V = Vector3.new
local FRAME = Color3.fromRGB(46, 50, 60)
local STRIPE = Color3.fromRGB(255, 196, 40)
local SPEED = 15 -- studs per second
local REST = 1.1 -- height of the platform's centre when it lies on the pad

-- Pylon side (the side of the platform the pylon stands on, away from the giant).
local DIRS = {
	["+X"] = V(1, 0, 0),
	["-X"] = V(-1, 0, 0),
	["+Z"] = V(0, 0, 1),
	["-Z"] = V(0, 0, -1),
}

local function remember(model: Instance)
	for _, d in model:GetDescendants() do
		if d:IsA("BasePart") and d:GetAttribute("BaseTransparency") == nil then
			d:SetAttribute("BaseTransparency", d.Transparency)
		end
	end
end

local function fade(model: Instance, visible: boolean, seconds: number)
	for _, d in model:GetDescendants() do
		if d:IsA("BasePart") then
			local target = if visible then (d:GetAttribute("BaseTransparency") or 0) else 1
			if visible then
				d.Transparency = 1
			end
			TweenService:Create(d, TweenInfo.new(seconds, Enum.EasingStyle.Quad), { Transparency = target }):Play()
		end
	end
end

-- Builds a lift. def = { x, z, sx, sz, h, pylon }. accent = glow colour. Returns a lift object.
function Lifts.Create(parent: Instance, id: number, def, accent: Color3)
	local model = Instance.new("Model")
	model.Name = "Lift" .. id
	local out = DIRS[def.pylon] or DIRS["+X"]
	local side = V(out.Z, 0, -out.X) -- along the pylon face
	local alongX = math.abs(out.X) > 0
	local center = V(def.x, 0, def.z)
	local halfDepth = if alongX then def.sx / 2 else def.sz / 2
	local halfWidth = if alongX then def.sz / 2 else def.sx / 2
	local pylonPos = center + out * (halfDepth + 1.6)
	local topY = def.h + 7

	-- base pad with hazard stripes
	Build.Box(model, V(def.sx + 3, 0.6, def.sz + 3), CFrame.new(center + V(0, 0.3, 0)), Color3.fromRGB(58, 60, 66), Enum.Material.DiamondPlate)
	for _, k in { -1, 1 } do
		local size = if alongX then V(0.7, 0.06, def.sz + 3) else V(def.sx + 3, 0.06, 0.7)
		Build.Decor(model, size, CFrame.new(center + V(0, 0.63, 0) + out * k * (halfDepth + 1.1)), STRIPE, Enum.Material.SmoothPlastic)
	end

	-- pylon: two columns with neon rails, cross braces and a head with a beacon
	for _, k in { -1, 1 } do
		local colPos = pylonPos + side * k * (halfWidth - 0.8)
		Build.Box(model, V(1.6, topY, 1.6), CFrame.new(colPos + V(0, topY / 2, 0)), FRAME, Enum.Material.Metal)
		local rail = Build.Decor(model, V(0.35, topY - 2, 0.35), CFrame.new(colPos - out * 0.95 + V(0, topY / 2, 0)), accent, Enum.Material.Neon)
		rail:AddTag("Flicker")
	end
	local span = halfWidth * 2 - 1.6
	for y = 9, topY - 2, 11 do
		local p = pylonPos + V(0, y, 0)
		Build.Box(model, V(0.8, 0.8, span), CFrame.lookAt(p, p + side), FRAME, Enum.Material.Metal)
		local d = pylonPos + V(0, y + 5.5, 0)
		Build.Decor(model, V(0.5, 0.5, math.sqrt(span * span + 100)), CFrame.lookAt(d, d + side) * CFrame.Angles(math.atan2(10, span), 0, 0), FRAME, Enum.Material.Metal)
	end
	local headPos = pylonPos + V(0, topY + 1, 0)
	Build.Box(model, V(halfWidth * 2 + 1, 2, 2.6), CFrame.lookAt(headPos, headPos + out) * CFrame.Angles(0, 0, 0), FRAME, Enum.Material.Metal)
	local beacon = Build.Ball(model, 1.4, headPos + V(0, 1.7, 0), Color3.fromRGB(255, 170, 40), Enum.Material.Neon)
	beacon:AddTag("Blink")
	Build.Light(beacon, Color3.fromRGB(255, 170, 40), 14, 1)
	local signPos = pylonPos - out * 0.95 + V(0, 4.2, 0)
	local sign = Build.Box(model, V(math.min(5, span - 0.4), 2.2, 0.3), CFrame.lookAt(signPos, signPos - out), Color3.fromRGB(20, 22, 28), Enum.Material.SmoothPlastic)
	Build.Sign(sign, Enum.NormalId.Front, "LIFT  E ▲  Q ▼", accent, nil, Enum.Font.GothamBlack)

	-- fixed anchor + the moving platform
	local anchor = Build.Box(model, V(1, 1, 1), CFrame.new(center + V(0, 0.5, 0)), FRAME, Enum.Material.Metal, { Transparency = 1, CanCollide = false, CanQuery = false, Name = "Anchor" })
	anchor:SetAttribute("BaseTransparency", 1)
	local platform = Build.Box(model, V(def.sx, 1, def.sz), CFrame.new(center + V(0, REST, 0)), Color3.fromRGB(70, 76, 88), Enum.Material.DiamondPlate, { Anchored = false, Name = "Platform" })
	platform.CustomPhysicalProperties = PhysicalProperties.new(5, 1, 0, 1, 1)
	platform:SetAttribute("LiftId", id)
	local function weld(p: BasePart)
		p.Anchored = false
		p.Massless = true
		local w = Instance.new("WeldConstraint")
		w.Part0 = platform
		w.Part1 = p
		w.Parent = p
		p:SetAttribute("LiftId", id)
	end
	weld(Build.Box(model, V(def.sx - 0.6, 0.3, def.sz - 0.6), CFrame.new(center + V(0, 0.45, 0)), accent, Enum.Material.Neon, { CanCollide = false, CanQuery = false }))
	-- glass railings (low on the giant's side so you can scrub over it)
	for _, dir in { DIRS["+X"], DIRS["-X"], DIRS["+Z"], DIRS["-Z"] } do
		if dir == out then
			continue
		end
		local towardGiant = dir == -out
		local h = if towardGiant then 1.4 else 3.2
		local half = if math.abs(dir.X) > 0 then def.sx / 2 else def.sz / 2
		local length = if math.abs(dir.X) > 0 then def.sz else def.sx
		local pos = center + dir * (half - 0.2) + V(0, 1.6 + h / 2, 0)
		local look = CFrame.lookAt(pos, pos + dir)
		weld(Build.Box(model, V(length, h, 0.25), look, Color3.fromRGB(150, 220, 255), Enum.Material.Glass, { Transparency = 0.6, CanQuery = false }))
		weld(Build.Box(model, V(length, 0.4, 0.5), look * CFrame.new(0, h / 2 + 0.2, 0), STRIPE, Enum.Material.Metal, { CanQuery = false }))
	end
	-- control post
	local postPos = center + out * (halfDepth - 0.9) + side * (halfWidth - 1.2)
	weld(Build.Box(model, V(0.8, 3.2, 0.8), CFrame.new(postPos + V(0, 3.2, 0)), FRAME, Enum.Material.Metal, { CanQuery = false }))
	weld(Build.Box(model, V(1.6, 0.8, 1.6), CFrame.new(postPos + V(0, 5.2, 0)), Color3.fromRGB(30, 32, 38), Enum.Material.Metal, { CanQuery = false }))
	weld(Build.Box(model, V(0.6, 0.2, 0.6), CFrame.new(postPos + V(-0.35, 5.65, 0)), Color3.fromRGB(80, 255, 120), Enum.Material.Neon, { CanCollide = false, CanQuery = false }))
	weld(Build.Box(model, V(0.6, 0.2, 0.6), CFrame.new(postPos + V(0.35, 5.65, 0)), Color3.fromRGB(255, 90, 80), Enum.Material.Neon, { CanCollide = false, CanQuery = false }))

	-- PrismaticConstraint servo: the platform slides along world Y (no rotation allowed)
	local a0 = Instance.new("Attachment")
	a0.Name = "A0"
	a0.Axis = V(0, 1, 0)
	a0.SecondaryAxis = V(1, 0, 0)
	a0.Parent = anchor
	local a1 = Instance.new("Attachment")
	a1.Name = "A1"
	a1.Axis = V(0, 1, 0)
	a1.SecondaryAxis = V(1, 0, 0)
	a1.Position = V(0, -0.6, 0)
	a1.Parent = platform
	local slider = Instance.new("PrismaticConstraint")
	slider.Attachment0 = a0
	slider.Attachment1 = a1
	slider.ActuatorType = Enum.ActuatorType.Servo
	slider.ServoMaxForce = 1e9
	slider.Speed = SPEED
	slider.LimitsEnabled = true
	slider.LowerLimit = 0
	slider.UpperLimit = def.h
	slider.TargetPosition = 0
	slider.Parent = platform

	-- call button on the pad: brings the platform down for teammates on the ground
	local callBox = Build.Box(model, V(1.2, 3, 1.2), CFrame.new(pylonPos + side * (halfWidth + 1.2) + V(0, 1.5, 0)), FRAME, Enum.Material.Metal)
	Build.Box(model, V(0.8, 0.8, 0.2), CFrame.lookAt(callBox.Position + V(0, 0.8, 0), callBox.Position + V(0, 0.8, 0) - out) * CFrame.new(0, 0, -0.65), accent, Enum.Material.Neon, { CanCollide = false })
	local prompt = Instance.new("ProximityPrompt")
	prompt.ActionText = "Call lift"
	prompt.ObjectText = "Mag-lift"
	prompt.KeyboardKeyCode = Enum.KeyCode.F
	prompt.GamepadKeyCode = Enum.KeyCode.ButtonX
	prompt.HoldDuration = 0
	prompt.MaxActivationDistance = 10
	prompt.RequiresLineOfSight = false
	prompt.Parent = callBox

	-- the station that buys the dust: a hopper with a glowing mouth, beside the pad
	local shop = center + out * (halfDepth + 9) + side * 4
	local dark, rust = Color3.fromRGB(52, 55, 58), Color3.fromRGB(150, 96, 44)
	local amber = Color3.fromRGB(255, 180, 92)
	local V90 = CFrame.Angles(0, 0, math.rad(90))
	Build.Cyl(model, 0.3, Config.Tank.sellRadius * 2, CFrame.new(shop + V(0, 0.27, 0)) * V90, Color3.fromRGB(66, 67, 68), Enum.Material.Concrete, { CanCollide = false })
	for i = 0, 3 do
		local a = i * math.pi / 2 + math.pi / 4
		local at = CFrame.new(shop + V(0, 0.45, 0)) * CFrame.Angles(0, a, 0) * CFrame.new(0, 0, Config.Tank.sellRadius - 1.4)
		Build.Decor(model, V(5, 0.1, 0.5), at, amber, Enum.Material.Neon)
	end
	Build.Cyl(model, 4.4, 6.4, CFrame.new(shop + V(0, 2.4, 0)) * V90, dark, Enum.Material.Metal)
	Build.Cyl(model, 0.8, 7.2, CFrame.new(shop + V(0, 4.6, 0)) * V90, rust, Enum.Material.CorrodedMetal)
	local mouth = Build.Cyl(model, 0.5, 5.6, CFrame.new(shop + V(0, 4.9, 0)) * V90, amber, Enum.Material.Neon, { CanCollide = false })
	Build.Light(mouth, amber, 22, 1.6)
	for i = 0, 2 do
		local a = i * math.pi * 2 / 3
		Build.Box(model, V(0.9, 5.2, 0.9), CFrame.new(shop + V(math.sin(a) * 3.5, 2.6, math.cos(a) * 3.5)), rust, Enum.Material.CorrodedMetal)
	end
	local board = Build.Billboard(mouth, 11, 3.4, 5.2, 170)
	Build.Text(board, "SELL DUST", amber, { Font = Enum.Font.GothamBlack })

	remember(model)
	model.Parent = parent
	pcall(function()
		platform:SetNetworkOwner(nil)
	end)

	local lift = {
		id = id,
		model = model,
		platform = platform,
		slider = slider,
		def = def,
		removed = false,
		lastRider = os.clock(),
		shop = shop,
	}
	local function height(): number
		return platform.Position.Y - REST
	end

	-- Safety net: if the servo does not get the platform where it should go (something is in the way),
	-- the platform is anchored and moved step by step, so the cleaning can always go on.
	local function takeOver()
		warn(string.format("Lift %d is stuck at %.1f, moving it without the servo", id, height()))
		slider.Enabled = false
		platform.Anchored = true
		local loop
		loop = RunService.PreSimulation:Connect(function(dt: number)
			if not platform.Parent then
				loop:Disconnect()
				return
			end
			local y = height()
			local step = math.clamp(slider.TargetPosition - y, -SPEED * dt, SPEED * dt)
			platform.AssemblyLinearVelocity = V(0, step / dt, 0) -- takes the riders along
			if step ~= 0 then
				platform.CFrame = CFrame.new(center + V(0, REST + y + step, 0)) -- the welded parts follow
			end
		end)
	end
	task.spawn(function()
		local last, still = 0, 0
		while still < 3 do
			task.wait(0.5)
			if lift.removed or not platform.Parent then
				return
			end
			local y = height()
			still = if math.abs(slider.TargetPosition - y) > 1 and math.abs(y - last) < 0.3 then still + 1 else 0
			last = y
		end
		takeOver()
	end)

	-- direction: 1 = up, -1 = down, 0 = stop where it is
	function lift.Move(direction: number)
		if lift.removed then
			return
		end
		if direction > 0 then
			slider.TargetPosition = def.h
		elseif direction < 0 then
			slider.TargetPosition = 0
		else
			slider.TargetPosition = math.clamp(height(), 0, def.h)
		end
	end

	-- Is this character standing on the platform?
	function lift.HasRider(root: BasePart): boolean
		if lift.removed or not platform.Parent then
			return false
		end
		local d = root.Position - platform.Position
		return math.abs(d.X) <= def.sx / 2 + 1 and math.abs(d.Z) <= def.sz / 2 + 1 and d.Y > 0 and d.Y < 7.5
	end

	-- The platform comes down on this character: put it on top instead of squeezing it.
	function lift.PickUp(character: Model, root: BasePart): boolean
		if not platform.Parent or slider.TargetPosition > height() - 0.5 then
			return false
		end
		local d = root.Position - platform.Position
		if math.abs(d.X) > def.sx / 2 + 1 or math.abs(d.Z) > def.sz / 2 + 1 or d.Y > 0 or d.Y < -9 then
			return false
		end
		local x = math.clamp(d.X, 2 - def.sx / 2, def.sx / 2 - 2)
		local z = math.clamp(d.Z, 2 - def.sz / 2, def.sz / 2 - 2)
		character:PivotTo(root.CFrame.Rotation + platform.Position + V(x, 4, z))
		return true
	end

	prompt.Triggered:Connect(function()
		lift.Move(-1)
	end)

	function lift.Remove(seconds: number?)
		if lift.removed then
			return
		end
		lift.removed = true
		prompt.Enabled = false
		slider.TargetPosition = 0
		local t = seconds or 1.5
		local wait = math.clamp(height() / SPEED, 0, 9) + 0.6
		task.delay(wait, function()
			if model.Parent then
				fade(model, false, t)
				task.delay(t + 0.1, function()
					model:Destroy()
				end)
			end
		end)
	end

	fade(model, true, 1.2)
	return lift
end

-- removes every lift at once
function Lifts.Clear(parent: Instance)
	for _, c in parent:GetChildren() do
		if string.match(c.Name, "^Lift%d+$") then
			c:Destroy()
		end
	end
end

return Lifts
