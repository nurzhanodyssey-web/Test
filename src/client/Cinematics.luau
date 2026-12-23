--!nonstrict
-- The cutscenes of a world. The server says which scene starts; the shots are here.
-- Positions follow WorldLayout: the giant kneels at the origin, the street runs along +Z.
local UserInputService = game:GetService("UserInputService")

local Shared = game:GetService("ReplicatedStorage"):WaitForChild("Shared")
local L = require(Shared.WorldLayout)
local Monsters = require(Shared.Monsters)
local Cam = require(script.Parent.Cam)
local Effects = require(script.Parent.Effects)
local Hud = require(script.Parent.Hud)
local Puppets = require(script.Parent.Puppets)
local Sounds = require(script.Parent.Sounds)
local UI = require(script.Parent.UIKit)

local Cinematics = {}

local V = Vector3.new
local C = UI.C
local playing = 0

-- Runs fn after the given time, unless another scene has started.
local function at(seconds: number, fn)
	local mine = playing
	task.delay(seconds, function()
		if playing == mine then
			fn()
		end
	end)
end

-- skippable: a click, a tap or Space ends the scene for this player
local function play(keys, skippable: boolean?)
	playing += 1
	local mine = playing
	Hud.Cinema(true)
	local connection = nil
	if skippable then
		local t0 = os.clock()
		connection = UserInputService.InputBegan:Connect(function(input)
			local press = input.UserInputType == Enum.UserInputType.MouseButton1 or input.UserInputType == Enum.UserInputType.Touch
			if os.clock() - t0 > 1 and (press or input.KeyCode == Enum.KeyCode.Space or input.KeyCode == Enum.KeyCode.ButtonA) then
				Cam.Stop()
			end
		end)
	end
	task.spawn(function()
		Cam.Play(keys)
		if connection then
			connection:Disconnect()
		end
		if playing == mine then
			Hud.Cinema(false)
			Cinematics.active = false
		end
	end)
	Cinematics.active = true
end

local scenes = {}
local EYES = { Mother = 34.6, Lamplighter = 41, Janitor = 33 } -- how high their faces are on the street

local function monster()
	return Monsters.Get(game:GetService("ReplicatedStorage"):GetAttribute("Difficulty"))
end

-- 5.2 s: the ground shakes behind the team, the monster climbs out and roars. Run!
function scenes.Intro()
	local S = L.StreetSpawn
	local m = Monsters.Get(game:GetService("ReplicatedStorage"):GetAttribute("Difficulty"))
	local eyes = EYES[m.id]
	play({
		{ t = 0, from = V(9, 4.5, S.Z - 17), look = V(0, 4, S.Z), fov = 50 },
		{ t = 1.15, from = V(6, 3.4, S.Z - 13), look = V(0, 5, S.Z + 4), fov = 46 },
		{ t = 1.16, from = V(-9, 5, S.Z - 15), look = V(0, 26, L.HunterStartZ), fov = 66, cut = true },
		{ t = 2.5, from = V(-6, 6, S.Z - 8), look = V(0, 44, L.HunterStartZ), fov = 62 },
		{ t = 2.51, from = V(12, 26, S.Z + 28), look = V(0, eyes - 9, L.HunterStartZ), fov = 54, cut = true },
		{ t = 4.2, from = V(5, 30, S.Z + 46), look = V(0, eyes - 7, L.HunterStartZ), fov = 46 },
		{ t = 4.21, from = V(0, 9, S.Z + 20), look = V(0, 5, S.Z - 40), fov = 72, cut = true },
		{ t = 5.2, from = V(0, 8, S.Z + 15), look = V(0, 4, S.Z - 40), fov = 82 },
	})
	Sounds.Music(nil)
	Sounds.Play("Rumble")
	local ground = V(0, 0.5, L.HunterStartZ)
	for i = 0, 9 do
		at(i * 0.24, function()
			Cam.Shake(0.3)
			Effects.Burst("dust", ground + V(math.random(-16, 16), 0, math.random(-8, 8)), 6)
			Effects.Crumbs(ground + V(math.random(-12, 12), 1, 0), V(0, 1, 0), Color3.fromRGB(92, 86, 80), 4, 1.6, 2.2)
		end)
	end
	at(0.9, function()
		Sounds.Play("Boom")
	end)
	at(2.45, function()
		Sounds.Play("Roar")
		Sounds.Play("Scream", { volume = 0.7 })
		Hud.Title(monster().name, monster().line, C.red, 1.6)
		for i = 0, 5 do
			at(i * 0.25, function()
				Cam.Shake(0.45)
			end)
		end
	end)
	at(4.2, function()
		Hud.Title("RUN!", nil, C.gold, 1.2)
		Sounds.Music("Chase")
		Sounds.Play("Alarm")
	end)
end

-- 6.5 s: the shield closes in front of the monster; the camera turns to the sleeping giant
function scenes.Arrive()
	local G = L.GateZ
	play({
		{ t = 0, from = V(-30, 22, G - 48), look = V(0, 22, G + 4), fov = 64 },
		{ t = 2.9, from = V(-25, 37, G - 56), look = V(0, 43, G + 12), fov = 54 },
		{ t = 2.91, from = V(72, 12, 78), look = V(0, 34, 0), fov = 60, cut = true },
		{ t = 4.8, from = V(30, 40, 92), look = V(0, 46, 0), fov = 62 },
		{ t = 6.5, from = V(-14, 64, 84), look = V(0, 52, 0), fov = 64 },
	}, true)
	Sounds.Play("Door")
	Sounds.Play("Shield", { volume = 1.4 })
	at(0.35, function()
		Effects.Burst("sparks", V(0, 12, G), 30)
		Cam.Shake(0.5)
	end)
	at(0.9, function()
		Sounds.Play("Roar")
		Cam.Shake(0.55)
		Sounds.Music(nil)
	end)
	at(3, function()
		Sounds.Music("Clean")
		Hud.Title("TITAN-01", "sweep the dust off and bring the giant back to life", C.gold, 3.2)
	end)
