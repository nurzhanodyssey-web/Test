--!nonstrict
-- The loading screen: the giant's face in the dark. The dust is wiped off along with the progress.
-- Used when the game starts and while a party travels between the lobby and a world.
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local FaceData = require(script.Parent:WaitForChild("FaceData"))

local LoadingScreen = {}

local rgb = Color3.fromRGB
local AMBER, BONE, DARK = rgb(255, 180, 92), rgb(217, 210, 193), rgb(9, 10, 11)
local BLACK, BOLD, MEDIUM = Enum.Font.GothamBlack, Enum.Font.GothamBold, Enum.Font.GothamMedium

local TIPS = {
	"Hold Shift to run. During the chase you run by yourself.",
	"Every zone of the giant has its own lift. Hold E to go up, Q to go down.",
	"The tank is full? Sell the dust at the station next to the lift.",
	"A plate that is wiped to the end gives extra coins.",
	"Giant upgrades are shared by the whole team.",
	"Raise the block at the last moment: the monster loses its balance.",
	"When the light finds you, step aside. A block will not save you.",
	"Gears stay forever. Spend them in the Workshop.",
	"The Lamplighter only comes to those who have won before.",
	"Come back every day for a bigger gift.",
}

local function new(class: string, props, children: { Instance }?)
	local o = Instance.new(class)
	if o:IsA("GuiObject") then
		o.BorderSizePixel = 0
	end
	for k, v in props do
		if k ~= "Parent" then
			o[k] = v
		end
	end
	for _, c in children or {} do
		c.Parent = o
	end
	o.Parent = props.Parent
	return o
end

