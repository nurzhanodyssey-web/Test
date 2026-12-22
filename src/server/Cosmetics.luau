--!nonstrict
-- Trails behind the players (bought with gears or given by the VIP pass).
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage:WaitForChild("Shared").Config)
local DataService = require(script.Parent.DataService)

local Cosmetics = {}

local NAME = "PlayerTrail"

function Cosmetics.Refresh(player: Player)
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root then
		return
	end
	for _, d in root:GetChildren() do
		if d.Name == NAME then
			d:Destroy()
		end
	end
	local data = DataService.Get(player)
	local def = data and Config.GetTrail(data.trail)
	if not def or (def.vip and not player:GetAttribute("Pass_VIP")) then
		return
	end
	local ends = {}
	for i, y in { 0.9, -1.6 } do
		local a = Instance.new("Attachment")
		a.Name = NAME
		a.Position = Vector3.new(0, y, 0.5)
		a.Parent = root
		ends[i] = a
	end
	local c = def.colors
	local trail = Instance.new("Trail")
	trail.Name = NAME
	trail.Attachment0 = ends[1]
	trail.Attachment1 = ends[2]
	trail.Color = ColorSequence.new(Color3.fromRGB(c[1][1], c[1][2], c[1][3]), Color3.fromRGB(c[2][1], c[2][2], c[2][3]))
	trail.Transparency = NumberSequence.new(0.25, 1)
	trail.WidthScale = NumberSequence.new(1, 0.1)
	trail.Lifetime = 0.55
	trail.MinLength = 0.2
	trail.LightEmission = 0.7
	trail.LightInfluence = 0
	trail.FaceCamera = true
	trail.Parent = root
end

return Cosmetics
