-- World client: hold click / touch on dirt (or the Hunter's red weak spots) to scrub,
-- drive the lifts with the on-screen buttons or E / Q.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")
local Workspace = game:GetService("Workspace")
local SoundService = game:GetService("SoundService")

local UI = require(script.Parent.UI)

local WorldClient = {}

function WorldClient.Start()
	local player = Players.LocalPlayer
	local Remotes = ReplicatedStorage:WaitForChild("Remotes")
	local dirtFolder = Workspace:WaitForChild("Dirt")

	local state = nil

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

	local currentLift: string? = nil
	local liftDir = 0
	local function setLift(dir: number)
		if dir == liftDir then
			return
		end
		liftDir = dir
		if currentLift then
			Remotes.LiftControl:FireServer(currentLift, dir)
		end
	end

	local hud = UI.Create({
		onClick = function()
			clickSound:Play()
		end,
		onTool = function(id)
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
		onUpgrade = function(id)
			clickSound:Play()
			Remotes.BuyUpgrade:FireServer(id)
		end,
		onLift = setLift,
	})

	Remotes.StateUpdate.OnClientEvent:Connect(function(s)
		state = s
		hud.SetState(s)
	end)
	Remotes.ProgressUpdate.OnClientEvent:Connect(function(fraction, text, style)
		hud.SetBar(fraction, text, style)
	end)
	Remotes.Notify.OnClientEvent:Connect(function(text, kind)
		hud.Toast(text, kind)
	end)

	------------------------------------------------------------------
	-- Effects
	------------------------------------------------------------------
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
	highlight.SurfaceTransparency = 0.85
	highlight.Parent = Workspace

	Remotes.Reward.OnClientEvent:Connect(function(amount, position, crit)
		if amount > 0 then
			coinSound:Play()
		end
		hud.Reward(amount, crit)
		if position then
			fxPart.Position = position
			bubbles:Emit(if crit then 60 else 20)
		end
	end)

	------------------------------------------------------------------
	-- Aiming and scrubbing
	------------------------------------------------------------------
	local holding = false
	local pointer: Vector2? = nil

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

	local function isTarget(inst: Instance): boolean
		return inst.Parent == dirtFolder or (inst.Name == "WeakSpot" and inst.Parent ~= nil and inst.Parent.Name == "WeakSpots")
	end

	local function aimed(): (BasePart?, Vector3?)
		local camera = Workspace.CurrentCamera
		local ray
		if pointer then
			ray = camera:ScreenPointToRay(pointer.X, pointer.Y)
		else
			local m = UserInputService:GetMouseLocation()
			ray = camera:ViewportPointToRay(m.X, m.Y)
		end
		rayParams.FilterDescendantsInstances = { player.Character, fxPart }
		local result = Workspace:Raycast(ray.Origin, ray.Direction * 600, rayParams)
		if result and isTarget(result.Instance) then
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
		if input.KeyCode == Enum.KeyCode.E and not processed then
			setLift(1)
		elseif input.KeyCode == Enum.KeyCode.Q and not processed then
			setLift(-1)
		end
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
		elseif input.KeyCode == Enum.KeyCode.E or input.KeyCode == Enum.KeyCode.Q then
			setLift(0)
		end
	end)

	-- which lift am I standing on?
	local downParams = RaycastParams.new()
	downParams.FilterType = Enum.RaycastFilterType.Exclude
	local liftCheck = 0
	local function updateLift()
		local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
		local id = nil
		if root then
			downParams.FilterDescendantsInstances = { player.Character }
			local hit = Workspace:Raycast(root.Position, Vector3.new(0, -7, 0), downParams)
			id = hit and hit.Instance:GetAttribute("LiftId")
		end
		if id ~= currentLift then
			if currentLift and liftDir ~= 0 then
				Remotes.LiftControl:FireServer(currentLift, 0)
			end
			liftDir = 0
			currentLift = id
			hud.ShowLift(id ~= nil)
		end
	end

	local nextHit = 0
	RunService.RenderStepped:Connect(function(dt)
		liftCheck += dt
		if liftCheck > 0.15 then
			liftCheck = 0
			updateLift()
		end

		local tool = heldTool()
		if not tool then
			highlight.Adornee = nil
			return
		end
		local range = tool:GetAttribute("Range") or 10
		local target, hitPos = aimed()
		if target then
			local ok = inRange(target, range)
			highlight.Adornee = target
			highlight.Color3 = if ok then Color3.fromRGB(120, 255, 140) else Color3.fromRGB(255, 90, 90)
			highlight.SurfaceColor3 = highlight.Color3
			if holding and ok and os.clock() >= nextHit then
				nextHit = os.clock() + (tool:GetAttribute("Cooldown") or 0.35)
				Remotes.CleanRequest:FireServer(target)
				scrubSound.PlaybackSpeed = 0.9 + math.random() * 0.3
				scrubSound:Play()
				fxPart.Position = hitPos
				bubbles:Emit(4)
			end
		else
			highlight.Adornee = nil
		end
	end)
end

return WorldClient
