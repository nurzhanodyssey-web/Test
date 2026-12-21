-- Shared look for every HUD: rounded dark glass panels, bold outlined text, bouncy buttons.
local TweenService = game:GetService("TweenService")

local W = {}

W.FONT = Enum.Font.FredokaOne
W.Colors = {
	panel = Color3.fromRGB(24, 27, 38),
	row = Color3.fromRGB(38, 43, 60),
	text = Color3.new(1, 1, 1),
	sub = Color3.fromRGB(170, 190, 230),
	coin = Color3.fromRGB(255, 205, 50),
	gear = Color3.fromRGB(120, 230, 255),
	green = Color3.fromRGB(70, 210, 110),
	blue = Color3.fromRGB(60, 150, 255),
	purple = Color3.fromRGB(170, 90, 255),
	red = Color3.fromRGB(230, 70, 80),
	gray = Color3.fromRGB(100, 105, 125),
	outline = Color3.fromRGB(12, 12, 20),
}

function W.corner(parent, r: number?)
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, r or 12)
	c.Parent = parent
	return c
end

function W.stroke(parent, thickness: number?, color: Color3?, transparency: number?)
	local s = Instance.new("UIStroke")
	s.Thickness = thickness or 2
	s.Color = color or W.Colors.outline
	s.Transparency = transparency or 0
	s.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	s.Parent = parent
	return s
end

-- vertical light-to-dark shading, gives flat colors some depth
function W.shade(parent, amount: number?)
	local g = Instance.new("UIGradient")
	local a = amount or 0.25
	g.Color = ColorSequence.new(Color3.new(1, 1, 1), Color3.new(1 - a, 1 - a, 1 - a))
	g.Rotation = 90
	g.Parent = parent
	return g
end

function W.label(parent, text: string, size: UDim2?, color: Color3?)
	local l = Instance.new("TextLabel")
	l.BackgroundTransparency = 1
	l.Font = W.FONT
	l.Text = text
	l.TextScaled = true
	l.TextColor3 = color or W.Colors.text
	l.Size = size or UDim2.fromScale(1, 1)
	local s = Instance.new("UIStroke")
	s.Thickness = 2
	s.Color = W.Colors.outline
	s.Parent = l
	l.Parent = parent
	return l
end

function W.panel(parent, size: UDim2, pos: UDim2, color: Color3?, transparency: number?)
	local f = Instance.new("Frame")
	f.Size = size
	f.Position = pos
	f.BackgroundColor3 = color or W.Colors.panel
	f.BackgroundTransparency = transparency or 0.1
	W.corner(f, 14)
	W.stroke(f, 3)
	f.Parent = parent
	return f
end

function W.button(parent, text: string, color: Color3, onClick: (() -> ())?)
	local b = Instance.new("TextButton")
	b.AutoButtonColor = false
	b.Font = W.FONT
	b.Text = text
	b.TextScaled = true
	b.TextColor3 = Color3.new(1, 1, 1)
	b.BackgroundColor3 = color
	b.TextStrokeTransparency = 0
	b.TextStrokeColor3 = W.Colors.outline
	W.corner(b, 12)
	W.stroke(b, 3)
	W.shade(b, 0.3)
	local pad = Instance.new("UIPadding")
	pad.PaddingTop = UDim.new(0.16, 0)
	pad.PaddingBottom = UDim.new(0.16, 0)
	pad.PaddingLeft = UDim.new(0.08, 0)
	pad.PaddingRight = UDim.new(0.08, 0)
	pad.Parent = b
	local scale = Instance.new("UIScale")
	scale.Parent = b
	local function tween(v)
		TweenService:Create(scale, TweenInfo.new(0.12, Enum.EasingStyle.Back), { Scale = v }):Play()
	end
	b.MouseEnter:Connect(function()
		tween(1.06)
	end)
	b.MouseLeave:Connect(function()
		tween(1)
	end)
	b.MouseButton1Down:Connect(function()
		tween(0.93)
	end)
	b.MouseButton1Up:Connect(function()
		tween(1.06)
	end)
	if onClick then
		b.MouseButton1Click:Connect(onClick)
	end
	b.Parent = parent
	return b
