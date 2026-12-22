--!nonstrict
-- Building blocks of the interface: dark glass, thin lines, drawn icons, animated buttons and bars.
local GuiService = game:GetService("GuiService")
local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")
local UserInputService = game:GetService("UserInputService")
local Workspace = game:GetService("Workspace")

local Shared = game:GetService("ReplicatedStorage"):WaitForChild("Shared")
local ToolModels = require(Shared.ToolModels)
local Sounds = require(script.Parent.Sounds)

local UI = {}

local rgb = Color3.fromRGB
local C = {
	ink = rgb(9, 12, 21),
	glass = rgb(15, 20, 34),
	glass2 = rgb(27, 35, 56),
	line = rgb(104, 132, 188),
	text = rgb(240, 245, 255),
	dim = rgb(150, 166, 198),
	cyan = rgb(60, 225, 255),
	pink = rgb(255, 78, 172),
	gold = rgb(255, 204, 72),
	steel = rgb(178, 202, 232),
	green = rgb(92, 232, 148),
	red = rgb(255, 84, 98),
	violet = rgb(172, 124, 255),
	orange = rgb(255, 156, 58),
}
UI.C = C
UI.TITLE = Enum.Font.Michroma
UI.BLACK = Enum.Font.GothamBlack
UI.BOLD = Enum.Font.GothamBold
UI.TEXT = Enum.Font.GothamMedium
UI.Touch = UserInputService.TouchEnabled and not UserInputService.KeyboardEnabled

function UI.New(class: string, props, children: { Instance }?)
	local o = Instance.new(class)
	if o:IsA("GuiObject") then
		o.BorderSizePixel = 0
	end
	local parent = nil
	for k, v in props do
		if k == "Parent" then
			parent = v
		else
			o[k] = v
		end
	end
	if children then
		for _, c in children do
			c.Parent = o
		end
	end
	o.Parent = parent
	return o
end
local New = UI.New

function UI.Tween(o: Instance, seconds: number, props, style: Enum.EasingStyle?, direction: Enum.EasingDirection?)
	local t = TweenService:Create(o, TweenInfo.new(seconds, style or Enum.EasingStyle.Quad, direction or Enum.EasingDirection.Out), props)
	t:Play()
	return t
end

function UI.Corner(radius: number, scale: boolean?)
	return New("UICorner", { CornerRadius = if scale then UDim.new(radius, 0) else UDim.new(0, radius) })
end
function UI.Stroke(color: Color3, thickness: number?, transparency: number?, contextual: boolean?)
	return New("UIStroke", {
		Color = color,
		Thickness = thickness or 1,
		Transparency = transparency or 0,
		ApplyStrokeMode = if contextual then Enum.ApplyStrokeMode.Contextual else Enum.ApplyStrokeMode.Border,
	})
end
function UI.Gradient(a: Color3, b: Color3, rotation: number?, alpha: NumberSequence?)
	return New("UIGradient", { Color = ColorSequence.new(a, b), Rotation = rotation or 90, Transparency = alpha or NumberSequence.new(0) })
end
-- visible in the middle, fades out to both sides
UI.FadeSides = NumberSequence.new({
	NumberSequenceKeypoint.new(0, 1),
	NumberSequenceKeypoint.new(0.22, 0.15),
	NumberSequenceKeypoint.new(0.78, 0.15),
	NumberSequenceKeypoint.new(1, 1),
})
-- dark enough to read on, fades out only at the right end
UI.FadeRight = NumberSequence.new({
	NumberSequenceKeypoint.new(0, 0.08),
	NumberSequenceKeypoint.new(0.8, 0.22),
	NumberSequenceKeypoint.new(1, 1),
})

------------------------------------------------------------------------
-- Screen: a ScreenGui with a root frame designed for 1280 x 720 that scales to any window
------------------------------------------------------------------------
local screens = {}
local fitListeners = {}
-- fn(scale, topInset): called now and whenever the window changes; topInset = height of the Roblox bar
function UI.OnFit(fn)
	table.insert(fitListeners, fn)
	fn(UI.Scale or 1, UI.TopInset or 58)
