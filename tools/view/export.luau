-- Saves the parts of a scene as build/view/<name>.json, so the map can be looked at in a browser
-- without Roblox Studio (see tools/view/server.luau).
--   lune run tools/view/export world [clean] [stand] [boss]
--   lune run tools/view/export lobby
local process = require("@lune/process")
local Mock = require("../test/mock")
local Scene = require("./scene")

local what = process.args[1] or "world"
local function flag(name: string): boolean
	return table.find(process.args, name) ~= nil
end

Mock.Setup({ world = what == "world" })
for _, name in { "Clean", "Stand", "Boss", "Chase" } do
	if flag(string.lower(name)) then
		Mock.workspace:SetAttribute(name, true)
	end
end
for _, a in process.args do
	local n = string.match(a, "^lift=(%d)")
	if n then
		Mock.workspace:SetAttribute("Lift", tonumber(n))
	end
end
if what == "world" then
	Mock.Run(Mock.TestScript([[
		local world = require(game:GetService("ServerScriptService").Server.WorldBuilder).Build(1)
		workspace:SetAttribute("Built", true)
		local Shared = game:GetService("ReplicatedStorage").Shared
		local GiantDef = require(Shared.GiantDef)
		local HunterDef = require(Shared.Monsters).Get(workspace:GetAttribute("Monster") or 1)
		local Rig = require(Shared.Rig)
		if workspace:GetAttribute("Clean") then
			world.giant.dirtFolder:Destroy()
			for _, d in world.giant.model:GetDescendants() do
				local tone = d:IsA("BasePart") and GiantDef.Tones[d:GetAttribute("Tone")]
				if tone then
					d.Color = tone.clean
					d.Material = tone.cleanMaterial or tone.material
					d.Transparency = 0
				end
			end
			local moss = world.giant.model:FindFirstChild("Moss")
			if moss then
				moss:Destroy()
			end
		end
		if workspace:GetAttribute("Stand") then
			if world.giant.dirtFolder.Parent then
				world.giant.dirtFolder:Destroy()
			end
			Rig.Bind(GiantDef, world.giant.model).Apply(GiantDef.Poses.Guard)
		end
		if workspace:GetAttribute("Boss") then
			local L = require(Shared.WorldLayout)
			Rig.Bind(HunterDef, world.hunter).Apply(HunterDef.Pose("Roar", CFrame.new(0, HunterDef.RootHeight, L.HunterBossZ) * CFrame.Angles(0, math.pi, 0)))
		elseif workspace:GetAttribute("Chase") then
			Rig.Bind(HunterDef, world.hunter).Apply(HunterDef.Pose("Stand", CFrame.new(0, HunterDef.RootHeight, 470) * CFrame.Angles(0, math.pi, 0)))
		end
		for i, z in GiantDef.Zones do
			if workspace:GetAttribute("Lift") == i then
				require(game:GetService("ServerScriptService").Server.Lifts).Create(world.folder, i, z.lift, Color3.fromRGB(60, 225, 255))
			end
		end
	]]))
else
	Mock.Run(Mock.TestScript([[
		require(game:GetService("ServerScriptService").Server.LobbyBuilder).Build()
	]]))
end
if not flag("raw") then
	Mock.Wait(0.2)
end

local name = what
for _, a in process.args do
	name = string.match(a, "^name=(.+)") or name
end
Scene.Save(Mock, name)
Mock.Summary()
