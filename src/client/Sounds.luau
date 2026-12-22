--!nonstrict
-- Every sound of the game: free Roblox library sounds (ProSoundEffects) and music (APM).
local SoundService = game:GetService("SoundService")
local TweenService = game:GetService("TweenService")
local Workspace = game:GetService("Workspace")

local Sounds = {}

-- name = { volume, pitch spread, ids... }
local BANK = {
	Hover = { 0.12, 0.05, 9118138684 },
	Click = { 0.4, 0.04, 9118138693, 9118138906 },
	Open = { 0.25, 0.05, 9120704978 },
	Buy = { 0.45, 0.05, 9113728625, 9113728756 },
	Error = { 0.25, 0.02, 9113085665 },
	Coins = { 0.28, 0.12, 9113849492, 9113849651, 9113850111 },
	Level = { 0.5, 0, 9116422213 },
	Notify = { 0.2, 0.05, 9118777239 },
	Beep = { 0.35, 0, 9117060548 },
	Go = { 0.5, 0, 9117060368 },
	Bell = { 0.4, 0, 9114058995 },
	-- cleaning
	Scrub = { 0.3, 0.12, 9113597077, 9113596003, 9113595830, 9113596014 },
	Water = { 0.22, 0.1, 9126201048, 9126201111 },
	Steam = { 0.22, 0.12, 9125579343, 9125578903 },
	Laser = { 0.16, 0.1, 9114468514 },
	Pop = { 0.4, 0.15, 9112872239, 9112872244, 9112872058, 9113606976 },
	Crit = { 0.4, 0.05, 9116422179 },
	ZoneDone = { 0.55, 0, 9116422213 },
	Repair = { 0.5, 0.05, 9118047781, 9118047507 },
	Lift = { 0.25, 0, 9116983169 },
	-- robots
	Step = { 0.9, 0.06, 9118240078, 9118242144, 9118240197, 9118241906 },
	Boom = { 0.8, 0.05, 9125404320, 9125402735, 9125403433 },
	Rumble = { 0.7, 0.05, 9113551995 },
	Roar = { 0.9, 0.04, 9113985717, 9113985604, 9113985445 },
	Scream = { 0.6, 0.03, 9118306231 },
	Servo = { 0.45, 0.08, 9118941667, 9118941971, 9118969975 },
	Awaken = { 0.7, 0, 9125772427 },
	Rise = { 0.6, 0, 9120286427 },
	Door = { 0.7, 0.04, 9119630175, 9119630452 },
	Alarm = { 0.3, 0, 9118781307 },
	-- the fight
	Whoosh = { 0.5, 0.08, 9126229255, 9120709477 },
	Swish = { 0.6, 0.08, 9119749145 },
	Clang = { 0.6, 0.08, 9119746592, 9125819216, 9119072660 },
	Beam = { 0.45, 0.05, 9118888796, 9118889883 },
	GiantLaser = { 0.4, 0.05, 9126070137 },
	Rocket = { 0.6, 0.05, 9120006514, 9120006500 },
	Explosion = { 0.7, 0.06, 9120379114, 9120379636, 9117982449 },
	Crash = { 0.8, 0.04, 9116546326 },
	Shield = { 0.35, 0.05, 9114344093 },
}

local MUSIC = {
	Lobby = { 0.22, 9046863253, 9046862941 },
	Clean = { 0.2, 1847681727, 9039702064, 1847681623 },
	Chase = { 0.42, 1847683499, 1839542584 },
	Boss = { 0.36, 1837301451, 9038633874 },
	Prep = { 0.3, 1843005988 },
	Victory = { 0.42, 9040155383 },
}

local groups = {}
for _, name in { "Music", "Effects" } do
	local g = Instance.new("SoundGroup")
	g.Name = name
	g.Volume = 1
	g.Parent = SoundService
	groups[name] = g
end
function Sounds.Volume(group: string, volume: number)
	groups[group].Volume = volume
end

local last = {}
-- opts: at (Vector3 or an instance) = 3D sound, volume (x), pitch (x), gap = not more often than this
function Sounds.Play(name: string, opts)
	local def = BANK[name]
	if not def then
		return nil
	end
	local o = opts or {}
	local t = os.clock()
	if t - (last[name] or -1) < (o.gap or 0.03) then
		return nil
	end
	last[name] = t
	local s = Instance.new("Sound")
	s.Name = name
	s.SoundId = "rbxassetid://" .. def[math.random(3, #def)]
	s.Volume = def[1] * (o.volume or 1)
	s.PlaybackSpeed = (1 + (math.random() * 2 - 1) * def[2]) * (o.pitch or 1)
	s.SoundGroup = groups.Effects
	local parent: Instance = SoundService
	local holder = nil
	if typeof(o.at) == "Vector3" then
		holder = Instance.new("Attachment")
		holder.CFrame = CFrame.new(o.at)
		holder.Parent = Workspace.Terrain
		parent = holder
	elseif o.at then
		parent = o.at
	end
	if o.at then
		s.RollOffMode = Enum.RollOffMode.InverseTapered
		s.RollOffMinDistance = o.near or 25
		s.RollOffMaxDistance = o.far or 260
	end
	s.Parent = parent
	s:Play()
	task.delay((o.length or 12), function()
		(holder or s):Destroy()
	end)
	return s
end

-- A sound that runs until Stop() is called.
function Sounds.Loop(name: string, volume: number?)
	local def = BANK[name]
	local s = Instance.new("Sound")
	s.Name = name
	s.SoundId = "rbxassetid://" .. def[3]
	s.Looped = true
	s.Volume = 0
	s.SoundGroup = groups.Effects
	s.Parent = SoundService
	s:Play()
	local target = def[1] * (volume or 1)
	TweenService:Create(s, TweenInfo.new(0.2), { Volume = target }):Play()
	return {
		Stop = function()
			TweenService:Create(s, TweenInfo.new(0.25), { Volume = 0 }):Play()
			task.delay(0.3, function()
				s:Destroy()
			end)
		end,
	}
end

local current, currentName = nil, nil
function Sounds.Music(name: string?)
	if name == currentName then
		return
	end
	currentName = name
	if current then
		local old = current
		current = nil
		TweenService:Create(old, TweenInfo.new(1.2), { Volume = 0 }):Play()
		task.delay(1.3, function()
			old:Destroy()
		end)
	end
	local def = name and MUSIC[name]
	if not def then
		return
	end
	local s = Instance.new("Sound")
	s.Name = "Music"
	s.SoundGroup = groups.Music
	s.Volume = 0
	local index = math.random(2, #def)
	s.SoundId = "rbxassetid://" .. def[index]
	s.Looped = #def == 2
	s.Parent = SoundService
	s:Play()
	s.Ended:Connect(function()
		if current == s then
			index = if index >= #def then 2 else index + 1
			s.SoundId = "rbxassetid://" .. def[index]
			s:Play()
		end
	end)
	TweenService:Create(s, TweenInfo.new(1.5), { Volume = def[1] }):Play()
	current = s
end

return Sounds