end
local function fit()
	local camera = Workspace.CurrentCamera
	local size = camera and camera.ViewportSize or Vector2.new(1280, 720)
	if size.X < 10 then
		return
	end
	local k = math.min(size.X / 1280, size.Y / 720)
	if UI.Touch then
		k *= 1.22
	end
	k = math.clamp(k, 0.55, 1.6)
	UI.Scale = k
	for _, s in screens do
		s.scale.Scale = k
		s.root.Size = UDim2.fromScale(1 / k, 1 / k)
	end
	UI.TopInset = GuiService:GetGuiInset().Y / k
	for _, fn in fitListeners do
		fn(k, UI.TopInset)
	end
end
function UI.Screen(name: string, order: number, insets: Enum.ScreenInsets?)
	local gui = New("ScreenGui", {
		Name = name,
		ResetOnSpawn = false,
		DisplayOrder = order,
		ZIndexBehavior = Enum.ZIndexBehavior.Sibling,
		ScreenInsets = insets or Enum.ScreenInsets.DeviceSafeInsets,
	})
	local scale = New("UIScale", {})
	local root = New("Frame", { Name = "Root", BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Parent = gui }, { scale })
	table.insert(screens, { root = root, scale = scale })
	gui.Parent = Players.LocalPlayer:WaitForChild("PlayerGui")
	fit()
	return root, gui
end
task.spawn(function()
	local camera = Workspace.CurrentCamera
	while not camera do
		task.wait()
		camera = Workspace.CurrentCamera
	end
	camera:GetPropertyChangedSignal("ViewportSize"):Connect(fit)
	fit()
end)

------------------------------------------------------------------------
-- Text and panels
------------------------------------------------------------------------
function UI.Label(parent: Instance?, text: string, props)
	local o = New("TextLabel", {
		BackgroundTransparency = 1,
		Font = UI.BOLD,
		TextSize = 15,
		TextColor3 = C.text,
		Text = text,
		Size = UDim2.new(1, 0, 0, 20),
		TextXAlignment = Enum.TextXAlignment.Left,
	})
	for k, v in props or {} do
		o[k] = v
	end
	o.Parent = parent
	return o
end

function UI.Panel(parent: Instance?, props, accent: Color3?)
	local p = New("Frame", { BackgroundColor3 = C.glass, BackgroundTransparency = 0.1 }, {
		UI.Corner(10),
		UI.Stroke(accent or C.line, 1.2, if accent then 0.35 else 0.6),
	})
	for k, v in props or {} do
		p[k] = v
	end
	p.Parent = parent
	return p
end

-- A thin glowing line that fades at both ends.
function UI.Line(parent: Instance?, color: Color3, props)
	local l = New("Frame", { BackgroundColor3 = color, Size = UDim2.new(1, 0, 0, 2) }, {
		UI.Gradient(Color3.new(1, 1, 1), Color3.new(1, 1, 1), 0, UI.FadeSides),
	})
	for k, v in props or {} do
		l[k] = v
	end
	l.Parent = parent
	return l
end

function UI.List(direction: string?, gap: number?, props)
	local l = New("UIListLayout", {
		FillDirection = if direction == "x" then Enum.FillDirection.Horizontal else Enum.FillDirection.Vertical,
		Padding = UDim.new(0, gap or 6),
		SortOrder = Enum.SortOrder.LayoutOrder,
	})
	for k, v in props or {} do
		l[k] = v
	end
	return l
end
function UI.Pad(l: number, t: number?, r: number?, b: number?)
	return New("UIPadding", {
		PaddingLeft = UDim.new(0, l),
		PaddingTop = UDim.new(0, t or l),
		PaddingRight = UDim.new(0, r or l),
		PaddingBottom = UDim.new(0, b or t or l),
	})
end

