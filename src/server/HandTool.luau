--!nonstrict
-- The cleaning tool in the player's right hand: a small model per tool, built from parts and
-- welded to the hand. The client draws the spray from the "Tip" attachment at its front.
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Config = require(Shared.Config)
local ToolModels = require(Shared.ToolModels)

local HandTool = {}

local V = Vector3.new

function HandTool.Give(character: Model?, toolId: string)
	if not character then
		return
	end
	local old = character:FindFirstChild("CleaningTool")
	if old then
		old:Destroy()
	end
	local def = ToolModels[toolId]
	local hand = character:FindFirstChild("RightHand") or character:FindFirstChild("Right Arm")
	if not def or not hand then
		return
	end
	local model = Instance.new("Model")
	model.Name = "CleaningTool"
	model:SetAttribute("ToolId", toolId)
	-- the front of the tool points along the arm: the client keeps the arm raised
	local base = CFrame.new(0, if hand.Name == "Right Arm" then -1 else -0.15, 0) * CFrame.Angles(math.rad(-90), 0, 0)
	local grip = Instance.new("Part")
	grip.Name = "Grip"
	grip.Size = V(0.3, 0.3, 0.3)
	grip.Transparency = 1
	grip.CanCollide = false
	grip.CanQuery = false
	grip.CanTouch = false
	grip.Massless = true
	grip.CFrame = hand.CFrame * base
	grip.Parent = model
	local weld = Instance.new("Weld")
	weld.Part0 = hand
	weld.Part1 = grip
	weld.C0 = base
	weld.Parent = grip
	for _, spec in def do
		if type(spec) ~= "table" then
			continue
		end
		local p = Instance.new("Part")
		if spec[1] == "Ball" then
			p.Shape = Enum.PartType.Ball
		elseif spec[1] == "Cylinder" then
			p.Shape = Enum.PartType.Cylinder
		end
		p.Size = spec[2]
		p.Color = spec[4]
		p.Material = spec[5]
		p.Transparency = spec[6] or 0
		p.CanCollide = false
		p.CanQuery = false
		p.CanTouch = false
		p.CastShadow = false
		p.Massless = true
		p.TopSurface = Enum.SurfaceType.Smooth
		p.BottomSurface = Enum.SurfaceType.Smooth
		p.CFrame = grip.CFrame * spec[3]
		p.Parent = model
		local w = Instance.new("Weld")
		w.Part0 = grip
		w.Part1 = p
		w.C0 = spec[3]
		w.Parent = p
	end
	local tip = Instance.new("Attachment")
	tip.Name = "Tip"
	tip.Position = V(0, 0, def.tip)
	tip.Parent = grip
	local toolDef = Config.GetTool(toolId)
	if toolDef then
		tip:SetAttribute("Color", Color3.fromRGB(toolDef.color[1], toolDef.color[2], toolDef.color[3]))
	end
	model.Parent = character
end

return HandTool
