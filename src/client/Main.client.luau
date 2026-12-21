-- Clean The Giant Robot: client. Hold click / touch on dirt to clean it.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")
local Workspace = game:GetService("Workspace")
local SoundService = game:GetService("SoundService")

local UI = require(script.Parent.UI)

local player = Players.LocalPlayer
local Remotes = ReplicatedStorage:WaitForChild("Remotes")
local dirtFolder = Workspace:WaitForChild("Dirt")

local state = nil

------------------------------------------------------------------------
-- Sounds (built-in engine sounds, no uploads needed)
------------------------------------------------------------------------
local function makeSound(id, volume)
	local s = Instance.new("Sound")
	s.SoundId = id
	s.Volume = volume
	s.Parent = SoundService
	return s
end
local scrubSound = makeSound("rbxasset://sounds/swoosh.wav", 0.25)
local coinSound = makeSound("rbxasset://sounds/electronicpingshort.wav", 0.4)
local clickSound = makeSound("rbxasset://sounds/button.wav", 0.5)

------------------------------------------------------------------------
-- HUD
------------------------------------------------------------------------
local hud = UI.Create({
	onClick = function()
		clickSound:Play()
	end,
	onToolButton = function(id)
		clickSound:Play()
		if not state then
			return
		end
		if state.owned[id] then
			Remotes.EquipTool:FireServer(id)
		else
			Remotes.BuyTool:FireServer(id)
		end
	end,
	onRebirth = function()
		Remotes.Rebirth:FireServer()
	end,
})

Remotes.StateUpdate.OnClientEvent:Connect(function(s)
	state = s
	hud.SetState(s)
end)
Remotes.ProgressUpdate.OnClientEvent:Connect(function(cleaned, total, level)
	hud.SetProgress(cleaned, total, level)
end)
Remotes.Notify.OnClientEvent:Connect(function(text, kind)
	hud.Toast(text, kind)
end)

------------------------------------------------------------------------
-- Effects
------------------------------------------------------------------------
local fxPart = Instance.new("Part")
fxPart.Anchored = true
fxPart.CanCollide = false
fxPart.CanQuery = false
fxPart.Transparency = 1
fxPart.Size = Vector3.new(1, 1, 1)
fxPart.Parent = Workspace
local bubbles = Instance.new("ParticleEmitter")
bubbles.Texture = "rbxasset://textures/particles/sparkles_main.dds"
bubbles.Color = ColorSequence.new(Color3.fromRGB(200, 240, 255))
bubbles.Size = NumberSequence.new(0.8, 0)
bubbles.Speed = NumberRange.new(6, 12)
bubbles.SpreadAngle = Vector2.new(70, 70)
bubbles.Lifetime = NumberRange.new(0.3, 0.6)
bubbles.Rate = 0
bubbles.Parent = fxPart

local highlight = Instance.new("SelectionBox")
highlight.LineThickness = 0.08
highlight.Color3 = Color3.fromRGB(120, 255, 140)
highlight.SurfaceTransparency = 0.85
highlight.SurfaceColor3 = Color3.fromRGB(120, 255, 140)
highlight.Parent = Workspace

Remotes.Reward.OnClientEvent:Connect(function(amount, position)
	coinSound:Play()
	hud.CoinPopup(amount)
	if position then
		fxPart.Position = position
		bubbles:Emit(20)
	end
end)

------------------------------------------------------------------------
-- Cleaning input
------------------------------------------------------------------------
local holding = false
local pointer: Vector2? = nil -- last touch position (screen space); nil = use mouse

local function heldTool(): Tool?
	local character = player.Character
	local tool = character and character:FindFirstChildOfClass("Tool")
	if tool and tool:GetAttribute("CleaningTool") then
		return tool
	end
	return nil
end

local rayParams = RaycastParams.new()
rayParams.FilterType = Enum.RaycastFilterType.Exclude

local function aimedDirt(): (BasePart?, Vector3?)
	local camera = Workspace.CurrentCamera
	local ray
	if pointer then
		ray = camera:ScreenPointToRay(pointer.X, pointer.Y)
	else
		local m = UserInputService:GetMouseLocation()
		ray = camera:ViewportPointToRay(m.X, m.Y)
	end
	rayParams.FilterDescendantsInstances = { player.Character, fxPart }
	local result = Workspace:Raycast(ray.Origin, ray.Direction * 500, rayParams)
	if result and result.Instance.Parent == dirtFolder then
		return result.Instance :: BasePart, result.Position
	end
	return nil, nil
end

local function inRange(part: BasePart, range: number): boolean
	local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
	if not root then
		return false
	end
	local rel = part.CFrame:PointToObjectSpace(root.Position)
	local half = part.Size / 2
	local clamped = Vector3.new(
		math.clamp(rel.X, -half.X, half.X),
		math.clamp(rel.Y, -half.Y, half.Y),
		math.clamp(rel.Z, -half.Z, half.Z)
	)
	return (rel - clamped).Magnitude <= range
end

UserInputService.InputBegan:Connect(function(input, processed)
	if processed then
		return
	end
	if input.UserInputType == Enum.UserInputType.MouseButton1 then
		holding = true
		pointer = nil
	elseif input.UserInputType == Enum.UserInputType.Touch then
		holding = true
		pointer = Vector2.new(input.Position.X, input.Position.Y)
	end
end)
UserInputService.InputChanged:Connect(function(input)
	if input.UserInputType == Enum.UserInputType.Touch and holding and pointer then
		pointer = Vector2.new(input.Position.X, input.Position.Y)
	end
end)
UserInputService.InputEnded:Connect(function(input)
	if input.UserInputType == Enum.UserInputType.MouseButton1 or input.UserInputType == Enum.UserInputType.Touch then
		holding = false
	end
end)

local nextHit = 0
RunService.RenderStepped:Connect(function()
	local tool = heldTool()
	if not tool then
		highlight.Adornee = nil
		return
	end
	local range = tool:GetAttribute("Range") or 10
	local dirt, hitPos = aimedDirt()
	if dirt then
		local ok = inRange(dirt, range)
		highlight.Adornee = dirt
		highlight.Color3 = if ok then Color3.fromRGB(120, 255, 140) else Color3.fromRGB(255, 90, 90)
		highlight.SurfaceColor3 = highlight.Color3
		if holding and ok and os.clock() >= nextHit then
			nextHit = os.clock() + (tool:GetAttribute("Cooldown") or 0.35)
			Remotes.CleanRequest:FireServer(dirt)
			scrubSound.PlaybackSpeed = 0.9 + math.random() * 0.3
			scrubSound:Play()
			fxPart.Position = hitPos
			bubbles:Emit(4)
		end
	else
		highlight.Adornee = nil
	end
end)