------------------------------------------------------------------------
-- Buttons
------------------------------------------------------------------------
-- opts: Text, Color, TextColor, TextSize, Font, Ghost (outline only), Sound, OnClick + any GuiObject property
function UI.Button(parent: Instance?, opts)
	local color = opts.Color or C.cyan
	local ghost = opts.Ghost
	local scale = New("UIScale", {})
	local stroke = UI.Stroke(if ghost then color else color:Lerp(C.ink, 0.45), if ghost then 1.4 else 1.6, if ghost then 0.25 else 0)
	local b = New("TextButton", {
		AutoButtonColor = false,
		BackgroundColor3 = if ghost then color:Lerp(C.ink, 0.82) else color,
		BackgroundTransparency = if ghost then 0.25 else 0,
		Font = opts.Font or UI.BLACK,
		TextSize = opts.TextSize or 15,
		TextColor3 = opts.TextColor or (if ghost then color:Lerp(C.text, 0.45) else C.ink),
		Text = opts.Text or "",
	}, {
		UI.Corner(opts.Radius or 8),
		stroke,
		scale,
		UI.Gradient(Color3.new(1, 1, 1), if ghost then Color3.new(1, 1, 1) else rgb(196, 200, 216), 90),
	})
	for k, v in opts do
		if k ~= "Text" and k ~= "Color" and k ~= "TextColor" and k ~= "TextSize" and k ~= "Font" and k ~= "Ghost" and k ~= "Sound" and k ~= "OnClick" and k ~= "Radius" then
			b[k] = v
		end
	end
	b.MouseEnter:Connect(function()
		if b.Active then
			UI.Tween(scale, 0.12, { Scale = 1.04 })
			Sounds.Play("Hover")
		end
	end)
	b.MouseLeave:Connect(function()
		UI.Tween(scale, 0.15, { Scale = 1 })
	end)
	b.MouseButton1Down:Connect(function()
		UI.Tween(scale, 0.06, { Scale = 0.95 })
	end)
	b.MouseButton1Up:Connect(function()
		UI.Tween(scale, 0.18, { Scale = 1 }, Enum.EasingStyle.Back)
	end)
	b.Activated:Connect(function()
		if not b.Active then
			return
		end
		Sounds.Play(opts.Sound or "Click")
		if opts.OnClick then
			opts.OnClick()
		end
	end)
	b.Parent = parent
	return b
end

-- Repaints a button made by UI.Button.
function UI.Paint(b: TextButton, color: Color3, textColor: Color3?)
	if b:GetAttribute("Paint") == color then
		return
	end
	b:SetAttribute("Paint", color)
	b.BackgroundColor3 = color
	b.TextColor3 = textColor or C.ink
	local s = b:FindFirstChildOfClass("UIStroke")
	if s then
		s.Color = color:Lerp(C.ink, 0.45)
	end
end

------------------------------------------------------------------------
-- Progress bar
------------------------------------------------------------------------
function UI.Bar(parent: Instance?, color: Color3, props)
	local fill = New("Frame", { Name = "Fill", BackgroundColor3 = color, Size = UDim2.fromScale(0, 1) }, {
		UI.Corner(1, true),
		UI.Gradient(Color3.new(1, 1, 1), rgb(170, 180, 205), 90),
	})
	local ghost = New("Frame", { Name = "Ghost", BackgroundColor3 = Color3.new(1, 1, 1), BackgroundTransparency = 0.55, Size = UDim2.fromScale(0, 1) }, { UI.Corner(1, true) })
	local back = New("Frame", { BackgroundColor3 = C.ink, BackgroundTransparency = 0.25, Size = UDim2.new(1, 0, 0, 8) }, {
		UI.Corner(1, true),
		UI.Stroke(color, 1, 0.65),
		ghost,
		fill,
	})
	for k, v in props or {} do
		back[k] = v
	end
	back.Parent = parent
	local bar = { frame = back, fill = fill, value = 0 }
	-- the bright part follows at once, the white "ghost" catches up when the value drops
	function bar.Set(share: number, instant: boolean?)
		share = math.clamp(share, 0, 1)
		if math.abs(share - bar.value) < 0.0004 and not instant then
			return
		end
		local down = share < bar.value
		bar.value = share
		if instant then
			fill.Size = UDim2.fromScale(share, 1)
			ghost.Size = UDim2.fromScale(share, 1)
		else
			UI.Tween(fill, 0.2, { Size = UDim2.fromScale(share, 1) })
			UI.Tween(ghost, if down then 0.7 else 0.2, { Size = UDim2.fromScale(share, 1) })
		end
		fill.Visible = share > 0.001
	end
	function bar.Color(c: Color3)
		if fill.BackgroundColor3 ~= c then
			fill.BackgroundColor3 = c
			back.UIStroke.Color = c
		end
	end
	bar.Set(0, true)
	return bar
