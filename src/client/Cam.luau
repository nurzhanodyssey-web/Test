--!nonstrict
-- Camera work: scripted shots for the cutscenes, shake, and a wider view while running.
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Cam = {}

Cam.shakeOn = function()
	return true
end
local BASE_FOV = 70
local trauma = 0
local shot = nil
local fovBonus, fovNow = 0, 0

-- strength 0..1; at = where it happens (weaker when far away)
function Cam.Shake(strength: number, at: Vector3?, reach: number?)
	local camera = Workspace.CurrentCamera
	if at and camera then
		local d = (camera.CFrame.Position - at).Magnitude
		strength *= math.clamp(1 - d / (reach or 260), 0, 1)
	end
	trauma = math.min(1, trauma + strength)
end

-- Extra field of view (running, boosts).
function Cam.Wide(degrees: number)
	fovBonus = degrees
end

-- Does this hold (from Cam.Hold) still have the camera?
function Cam.Owns(hold): boolean
	return hold ~= nil and shot == hold
end

function Cam.Busy(): boolean
	return shot ~= nil
end

local function catmull(a: Vector3, b: Vector3, c: Vector3, d: Vector3, t: number): Vector3
	local t2, t3 = t * t, t * t * t
	return (b * 2 + (c - a) * t + (a * 2 - b * 5 + c * 4 - d) * t2 + (b * 3 - a - c * 3 + d) * t3) * 0.5
end

-- keys: { { t, from (Vector3 or function), look (Vector3 or function), fov?, cut? }, ... }
-- cut = true: jump to this key instead of flying to it.
-- Returns the place of the camera at second t and its field of view.
function Cam.At(keys, t: number): (CFrame, number)
	local function value(v): Vector3
		return if type(v) == "function" then v() else v
	end
	local i = 1
	while keys[i + 1] and keys[i + 1].t <= t do
		i += 1
	end
	local a, b = keys[i], keys[i + 1]
	if not b or b.cut then
		return CFrame.lookAt(value(a.from), value(a.look)), a.fov or BASE_FOV
	end
	local k = math.clamp((t - a.t) / math.max(0.01, b.t - a.t), 0, 1)
	local before = if keys[i - 1] and not a.cut then keys[i - 1] else a
	local after = if keys[i + 2] and not keys[i + 2].cut then keys[i + 2] else b
	if before == a then
		k = if after == b then k * k * (3 - 2 * k) else 1 - math.cos(k * math.pi / 2)
	elseif after == b then
		k = math.sin(k * math.pi / 2)
	end
	local from = catmull(value(before.from), value(a.from), value(b.from), value(after.from), k)
	local look = catmull(value(before.look), value(a.look), value(b.look), value(after.look), k)
	return CFrame.lookAt(from, look), (a.fov or BASE_FOV) + ((b.fov or BASE_FOV) - (a.fov or BASE_FOV)) * k
end

-- Takes the camera away from the player. The caller writes hold.cf and hold.fov every frame,
-- Cam.Start puts the camera there together with the shake. Cam.Stop() gives it back.
function Cam.Hold()
	local hold = {}
	shot = hold
	Workspace.CurrentCamera.CameraType = Enum.CameraType.Scriptable
	return hold
end

-- Flies along the keys. Yields until the end (or until Cam.Stop()).
function Cam.Play(keys)
	local camera = Workspace.CurrentCamera
	if not camera then
		return
	end
	local hold = Cam.Hold()
	local t0 = os.clock()
	hold.cf, hold.fov = Cam.At(keys, 0)
	camera.CFrame, camera.FieldOfView = hold.cf, hold.fov
	while shot == hold and os.clock() - t0 < keys[#keys].t do
		hold.cf, hold.fov = Cam.At(keys, os.clock() - t0)
		RunService.RenderStepped:Wait()
	end
	if shot == hold then
		Cam.Stop()
	end
end

function Cam.Stop()
	shot = nil
	local camera = Workspace.CurrentCamera
	if camera then
		camera.CameraType = Enum.CameraType.Custom
		camera.FieldOfView = BASE_FOV
	end
end

function Cam.Start()
	RunService:BindToRenderStep("CamExtras", Enum.RenderPriority.Camera.Value + 5, function(dt)
		local camera = Workspace.CurrentCamera
		if not camera then
			return
		end
		if shot and shot.cf then
			camera.CFrame = shot.cf
			camera.FieldOfView = shot.fov
		elseif not shot then
			fovNow += (fovBonus - fovNow) * math.min(1, dt * 5)
			if math.abs(camera.FieldOfView - BASE_FOV - fovNow) > 0.05 then
				camera.FieldOfView = BASE_FOV + fovNow
			end
		end
		if trauma > 0.001 then
			trauma = math.max(0, trauma - dt * 1.4)
			if Cam.shakeOn() then
				local s = trauma * trauma
				local t = os.clock() * 27
				camera.CFrame *= CFrame.new(math.noise(t, 0) * s * 1.6, math.noise(0, t) * s * 1.6, 0) * CFrame.Angles(math.noise(t, 7) * s * 0.07, math.noise(7, t) * s * 0.07, math.noise(t, t) * s * 0.09)
			end
		end
	end)
end

return Cam