end

-- 9 s: eyes light up, the giant gets up from its knee
function scenes.Awaken()
	Puppets.Giant("Awaken")
	play({
		{ t = 0, from = V(24, 68, 64), look = V(0, 76, 16), fov = 46 },
		{ t = 2.1, from = V(9, 72, 58), look = V(0, 78, 18), fov = 38 },
		{ t = 2.11, from = V(-60, 12, 70), look = V(0, 46, 0), fov = 66, cut = true },
		{ t = 4.8, from = V(-48, 14, 84), look = V(0, 70, 0), fov = 68 },
		{ t = 6.3, from = V(-22, 10, 96), look = V(0, 82, 0), fov = 70 },
		{ t = 9, from = V(16, 9, 98), look = V(4, 86, 0), fov = 72 },
	}, true)
	Sounds.Music(nil)
	Sounds.Play("Awaken")
	at(1.25, function()
		Hud.Flash(C.gold, 0.35, 0.8)
		Sounds.Play("Level")
		Effects.Burst("shine", Puppets.GiantEyes(), 24)
	end)
	for i, t in { 2.2, 2.9, 3.6, 4.4 } do
		at(t, function()
			Sounds.Play("Servo", { pitch = 0.6 + i * 0.06, volume = 1.6 })
			Cam.Shake(0.4)
			Effects.Burst("dust", V(if i % 2 == 0 then 14 else -14, 1, 10), 14)
		end)
	end
	at(4.7, function()
		Sounds.Play("Boom")
		Cam.Shake(0.8)
		Effects.Burst("dust", V(-12, 1, 6), 18)
		Effects.Burst("dust", V(12, 1, 6), 18)
		Hud.Title("TITAN-01 IS AWAKE", "the whole city heard it...", C.gold, 3.4)
		Sounds.Music("Prep")
	end)
	at(6.6, function()
		Sounds.Play("Roar", { pitch = 0.7 })
		Cam.Shake(0.7)
	end)
	at(9.3, function()
		Puppets.Giant("Stand")
	end)
end

-- 2.8 s: the two giants face each other
function scenes.BossStart()
	Puppets.Snap()
	Puppets.Giant("Fight")
	play({
		{ t = 0, from = V(-116, 30, 50), look = V(0, 56, 50), fov = 74 },
		{ t = 2.8, from = V(-98, 22, 58), look = V(0, 60, 54), fov = 70 },
	}, true)
	Sounds.Play("Roar")
	Sounds.Music("Boss")
	Hud.Title(monster().name, "you are the giant now", C.red, 2.4)
	at(0.4, function()
		Cam.Shake(0.6)
	end)
end

function scenes.Victory()
	Puppets.Snap()
	Puppets.Giant("Fight")
	Puppets.GiantPunch("R")
	play({
		{ t = 0, from = V(-78, 52, 30), look = V(4, 46, 74), fov = 70 },
		{ t = 2.2, from = V(-60, 38, 44), look = V(0, 16, 108), fov = 58 },
		{ t = 2.21, from = V(-34, 7, 66), look = V(0, 64, 0), fov = 78, cut = true },
		{ t = 4.5, from = V(-20, 9, 72), look = V(0, 72, 0), fov = 72 },
	}, true)
	Sounds.Music("Victory")
	for i = 0, 6 do
		at(0.3 + i * 0.28, function()
			local p = Puppets.HunterBone(if i % 2 == 0 then "Torso" else "Pelvis").Position
			Effects.Explosion(p + V(math.random(-8, 8), math.random(-6, 8), 4), if i == 6 then 3 else 1.2)
		end)
	end
	at(1.9, function()
		Sounds.Play("Crash")
		Cam.Shake(0.9)
		Effects.Burst("dust", V(0, 2, L.HunterBossZ + 14), 30)
	end)
	at(2.25, function()
		Puppets.Giant("Cheer")
		Hud.Title("VICTORY!", "TITAN-01 saved the city", C.gold, 2.6)
		for i = 0, 5 do
			at(i * 0.3, function()
				Effects.Burst("gold", V(math.random(-34, 34), 90 + math.random(0, 26), 26), 34)
				Sounds.Play("Explosion", { volume = 0.3, pitch = 1.8 })
			end)
		end
	end)
end

function scenes.Defeat()
	Puppets.Snap()
	Puppets.Giant("Defeat")
	play({
		{ t = 0, from = V(58, 30, 76), look = V(0, 60, 10), fov = 66 },
		{ t = 4.5, from = V(34, 12, 88), look = V(0, 44, 20), fov = 60 },
	}, true)
	Sounds.Music(nil)
	Sounds.Play("Crash")
	Sounds.Play("Roar")
	Effects.Tint(Color3.fromRGB(255, 190, 190), -0.45, 0.1, 1.6)
	Hud.Title("THE GIANT FELL", "make it stronger and try again", C.red, 4)
	at(1.7, function()
		Cam.Shake(0.9)
		Sounds.Play("Boom")
		Effects.Burst("dust", V(0, 1, 12), 30)
	end)
end

function Cinematics.Play(name: string)
	local fn = scenes[name]
	if fn then
		fn()
	end
end

return Cinematics