end

------------------------------------------------------------------------
-- Drawn icons
------------------------------------------------------------------------
local function dot(parent: Instance, x: number, y: number, w: number, h: number, color: Color3, radius: number?, rotation: number?)
	return New("Frame", {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(x, y),
		Size = UDim2.fromScale(w, h),
		BackgroundColor3 = color,
		Rotation = rotation or 0,
		Parent = parent,
	}, { UI.Corner(radius or 1, true) })
end
local function holder(parent: Instance?, size: number, props)
	local f = New("Frame", { BackgroundTransparency = 1, Size = UDim2.fromOffset(size, size) })
	for k, v in props or {} do
		f[k] = v
	end
	f.Parent = parent
	return f
end

-- A gold coin with a little robot face.
function UI.Coin(parent: Instance?, size: number, props)
	local f = holder(parent, size, props)
	local disc = dot(f, 0.5, 0.5, 1, 1, rgb(255, 204, 72))
	UI.Gradient(rgb(255, 240, 170), rgb(226, 132, 26), 60).Parent = disc
	UI.Stroke(rgb(126, 68, 8), math.max(1, size / 22)).Parent = disc
	local inner = dot(f, 0.5, 0.5, 0.74, 0.74, rgb(244, 170, 44))
	UI.Gradient(rgb(226, 140, 30), rgb(255, 214, 96), 60).Parent = inner
	local dark = rgb(122, 66, 10)
	dot(f, 0.38, 0.45, 0.13, 0.17, dark, 0.3)
	dot(f, 0.62, 0.45, 0.13, 0.17, dark, 0.3)
	dot(f, 0.5, 0.67, 0.34, 0.08, dark, 0.4)
	return f
end

-- A steel gear with eight teeth.
function UI.Gear(parent: Instance?, size: number, props, color: Color3?)
	local f = holder(parent, size, props)
	local base = color or C.steel
	local dark = base:Lerp(rgb(20, 28, 48), 0.62)
	for i = 0, 3 do
		local tooth = dot(f, 0.5, 0.5, 0.24, 1, base, 0.25, i * 45)
		UI.Gradient(base:Lerp(Color3.new(1, 1, 1), 0.35), base:Lerp(dark, 0.45), 90).Parent = tooth
	end
	local disc = dot(f, 0.5, 0.5, 0.76, 0.76, base)
	UI.Gradient(base:Lerp(Color3.new(1, 1, 1), 0.5), base:Lerp(dark, 0.5), 60).Parent = disc
	dot(f, 0.5, 0.5, 0.5, 0.5, dark)
	dot(f, 0.5, 0.5, 0.28, 0.28, base:Lerp(Color3.new(1, 1, 1), 0.2))
	return f
end

-- Robux hexagon (the built-in icon)
function UI.Robux(parent: Instance?, size: number, props)
	local i = New("ImageLabel", { BackgroundTransparency = 1, Size = UDim2.fromOffset(size, size), Image = "rbxasset://textures/ui/RobuxIcon.png", ScaleType = Enum.ScaleType.Fit })
	for k, v in props or {} do
		i[k] = v
	end
	i.Parent = parent
	return i
end

function UI.Lock(parent: Instance?, size: number, props, color: Color3?)
	local f = holder(parent, size, props)
	local c = color or C.dim
	local ring = dot(f, 0.5, 0.36, 0.46, 0.56, C.ink)
	ring.BackgroundTransparency = 1
	UI.Stroke(c, math.max(1.5, size / 11)).Parent = ring
	dot(f, 0.5, 0.68, 0.76, 0.54, c, 0.18)
	dot(f, 0.5, 0.68, 0.14, 0.22, C.ink, 0.5)
	return f
end

function UI.Arrow(parent: Instance?, size: number, rotation: number, color: Color3, props)
	local f = holder(parent, size, props)
	f.Rotation = rotation -- 0 = up
	dot(f, 0.33, 0.45, 0.17, 0.66, color, 0.5, 45)
	dot(f, 0.67, 0.45, 0.17, 0.66, color, 0.5, -45)
	return f
end