end

-- A rounded counter like "💰 1.2K" with a colored badge.
function W.pill(parent, icon: string, color: Color3, pos: UDim2)
	local f = W.panel(parent, UDim2.fromOffset(210, 50), pos, W.Colors.panel, 0.15)
	local badge = Instance.new("Frame")
	badge.Size = UDim2.fromOffset(42, 42)
	badge.Position = UDim2.fromOffset(4, 4)
	badge.BackgroundColor3 = color
	W.corner(badge, 21)
	W.stroke(badge, 2)
	W.shade(badge, 0.35)
	badge.Parent = f
	local i = W.label(badge, icon, UDim2.fromScale(0.8, 0.8))
	i.Position = UDim2.fromScale(0.1, 0.1)
	local value = W.label(f, "0", UDim2.new(1, -62, 0.8, 0), color)
	value.Position = UDim2.new(0, 54, 0.1, 0)
	value.TextXAlignment = Enum.TextXAlignment.Left
	return f, value
end

-- A centered window with a title, a close button and a scrolling list.
function W.window(parent, title: string, width: number, height: number, accent: Color3)
	local f = W.panel(parent, UDim2.fromOffset(width, height), UDim2.new(0.5, -width / 2, 0.5, -height / 2), W.Colors.panel, 0.05)
	f.Visible = false
	local constraint = Instance.new("UISizeConstraint")
	constraint.MaxSize = Vector2.new(width, height)
	f.Size = UDim2.new(0.92, 0, 0.8, 0)
	f.Position = UDim2.new(0.5, 0, 0.5, 0)
	f.AnchorPoint = Vector2.new(0.5, 0.5)
	constraint.Parent = f
	local header = Instance.new("Frame")
	header.Size = UDim2.new(1, 0, 0, 54)
	header.BackgroundColor3 = accent
	W.corner(header, 14)
	W.shade(header, 0.35)
	header.Parent = f
	local t = W.label(header, title, UDim2.new(1, -80, 0, 38))
	t.Position = UDim2.new(0, 16, 0, 8)
	t.TextXAlignment = Enum.TextXAlignment.Left
	local close = W.button(header, "X", W.Colors.red)
	close.Size = UDim2.fromOffset(42, 42)
	close.Position = UDim2.new(1, -50, 0, 6)
	close.MouseButton1Click:Connect(function()
		f.Visible = false
	end)
	local list = Instance.new("ScrollingFrame")
	list.Size = UDim2.new(1, -20, 1, -72)
	list.Position = UDim2.new(0, 10, 0, 64)
	list.BackgroundTransparency = 1
	list.BorderSizePixel = 0
	list.ScrollBarThickness = 6
	list.AutomaticCanvasSize = Enum.AutomaticSize.Y
	list.CanvasSize = UDim2.new()
	list.Parent = f
	local layout = Instance.new("UIListLayout")
	layout.Padding = UDim.new(0, 8)
	layout.SortOrder = Enum.SortOrder.LayoutOrder
	layout.Parent = list
	local pad = Instance.new("UIPadding")
	pad.PaddingTop = UDim.new(0, 4)
	pad.PaddingLeft = UDim.new(0, 4)
	pad.PaddingRight = UDim.new(0, 10)
	pad.Parent = list
	local scale = Instance.new("UIScale")
	scale.Parent = f
	local api = { frame = f, list = list }
	function api.Toggle(show: boolean?)
		local v = if show == nil then not f.Visible else show
		f.Visible = v
		if v then
			scale.Scale = 0.85
			TweenService:Create(scale, TweenInfo.new(0.2, Enum.EasingStyle.Back), { Scale = 1 }):Play()
		end
	end
	return api
end

