--!nonstrict
-- The loading screen: a dusty robot face that gets wiped clean while the game loads.
-- Used when the game starts and while a party travels between the lobby and a world.
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local LoadingScreen = {}

local rgb = Color3.fromRGB
local SIZE = 230

local TIPS = {
	"Hold Shift to run. During the chase you run by yourself.",
	"Every zone of the giant has its own lift. Hold E to go up, Q to go down.",
	"Buy upgrades often: every scrub pays more.",
	"Giant upgrades are shared by the whole team.",
	"Jump over the red shock wave of the Hunter!",
	"Gears stay forever. Spend them in the Gear Workshop.",
	"A bigger team means tougher dirt, but richer too.",
	"Glowing red joints are the weak spots of the Hunter.",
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
local function corner(r: number)
	return new("UICorner", { CornerRadius = UDim.new(0, r) })
end
local function block(parent: Instance, x: number, y: number, w: number, h: number, color: Color3, r: number?, props)
	local f = new("Frame", { Position = UDim2.fromOffset(x, y), Size = UDim2.fromOffset(w, h), BackgroundColor3 = color }, { corner(r or 4) })
	for k, v in props or {} do
		f[k] = v
	end
	f.Parent = parent
	return f
end

-- One robot face, SIZE x SIZE.
local function face(parent: Instance, clean: boolean)
	local f = new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromOffset(SIZE, SIZE), Parent = parent })
	local shell = if clean then rgb(236, 242, 250) else rgb(128, 108, 84)
	local dark = if clean then rgb(58, 68, 92) else rgb(74, 62, 50)
	local accent = if clean then rgb(60, 225, 255) else rgb(96, 82, 66)
	local gold = if clean then rgb(255, 196, 60) else rgb(120, 94, 58)
	block(f, 108, 0, 14, 34, dark, 5)
	block(f, 101, 0, 28, 20, accent, 9)
	block(f, 0, 92, 30, 74, dark, 9)
	block(f, 200, 92, 30, 74, dark, 9)
	block(f, 4, 108, 14, 42, accent, 6)
	block(f, 212, 108, 14, 42, accent, 6)
	local head = block(f, 18, 30, 194, 196, shell, 34)
	new("UIGradient", { Rotation = 90, Color = ColorSequence.new(Color3.new(1, 1, 1), rgb(186, 192, 210)), Parent = head })
	block(f, 84, 38, 62, 12, gold, 6)
	block(f, 36, 78, 158, 66, rgb(16, 20, 34), 20)
	local eyes = {}
	for i, x in { 56, 134 } do
		eyes[i] = block(f, x, 94, 40, 34, accent, 10)
		if clean then
			block(eyes[i], 6, 6, 10, 10, rgb(255, 255, 255), 5)
		end
	end
	for i = 0, 4 do
		block(f, 66 + i * 21, 170, 12, 30, dark, 5)
	end
	for _, p in { { 32, 190 }, { 184, 190 }, { 32, 52 }, { 184, 52 } } do
		block(f, p[1], p[2], 12, 12, dark, 6)
	end
	if not clean then
		for _, p in { { 24, 40, 62, 40 }, { 132, 34, 70, 34 }, { 30, 128, 54, 50 }, { 100, 142, 66, 40 }, { 152, 176, 52, 44 }, { 58, 196, 48, 28 }, { 8, 96, 40, 30 } } do
			block(f, p[1], p[2], p[3], p[4], rgb(96, 74, 48), 16, { BackgroundTransparency = 0.15 })
			block(f, p[1] + p[3] * 0.5, p[2] + p[4] * 0.45, p[3] * 0.62, p[4] * 0.7, rgb(112, 92, 56), 12, { BackgroundTransparency = 0.1 })
		end
	end
	return f, eyes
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
	local group = new("CanvasGroup", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = rgb(255, 255, 255), Parent = gui }, {
		new("UIGradient", { Rotation = 70, Color = ColorSequence.new({
			ColorSequenceKeypoint.new(0, rgb(10, 12, 24)),
			ColorSequenceKeypoint.new(0.6, rgb(26, 22, 54)),
			ColorSequenceKeypoint.new(1, rgb(74, 34, 86)),
		}) }),
	})
	for i, d in { { 0.16, 0.32, 60, 225, 255 }, { 0.84, 0.46, 255, 78, 172 }, { 0.12, 0.72, 255, 78, 172 }, { 0.88, 0.2, 60, 225, 255 } } do
		new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(d[1], d[2]), Size = UDim2.new(0.2, 0, 0, 2), Rotation = -28, BackgroundColor3 = rgb(d[3], d[4], d[5]), Parent = group }, {
			new("UIGradient", { Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.5, 0.4 + i * 0.06), NumberSequenceKeypoint.new(1, 1) }) }),
		})
	end
	local center = new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.47), Size = UDim2.fromOffset(620, 460), BackgroundTransparency = 1, Parent = group })
	local scale = new("UIScale", { Parent = center })
	local camera = workspace.CurrentCamera
	if camera and camera.ViewportSize.Y > 10 then
		scale.Scale = math.clamp(math.min(camera.ViewportSize.X / 760, camera.ViewportSize.Y / 620), 0.45, 1.5)
	end
	local robot = new("Frame", { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.fromScale(0.5, 0), Size = UDim2.fromOffset(SIZE, SIZE), BackgroundTransparency = 1, Parent = center })
	face(robot, false)
	local clip = new("Frame", { BackgroundTransparency = 1, ClipsDescendants = true, Size = UDim2.fromOffset(0, SIZE), ZIndex = 2, Parent = robot })
	local _, eyes = face(clip, true)
	-- the sponge at the edge of the clean part
	local sponge = new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(0, 120), Size = UDim2.fromOffset(46, 74), BackgroundTransparency = 1, Rotation = -8, ZIndex = 3, Parent = robot })
	block(sponge, 0, 0, 30, 74, rgb(255, 222, 76), 9)
	block(sponge, 28, 0, 14, 74, rgb(84, 196, 104), 7)
	for _, p in { { -12, 6, 16 }, { -20, 30, 22 }, { -10, 54, 14 }, { 34, -10, 14 }, { 40, 66, 18 } } do
		block(sponge, p[1], p[2], p[3], p[3], rgb(222, 246, 255), 11, { BackgroundTransparency = 0.25 })
	end
	new("TextLabel", { BackgroundTransparency = 1, Position = UDim2.fromOffset(0, 250), Size = UDim2.fromOffset(620, 52), Font = Enum.Font.Michroma, TextScaled = true, TextColor3 = rgb(240, 246, 255), Text = title, Parent = center })
	local bar = new("Frame", { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 322), Size = UDim2.fromOffset(420, 6), BackgroundColor3 = rgb(40, 46, 74), Parent = center }, { corner(3) })
	local fill = new("Frame", { Size = UDim2.fromScale(0, 1), BackgroundColor3 = rgb(255, 255, 255), Parent = bar }, { corner(3), new("UIGradient", { Color = ColorSequence.new(rgb(60, 225, 255), rgb(255, 78, 172)) }) })
	local text =
		new("TextLabel", { BackgroundTransparency = 1, Position = UDim2.fromOffset(0, 338), Size = UDim2.fromOffset(620, 22), Font = Enum.Font.GothamBold, TextSize = 16, TextColor3 = rgb(160, 178, 214), Text = status, Parent = center })
	local tip = new("TextLabel", {
		BackgroundTransparency = 1,
		Position = UDim2.fromOffset(0, 384),
		Size = UDim2.fromOffset(620, 44),
		Font = Enum.Font.GothamMedium,
		TextSize = 16,
		TextWrapped = true,
		TextColor3 = rgb(255, 214, 120),
		Text = TIPS[math.random(1, #TIPS)],
		Parent = center,
	})

	local screen = { gui = gui, closed = false }
	local target, shown = 0, 0
	local started = os.clock()
	local lastTip = started
	local connection
	connection = RunService.RenderStepped:Connect(function(dt)
		if not gui.Parent then
			if screen.closed then
				connection:Disconnect()
			end
			return
		end
		local t = os.clock()
		shown += (target - shown) * math.min(1, dt * 3.5)
		clip.Size = UDim2.fromOffset(math.floor(shown * SIZE + 0.5), SIZE)
		fill.Size = UDim2.fromScale(shown, 1)
		sponge.Position = UDim2.fromOffset(shown * SIZE, 118 + math.sin(t * 9) * 58)
		local blink = if t % 3.1 < 0.12 then 5 else 34
		for _, e in eyes do
			e.Size = UDim2.fromOffset(40, blink)
		end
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
			TweenService:Create(group, TweenInfo.new(s), { GroupTransparency = 1 }):Play()
			task.wait(s + 0.05)
			gui:Destroy()
		end)
	end
	return screen
end

return LoadingScreen