-- 3D picture of a cleaning tool.
function UI.ToolIcon(parent: Instance?, toolId: string, size: UDim2, props)
	local vp = New("ViewportFrame", {
		BackgroundTransparency = 1,
		Size = size,
		Ambient = rgb(170, 176, 196),
		LightColor = rgb(255, 246, 230),
		LightDirection = Vector3.new(-1, -2, -1.4),
	})
	for k, v in props or {} do
		vp[k] = v
	end
	local def = ToolModels[toolId]
	local lo, hi = Vector3.new(1, 1, 1) * 99, Vector3.new(1, 1, 1) * -99
	for _, spec in def do
		if type(spec) ~= "table" then
			continue
		end
		local p = Instance.new("Part")
		p.Anchored = true
		if spec[1] ~= "Block" then
			p.Shape = Enum.PartType[spec[1]]
		end
		p.Size = spec[2]
		p.CFrame = spec[3]
		p.Color = spec[4]
		p.Material = if spec[5] == Enum.Material.Neon then Enum.Material.Neon else Enum.Material.SmoothPlastic
		p.Transparency = (spec[6] or 0) * 0.5
		p.TopSurface = Enum.SurfaceType.Smooth
		p.BottomSurface = Enum.SurfaceType.Smooth
		p.Parent = vp
		local c = spec[3].Position
		local longest = math.max(spec[2].X, spec[2].Y, spec[2].Z) / 2
		local half = Vector3.new(math.min(longest, 0.9), math.min(longest, 0.9), longest)
		lo, hi = lo:Min(c - half), hi:Max(c + half)
	end
	local center, radius = (lo + hi) / 2, (hi - lo).Magnitude / 2
	local camera = Instance.new("Camera")
	camera.FieldOfView = 30
	local direction = Vector3.new(1, 0.55, 0.62).Unit
	camera.CFrame = CFrame.lookAt(center + direction * (radius / math.tan(math.rad(15)) * 0.86), center) * CFrame.Angles(0, 0, math.rad(-18))
	camera.Parent = vp
	vp.CurrentCamera = camera
	vp.Parent = parent
	return vp
end

------------------------------------------------------------------------
-- Counters: a slim strip that fades out to the right. kind = "coin" | "gear"
------------------------------------------------------------------------
function UI.Counter(parent: Instance?, kind: string, props)
	local coin = kind == "coin"
	local color = if coin then C.gold else C.steel
	local f = New("Frame", { BackgroundColor3 = C.glass, Size = UDim2.fromOffset(190, 32) }, {
		UI.Gradient(Color3.new(1, 1, 1), Color3.new(1, 1, 1), 0, UI.FadeRight),
	})
	for k, v in props or {} do
		f[k] = v
	end
	New("Frame", { BackgroundColor3 = color, Position = UDim2.new(0, 0, 1, -2), Size = UDim2.new(1, 0, 0, 2), Parent = f }, {
		UI.Gradient(Color3.new(1, 1, 1), Color3.new(1, 1, 1), 0, NumberSequence.new(0, 1)),
	})
	local icon = if coin then UI.Coin(f, 26) else UI.Gear(f, 27)
	icon.AnchorPoint = Vector2.new(0.5, 0.5)
	icon.Position = UDim2.new(0, 18, 0.5, -1)
	local pop = New("UIScale", { Parent = icon })
	local number = UI.Label(f, "0", {
		Position = UDim2.fromOffset(38, 0),
		Size = UDim2.new(0, 10, 1, -2),
		AutomaticSize = Enum.AutomaticSize.X,
		Font = UI.BLACK,
		TextSize = 20,
		TextColor3 = Color3.new(1, 1, 1),
	})
	if coin then
		UI.Gradient(rgb(255, 244, 190), rgb(255, 184, 48), 90).Parent = number
	else
		UI.Gradient(rgb(244, 250, 255), rgb(140, 176, 222), 90).Parent = number
	end
	local extra = UI.Label(f, if coin then "" else "GEARS", {
		AnchorPoint = Vector2.new(1, 0),
		Position = UDim2.new(1, -20, 0, 0),
		Size = UDim2.new(0, 70, 1, -2),
		TextSize = 12,
		TextColor3 = if coin then C.green else C.dim,
		TextXAlignment = Enum.TextXAlignment.Right,
	})
	f.Parent = parent
	local counter = { frame = f, icon = icon, number = number, extra = extra, value = 0, shown = 0 }
	function counter.Set(value: number, instant: boolean?)
		if value > counter.value and not instant then
			pop.Scale = 1.28
			UI.Tween(pop, 0.35, { Scale = 1 }, Enum.EasingStyle.Back)
			if not coin then
				icon.Rotation = 0
				UI.Tween(icon, 0.6, { Rotation = 90 })
			end
		end
		counter.value = value
		if instant then
			counter.shown = value
		end
	end
	-- call every frame: the number runs to its value
	function counter.Step(dt: number, format)
		if counter.shown ~= counter.value then
			local d = counter.value - counter.shown
			counter.shown = if math.abs(d) < 0.6 then counter.value else counter.shown + d * math.min(1, dt * 10)
		end
		local text = format(counter.shown + 0.01)
		if number.Text ~= text then
			number.Text = text
		end
	end
	return counter