-- One row of a shop: color swatch, name, description, and an action button on the right.
function W.row(list, order: number, swatchColor: Color3, icon: string?)
	local row = Instance.new("Frame")
	row.Size = UDim2.new(1, 0, 0, 72)
	row.BackgroundColor3 = W.Colors.row
	row.LayoutOrder = order
	W.corner(row, 12)
	W.stroke(row, 2, W.Colors.outline, 0.3)
	row.Parent = list
	local swatch = Instance.new("Frame")
	swatch.Size = UDim2.fromOffset(52, 52)
	swatch.Position = UDim2.fromOffset(10, 10)
	swatch.BackgroundColor3 = swatchColor
	W.corner(swatch, 14)
	W.stroke(swatch, 2)
	W.shade(swatch, 0.35)
	swatch.Parent = row
	if icon then
		local i = W.label(swatch, icon, UDim2.fromScale(0.7, 0.7))
		i.Position = UDim2.fromScale(0.15, 0.15)
	end
	local name = W.label(row, "", UDim2.new(1, -220, 0, 28))
	name.Position = UDim2.new(0, 72, 0, 8)
	name.TextXAlignment = Enum.TextXAlignment.Left
	local desc = W.label(row, "", UDim2.new(1, -220, 0, 22), W.Colors.sub)
	desc.Position = UDim2.new(0, 72, 0, 40)
	desc.TextXAlignment = Enum.TextXAlignment.Left
	local act = W.button(row, "", W.Colors.green)
	act.Size = UDim2.fromOffset(130, 50)
	act.Position = UDim2.new(1, -140, 0, 11)
	return { frame = row, name = name, desc = desc, button = act }
end

-- Floating text that rises and fades.
function W.popup(parent, text: string, color: Color3, pos: UDim2, size: number?)
	local l = W.label(parent, text, UDim2.fromOffset(220, size or 36), color)
	l.Position = pos
	l.AnchorPoint = Vector2.new(0.5, 0.5)
	TweenService:Create(l, TweenInfo.new(1, Enum.EasingStyle.Quad), {
		Position = pos - UDim2.fromOffset(0, 60),
		TextTransparency = 1,
	}):Play()
	local s = l:FindFirstChildOfClass("UIStroke")
	if s then
		TweenService:Create(s, TweenInfo.new(1), { Transparency = 1 }):Play()
	end
	task.delay(1.05, function()
		l:Destroy()
	end)
end

-- Toast line under the top bar + big center announcement.
function W.toaster(gui)
	local toast = W.label(gui, "", UDim2.new(0.6, 0, 0, 30))
	toast.Position = UDim2.new(0.2, 0, 0, 70)
	toast.TextTransparency = 1
	local big = W.label(gui, "", UDim2.new(0.84, 0, 0, 64), Color3.fromRGB(255, 230, 80))
	big.Position = UDim2.new(0.08, 0, 0.2, 0)
	big.TextTransparency = 1
	local id = 0
	return function(text: string, kind: string?)
		id += 1
		local my = id
		local target = if kind == "big" then big else toast
		target.Text = text
		target.TextColor3 = if kind == "good"
			then Color3.fromRGB(120, 255, 140)
			elseif kind == "bad" then Color3.fromRGB(255, 110, 110)
			elseif kind == "big" then Color3.fromRGB(255, 230, 80)
			else Color3.new(1, 1, 1)
		target.TextTransparency = 0
		local s = target:FindFirstChildOfClass("UIStroke")
		if s then
			s.Transparency = 0
		end
		if kind == "big" then
			local scale = target:FindFirstChildOfClass("UIScale") or Instance.new("UIScale")
			scale.Parent = target
			scale.Scale = 1.4
			TweenService:Create(scale, TweenInfo.new(0.35, Enum.EasingStyle.Back), { Scale = 1 }):Play()
		end
		task.delay(if kind == "big" then 4 else 2.4, function()
			if my == id or kind == "big" then
				TweenService:Create(target, TweenInfo.new(0.5), { TextTransparency = 1 }):Play()
				if s then
					TweenService:Create(s, TweenInfo.new(0.5), { Transparency = 1 }):Play()
				end
			end
		end)
	end
end

return W