local SHAPE = { [1] = Enum.PartType.Cylinder, [3] = Enum.PartType.Ball }
local function face(parent: Instance, clean: boolean)
	local vp = new("ViewportFrame", {
		BackgroundTransparency = 1,
		Size = UDim2.fromScale(1, 1),
		Ambient = if clean then rgb(74, 78, 82) else rgb(58, 54, 48),
		LightColor = if clean then rgb(255, 236, 206) else rgb(214, 186, 146),
		LightDirection = Vector3.new(0.7, -0.75, -0.8),
		Parent = parent,
	})
	for _, d in FaceData do
		local p = if d[1] == 4 then Instance.new("WedgePart") else Instance.new("Part")
		if SHAPE[d[1]] then
			p.Shape = SHAPE[d[1]]
		end
		p.Anchored = true
		p.Size = Vector3.new(d[5], d[6], d[7])
		p.CFrame = CFrame.new(d[8], d[9], d[10], d[11], d[12], d[13], d[14], d[15], d[16], d[17], d[18], d[19])
		local hex = if clean then d[3] else d[4]
		p.Color = if d[2] == 1 and not clean then rgb(14, 13, 12) else rgb(hex // 65536, hex // 256 % 256, hex % 256)
		p.Material = if d[2] == 1 and clean then Enum.Material.Neon else Enum.Material.SmoothPlastic
		p.TopSurface = Enum.SurfaceType.Smooth
		p.BottomSurface = Enum.SurfaceType.Smooth
		if d[1] == 2 then
			local mesh = Instance.new("SpecialMesh")
			mesh.MeshType = Enum.MeshType.Sphere
			mesh.Parent = p
		end
		p.Parent = vp
	end
	local camera = new("Camera", { CFrame = CFrame.lookAt(Vector3.new(0, 105, 62), Vector3.new(0, 97.5, 0)), FieldOfView = 40, Parent = vp })
	vp.CurrentCamera = camera
	return vp
end

-- title: the big line, status: the small one. Returns { gui, Set(share, status), Close(seconds) }.
function LoadingScreen.Create(title: string, status: string)
	local gui = new("ScreenGui", {
		Name = "LoadingScreen",
		DisplayOrder = 100,
		ResetOnSpawn = false,
		ScreenInsets = Enum.ScreenInsets.None,
		ZIndexBehavior = Enum.ZIndexBehavior.Sibling,
	})
	local back = new("Frame", { Name = "Back", Active = true, Size = UDim2.fromScale(1, 1), BackgroundColor3 = DARK, ClipsDescendants = true, Parent = gui })
	local dirty = face(back, false)
	local clip = new("Frame", { Name = "Clean", BackgroundTransparency = 1, ClipsDescendants = true, Size = UDim2.fromScale(0, 1), ZIndex = 2, Parent = back })
	local clean = face(clip, true)
	-- the clean half stands on black too, or the dusty one would shine through
	clip.BackgroundColor3 = DARK
	clip.BackgroundTransparency = 0
	local shade = new("Frame", { Name = "Shade", AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.fromScale(1, 0.46), BackgroundColor3 = rgb(5, 6, 6), ZIndex = 3, Parent = back }, {
		new("UIGradient", { Rotation = 90, Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.45, 0.12), NumberSequenceKeypoint.new(1, 0) }) }),
	})
	local center = new("Frame", { Name = "Texts", AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.fromScale(0.5, 0.96), Size = UDim2.fromOffset(640, 172), BackgroundTransparency = 1, ZIndex = 4, Parent = back })
	local scale = new("UIScale", { Parent = center })
	local camera = workspace.CurrentCamera
	if camera and camera.ViewportSize.Y > 10 then
		scale.Scale = math.clamp(math.min(camera.ViewportSize.X / 720, camera.ViewportSize.Y / 720), 0.45, 1.6)
	end
	local texts = {}
	local function line(text: string, y: number, h: number, font: Enum.Font, size: number, color: Color3, align: Enum.TextXAlignment?): TextLabel
		local t = new("TextLabel", {
			BackgroundTransparency = 1,
			Position = UDim2.fromOffset(0, y),
			Size = UDim2.fromOffset(640, h),
			Font = font,
			TextSize = size,
			TextColor3 = color,
			Text = text,
			TextXAlignment = align or Enum.TextXAlignment.Center,
			Parent = center,
		})
		table.insert(texts, t)
		return t
	end
	line(title, 0, 48, BLACK, 42, BONE)
	local bar = new("Frame", { Position = UDim2.fromOffset(0, 68), Size = UDim2.fromOffset(640, 3), BackgroundColor3 = BONE, BackgroundTransparency = 0.85, Parent = center })
	local fill = new("Frame", { Size = UDim2.fromScale(0, 1), BackgroundColor3 = AMBER, Parent = bar })
	local text = line(status, 82, 20, BOLD, 15, rgb(150, 146, 134), Enum.TextXAlignment.Left)
	local percent = line("0%", 82, 20, BLACK, 15, AMBER, Enum.TextXAlignment.Right)
	local tip = line(TIPS[math.random(1, #TIPS)], 122, 44, MEDIUM, 15, rgb(176, 170, 154))
	tip.TextWrapped = true

	local screen = { gui = gui, closed = false }
	local target, shown = 0, 0
	local lastTip = os.clock()
	local connection
	connection = RunService.RenderStepped:Connect(function(dt)
		if not gui.Parent then
			if screen.closed then
				connection:Disconnect()
			end
			return
		end
		shown += (target - shown) * math.min(1, dt * 3.5)
		-- the wiped part grows over the face, not over the empty sides
		clip.Size = UDim2.fromScale(if shown > 0.995 then 1 else 0.16 + 0.68 * shown, 1)
		clean.Size = UDim2.new(0, back.AbsoluteSize.X, 1, 0)
		fill.Size = UDim2.fromScale(shown, 1)
		percent.Text = math.floor(shown * 100 + 0.5) .. "%"
		local t = os.clock()
		if t - lastTip > 5 then
			lastTip = t
			tip.Text = TIPS[math.random(1, #TIPS)]
		end
	end)
	function screen.Set(share: number, newStatus: string?)
		target = math.max(target, share)
		if newStatus then
			text.Text = newStatus
		end
	end
	function screen.Close(seconds: number?)
		if screen.closed then
			return
		end
		screen.closed = true
		target = 1
		local s = seconds or 0.5
		task.delay(0.35, function()
			local function fade(o: Instance, props)
				TweenService:Create(o, TweenInfo.new(s), props):Play()
			end
			fade(back, { BackgroundTransparency = 1 })
			fade(clip, { BackgroundTransparency = 1 })
			fade(shade, { BackgroundTransparency = 1 })
			fade(bar, { BackgroundTransparency = 1 })
			fade(fill, { BackgroundTransparency = 1 })
			fade(dirty, { ImageTransparency = 1 })
			fade(clean, { ImageTransparency = 1 })
			for _, t in texts do
				fade(t, { TextTransparency = 1 })
			end
			task.wait(s + 0.05)
			gui:Destroy()
		end)
	end
	return screen
end

return LoadingScreen