end

------------------------------------------------------------------------
-- Windows (centre of the screen, one at a time)
------------------------------------------------------------------------
local openWindow = nil
function UI.CloseWindow()
	if openWindow then
		openWindow.Close()
	end
end
function UI.IsOpen(): boolean
	return openWindow ~= nil
end

-- Returns { frame, body, Open(), Close(), Toggle(), isOpen }.
function UI.Window(root: Instance, title: string, accent: Color3, width: number, height: number)
	local frame = UI.Panel(root, {
		Name = title,
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.new(0.5, 0, 0.5, 10),
		Size = UDim2.fromOffset(width, height),
		BackgroundTransparency = 0.04,
		Visible = false,
		Active = true,
		ZIndex = 20,
	}, accent)
	local scale = New("UIScale", { Scale = 0.9, Parent = frame })
	New("UISizeConstraint", { MaxSize = Vector2.new(width, height), Parent = frame })
	UI.Label(frame, title, { Position = UDim2.fromOffset(22, 12), Size = UDim2.new(1, -90, 0, 30), Font = UI.TITLE, TextSize = 22, TextColor3 = accent })
	UI.Line(frame, accent, { Position = UDim2.fromOffset(0, 50), Size = UDim2.new(1, 0, 0, 2) })
	local body = New("Frame", { Name = "Body", BackgroundTransparency = 1, Position = UDim2.fromOffset(18, 62), Size = UDim2.new(1, -36, 1, -78), Parent = frame })
	local window = { frame = frame, body = body, isOpen = false }
	function window.Open()
		if window.isOpen then
			return
		end
		UI.CloseWindow()
		openWindow = window
		window.isOpen = true
		if window.OnOpen then
			window.OnOpen()
		end
		frame.Visible = true
		scale.Scale = 0.88
		UI.Tween(scale, 0.22, { Scale = 1 }, Enum.EasingStyle.Back)
		Sounds.Play("Open")
	end
	function window.Close()
		if not window.isOpen then
			return
		end
		window.isOpen = false
		if openWindow == window then
			openWindow = nil
		end
		frame.Visible = false
		if window.OnClose then
			window.OnClose()
		end
	end
	function window.Toggle()
		if window.isOpen then
			window.Close()
		else
			window.Open()
		end
	end
	UI.Button(frame, {
		Text = "✕",
		Color = C.red,
		Ghost = true,
		TextSize = 17,
		AnchorPoint = Vector2.new(1, 0),
		Position = UDim2.new(1, -12, 0, 11),
		Size = UDim2.fromOffset(32, 32),
		OnClick = window.Close,
	})
	return window
end

-- Vertical scroll area that grows with its content.
function UI.Scroll(parent: Instance?, props)
	local s = New("ScrollingFrame", {
		BackgroundTransparency = 1,
		Size = UDim2.fromScale(1, 1),
		CanvasSize = UDim2.new(),
		AutomaticCanvasSize = Enum.AutomaticSize.Y,
		ScrollBarThickness = 5,
		ScrollBarImageColor3 = C.line,
		ScrollingDirection = Enum.ScrollingDirection.Y,
	})
	for k, v in props or {} do
		s[k] = v
	end
	s.Parent = parent
	return s
end

return UI
