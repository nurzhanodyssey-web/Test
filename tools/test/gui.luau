-- Computes where GUI objects land on the screen (the parts of the Roblox layout rules this game
-- uses) for the fake Roblox in mock.luau. Fills AbsolutePosition / AbsoluteSize and returns a flat
-- list of things to draw for tools/view/index.html.
local roblox = require("@lune/roblox")
local V2 = roblox.Vector2

local Gui = {}

local WIDE = { GothamBlack = 0.66, Michroma = 0.82, FredokaOne = 0.56, LuckiestGuy = 0.58, Sarpanch = 0.6, GothamBold = 0.6, BuilderSansExtraBold = 0.56, BuilderSansBold = 0.54 }

local function get(o, name: string, default: any)
	local ok, v = pcall(function()
		return o[name]
	end)
	if ok and v ~= nil then
		return v
	end
	return default
end
Gui.Get = get

local function plain(text: string): string
	return (string.gsub(text, "<[^>]->", ""))
end

function Gui.TextSize(o, size: number, wrap: number?): (number, number)
	local k = WIDE[get(o, "Font", roblox.Enum.Font.Gotham).Name] or 0.55
	local w, lines = 0, 0
	for _, l in string.split(plain(o.Text), "\n") do
		local lw = (utf8.len(l) or #l) * size * k
		if wrap and lw > wrap then
			lines += math.ceil(lw / wrap)
			w = wrap
		else
			lines += 1
			w = math.max(w, lw)
		end
	end
	return w, lines * size * 1.15
end

local function sorted(container)
	local list = {}
	for i, c in container:GetChildren() do
		if c:IsA("GuiObject") and get(c, "Visible", true) then
			table.insert(list, { c = c, order = get(c, "LayoutOrder", 0), z = get(c, "ZIndex", 1), i = i })
		end
	end
	return list
end

local function padding(o, k: number, w: number, h: number): (number, number, number, number)
	local p = o:FindFirstChildOfClass("UIPadding")
	if not p then
		return 0, 0, 0, 0
	end
	local function u(d, side)
		return d.Scale * side + d.Offset * k
	end
	return u(p.PaddingLeft, w), u(p.PaddingRight, w), u(p.PaddingTop, h), u(p.PaddingBottom, h)
end

local sizeOf

-- Size of everything inside a container (for AutomaticSize and list layouts).
local function contentSize(o, k: number, w: number, h: number): (number, number)
	local layout = o:FindFirstChildOfClass("UIListLayout")
	local cw, ch = 0, 0
	local n = 0
	for _, e in sorted(o) do
		local sw, sh = sizeOf(e.c, k, w, h)
		n += 1
		if layout then
			local gap = (if n > 1 then layout.Padding.Scale * (if layout.FillDirection.Name == "Vertical" then h else w) + layout.Padding.Offset * k else 0)
			if layout.FillDirection.Name == "Vertical" then
				cw, ch = math.max(cw, sw), ch + sh + gap
			else
				cw, ch = cw + sw + gap, math.max(ch, sh)
			end
		else
			local pos = get(e.c, "Position", roblox.UDim2.new())
			cw = math.max(cw, pos.X.Offset * k + sw)
			ch = math.max(ch, pos.Y.Offset * k + sh)
		end
	end
	return cw, ch
end

function sizeOf(o, k: number, pw: number, ph: number): (number, number, number)
	local s = get(o, "Size", roblox.UDim2.new())
	local w, h = s.X.Scale * pw + s.X.Offset * k, s.Y.Scale * ph + s.Y.Offset * k
	local own = o:FindFirstChildOfClass("UIScale")
	local ck = k
	if own then
		ck = k * own.Scale
		w *= own.Scale
		h *= own.Scale
	end
	local auto = get(o, "AutomaticSize", roblox.Enum.AutomaticSize.None).Name
	if auto ~= "None" then
		local l, r, t, b = padding(o, ck, w, h)
		local cw, ch = contentSize(o, ck, math.max(0, w - l - r), math.max(0, h - t - b))
		if o:IsA("TextLabel") or o:IsA("TextButton") then
			local tw, th = Gui.TextSize(o, o.TextSize * ck, if auto == "Y" and get(o, "TextWrapped", false) then w - l - r else nil)
			cw, ch = math.max(cw, tw), math.max(ch, th)
		end
		if auto ~= "Y" then
			w = math.max(w, cw + l + r)
		end
		if auto ~= "X" then
			h = math.max(h, ch + t + b)
		end
	end
	local limit = o:FindFirstChildOfClass("UISizeConstraint")
	if limit then
		w = math.clamp(w, limit.MinSize.X * k, math.max(limit.MinSize.X * k, limit.MaxSize.X * k))
		h = math.clamp(h, limit.MinSize.Y * k, math.max(limit.MinSize.Y * k, limit.MaxSize.Y * k))
	end
	local ratio = o:FindFirstChildOfClass("UIAspectRatioConstraint")
	if ratio and h > 0 then
		if w / h > ratio.AspectRatio then
			w = h * ratio.AspectRatio
		else
			h = w / ratio.AspectRatio
		end
	end
	return w, h, ck
end

local function hex(c): string
	return c:ToHex()
end
local function keypoints(seq, value)
	local out = {}
	for _, p in seq.Keypoints do
		table.insert(out, { p.Time, value(p) })
	end
	return out
end

-- Parts inside a ViewportFrame as flat shaded polygons (far ones first).
local BOX = { { 1, 0, 0 }, { -1, 0, 0 }, { 0, 1, 0 }, { 0, -1, 0 }, { 0, 0, 1 }, { 0, 0, -1 } }
local function viewport(o, x, y, w, h, fade)
	local camera = get(o, "CurrentCamera", nil) or o:FindFirstChildOfClass("Camera")
	if not camera then
		return nil
	end
	local V3 = roblox.Vector3
	local cam, half = camera.CFrame, math.tan(math.rad(camera.FieldOfView) / 2)
	local light = get(o, "LightDirection", V3.new(-1, -1, -1)).Unit
	local amb, lit = get(o, "Ambient", roblox.Color3.new(0.6, 0.6, 0.6)), get(o, "LightColor", roblox.Color3.new(1, 1, 1))
	local faces = {}
	local function face(points, normal, color, alpha: number, glow: boolean)
		local center = V3.new(0, 0, 0)
		for _, p in points do
			center += p
		end
		center /= #points
		if (center - cam.Position):Dot(normal) >= 0 then
			return
		end
		local d = math.max(0, -normal:Dot(light))
		local c = if glow then color else roblox.Color3.new(math.min(1, color.R * (amb.R * 0.75 + lit.R * d * 0.6)), math.min(1, color.G * (amb.G * 0.75 + lit.G * d * 0.6)), math.min(1, color.B * (amb.B * 0.75 + lit.B * d * 0.6)))
		local flat = {}
		for _, p in points do
			local l = cam:PointToObjectSpace(p)
			local z = math.max(0.01, -l.Z)
			table.insert(flat, x + w / 2 + l.X / z / half * h / 2)
			table.insert(flat, y + h / 2 - l.Y / z / half * h / 2)
		end
		table.insert(faces, { depth = (center - cam.Position).Magnitude, c = hex(c), a = alpha * (1 - fade), p = flat })
	end
	for _, d in o:GetDescendants() do
		if d:IsA("BasePart") and d.Transparency < 0.98 then
			local cf, s = d.CFrame, d.Size / 2
			local alpha, glow = 1 - d.Transparency, d.Material.Name == "Neon"
			local shape = if d:IsA("Part") then d.Shape.Name else "Block"
			if shape == "Ball" then
				local r = math.min(s.X, s.Y, s.Z)
				local points = {}
				for i = 0, 17 do
					local a = i / 18 * math.pi * 2
					table.insert(points, cf.Position + cam:VectorToWorldSpace(V3.new(math.cos(a) * r, math.sin(a) * r, 0)))
				end
				face(points, (cam.Position - cf.Position).Unit, d.Color, alpha, glow)
			elseif shape == "Cylinder" then
				local n = 16
				local ring = { {}, {} }
				for i = 0, n - 1 do
					local a = i / n * math.pi * 2
					for e = 1, 2 do
						ring[e][i + 1] = cf:PointToWorldSpace(V3.new(if e == 1 then -s.X else s.X, math.cos(a) * s.Y, math.sin(a) * s.Z))
					end
				end
				for i = 1, n do
					local j = i % n + 1
					local a = (i - 0.5) / n * math.pi * 2
					face({ ring[1][i], ring[1][j], ring[2][j], ring[2][i] }, cf:VectorToWorldSpace(V3.new(0, math.cos(a), math.sin(a))), d.Color, alpha, glow)
				end
				face(ring[1], -cf.RightVector, d.Color, alpha, glow)
				face(ring[2], cf.RightVector, d.Color, alpha, glow)
			else
				for _, f in BOX do
					local nrm = V3.new(f[1], f[2], f[3])
					local u = V3.new(f[2], f[3], f[1])
					local v = nrm:Cross(u)
					local points = {}
					for _, c in { { 1, 1 }, { 1, -1 }, { -1, -1 }, { -1, 1 } } do
						local l = nrm + u * c[1] + v * c[2]
						table.insert(points, cf:PointToWorldSpace(l * s))
					end
					face(points, cf:VectorToWorldSpace(nrm), d.Color, alpha, glow)
				end
			end
		end
	end
	table.sort(faces, function(a, b)
		return a.depth > b.depth
	end)
	for _, f in faces do
		f.depth = nil
	end
	return faces
end

local function describe(o, x, y, w, h, k, fade, clip, rot)
	local bt = get(o, "BackgroundTransparency", 0)
	local d = { x = x, y = y, w = w, h = h, n = o.Name, class = o.ClassName }
	if rot ~= 0 then
		d.rot = rot
	end
	if clip then
		d.clip = clip
	end
	local corner = o:FindFirstChildOfClass("UICorner")
	if corner then
		d.r = math.min(corner.CornerRadius.Scale * math.min(w, h) + corner.CornerRadius.Offset * k, math.min(w, h) / 2)
	end
	local alpha = (1 - bt) * (1 - fade)
	if alpha > 0.003 then
		d.bg = hex(get(o, "BackgroundColor3", roblox.Color3.new(1, 1, 1)))
		d.a = alpha
	end
	local isText = o:IsA("TextLabel") or o:IsA("TextButton") or o:IsA("TextBox")
	for _, c in o:GetChildren() do
		if c.ClassName == "UIStroke" and c.Enabled then
			local s = { color = hex(c.Color), t = c.Thickness * k, a = (1 - c.Transparency) * (1 - fade) }
			local g = c:FindFirstChildOfClass("UIGradient")
			if g then
				s.color = hex(g.Color.Keypoints[1].Value)
			end
			if isText and c.ApplyStrokeMode.Name == "Contextual" then
				d.textStroke = s
			else
				d.stroke = s
			end
		elseif c.ClassName == "UIGradient" and c.Enabled then
			d.grad = {
				rot = c.Rotation,
				colors = keypoints(c.Color, function(p)
					return hex(p.Value)
				end),
				alpha = keypoints(c.Transparency, function(p)
					return 1 - p.Value
				end),
			}
		end
	end
	if isText and o.Text ~= "" then
		d.text = plain(o.Text)
		d.font = get(o, "Font", roblox.Enum.Font.Gotham).Name
		d.color = hex(get(o, "TextColor3", roblox.Color3.new()))
		d.ta = (1 - get(o, "TextTransparency", 0)) * (1 - fade)
		d.size = get(o, "TextSize", 14) * k
		d.scaled = get(o, "TextScaled", false)
		local limit = o:FindFirstChildOfClass("UITextSizeConstraint")
		if limit then
			d.max = limit.MaxTextSize * k
		end
		d.wrap = get(o, "TextWrapped", false) or d.scaled
		d.ax = get(o, "TextXAlignment", roblox.Enum.TextXAlignment.Center).Name
		d.ay = get(o, "TextYAlignment", roblox.Enum.TextYAlignment.Center).Name
		if get(o, "TextStrokeTransparency", 1) < 1 and not d.textStroke then
			d.textStroke = { color = hex(get(o, "TextStrokeColor3", roblox.Color3.new())), t = 1, a = (1 - o.TextStrokeTransparency) * (1 - fade) }
		end
		local l, r, t, b = padding(o, k, w, h)
		d.pad = { l, r, t, b }
	end
	if o.ClassName == "ViewportFrame" then
		d.polys = viewport(o, x, y, w, h, fade)
	end
	if (o:IsA("ImageLabel") or o:IsA("ImageButton")) and o.Image ~= "" then
		d.image = o.Image
		d.tint = hex(get(o, "ImageColor3", roblox.Color3.new(1, 1, 1)))
		d.ia = (1 - get(o, "ImageTransparency", 0)) * (1 - fade)
	end
	return d
end

-- root: ScreenGui, SurfaceGui or BillboardGui. Returns a list of draw commands.
function Gui.Layout(root, width: number, height: number, left: number?, top: number?)
	local out = {}
	local visit
	-- rot: rotations of the ancestors, { angle, cx, cy }: children turn around their parent's centre
	local function place(o, x, y, w, h, k, ck, fade, clip, rot)
		pcall(function()
			o.AbsolutePosition = V2.new(x, y)
			o.AbsoluteSize = V2.new(w, h)
		end)
		local own = get(o, "Rotation", 0)
		if own ~= 0 then
			rot = table.clone(rot)
			table.insert(rot, { own, x + w / 2, y + h / 2 })
		end
		local group = if o.ClassName == "CanvasGroup" then get(o, "GroupTransparency", 0) else 0
		local f = 1 - (1 - fade) * (1 - group)
		local cx, cy, turn = x + w / 2, y + h / 2, 0
		for i = #rot, 1, -1 do
			local a, dx, dy = math.rad(rot[i][1]), cx - rot[i][2], cy - rot[i][3]
			cx = rot[i][2] + dx * math.cos(a) - dy * math.sin(a)
			cy = rot[i][3] + dx * math.sin(a) + dy * math.cos(a)
			turn += rot[i][1]
		end
		table.insert(out, describe(o, cx - w / 2, cy - h / 2, w, h, ck, f, if turn == 0 then clip else nil, turn))
		if get(o, "ClipsDescendants", false) or o.ClassName == "ScrollingFrame" or o.ClassName == "CanvasGroup" then
			local x0, y0, x1, y1 = x, y, x + w, y + h
			if clip then
				x0, y0, x1, y1 = math.max(x0, clip[1]), math.max(y0, clip[2]), math.min(x1, clip[3]), math.min(y1, clip[4])
			end
			clip = { x0, y0, x1, y1 }
		end
		visit(o, x, y, w, h, ck, f, clip, rot)
	end
	function visit(o, x, y, w, h, k, fade, clip, rot)
		local l, r, t, b = padding(o, k, w, h)
		x, y, w, h = x + l, y + t, math.max(0, w - l - r), math.max(0, h - t - b)
		if o.ClassName == "ScrollingFrame" then
			y -= get(o, "CanvasPosition", V2.new(0, 0)).Y
		end
		local kids = sorted(o)
		local spots = {}
		local list = o:FindFirstChildOfClass("UIListLayout")
		local grid = o:FindFirstChildOfClass("UIGridLayout")
		if list or grid then
			local byOrder = table.clone(kids)
			table.sort(byOrder, function(p, q)
				if p.order ~= q.order then
					return p.order < q.order
				end
				return p.i < q.i
			end)
			if grid then
				local cw, ch = grid.CellSize.X.Scale * w + grid.CellSize.X.Offset * k, grid.CellSize.Y.Scale * h + grid.CellSize.Y.Offset * k
				local gx, gy = grid.CellPadding.X.Scale * w + grid.CellPadding.X.Offset * k, grid.CellPadding.Y.Scale * h + grid.CellPadding.Y.Offset * k
				local perRow = math.max(1, math.floor((w + gx + 0.01) / (cw + gx)))
				if grid.FillDirectionMaxCells > 0 then
					perRow = math.min(perRow, grid.FillDirectionMaxCells)
				end
				local rows = math.ceil(#byOrder / perRow)
				local gridW = math.min(#byOrder, perRow) * (cw + gx) - gx
				local gridH = rows * (ch + gy) - gy
				local ox = if grid.HorizontalAlignment.Name == "Center" then (w - gridW) / 2 elseif grid.HorizontalAlignment.Name == "Right" then w - gridW else 0
				local oy = if grid.VerticalAlignment.Name == "Center" then (h - gridH) / 2 elseif grid.VerticalAlignment.Name == "Bottom" then h - gridH else 0
				for i, e in byOrder do
					local c, row = (i - 1) % perRow, math.floor((i - 1) / perRow)
					local _, _, ck = sizeOf(e.c, k, w, h)
					spots[e.c] = { x + ox + c * (cw + gx), y + oy + row * (ch + gy), cw, ch, ck }
				end
			else
				local vertical = list.FillDirection.Name == "Vertical"
				local gap = list.Padding.Scale * (if vertical then h else w) + list.Padding.Offset * k
				local total = 0
				local sizes = {}
				for i, e in byOrder do
					local sw, sh, ck = sizeOf(e.c, k, w, h)
					sizes[i] = { sw, sh, ck }
					total += (if vertical then sh else sw) + (if i > 1 then gap else 0)
				end
				pcall(function()
					list.AbsoluteContentSize = if vertical then V2.new(0, total) else V2.new(total, 0)
				end)
				local along = if vertical then list.VerticalAlignment.Name else list.HorizontalAlignment.Name
				local across = if vertical then list.HorizontalAlignment.Name else list.VerticalAlignment.Name
				local free = (if vertical then h else w) - total
				local at = if along == "Center" then free / 2 elseif along == "Bottom" or along == "Right" then free else 0
				for i, e in byOrder do
					local sw, sh, ck = sizes[i][1], sizes[i][2], sizes[i][3]
					local spare = (if vertical then w - sw else h - sh)
					local off = if across == "Center" then spare / 2 elseif across == "Right" or across == "Bottom" then spare else 0
					spots[e.c] = if vertical then { x + off, y + at, sw, sh, ck } else { x + at, y + off, sw, sh, ck }
					at += (if vertical then sh else sw) + gap
				end
			end
		end
		table.sort(kids, function(p, q)
			if p.z ~= q.z then
				return p.z < q.z
			end
			return p.i < q.i
		end)
		for _, e in kids do
			local c = e.c
			local s = spots[c]
			if s then
				place(c, s[1], s[2], s[3], s[4], k, s[5], fade, clip, rot)
			else
				local sw, sh, ck = sizeOf(c, k, w, h)
				local pos = get(c, "Position", roblox.UDim2.new())
				local a = get(c, "AnchorPoint", V2.new(0, 0))
				place(c, x + pos.X.Scale * w + pos.X.Offset * k - a.X * sw, y + pos.Y.Scale * h + pos.Y.Offset * k - a.Y * sh, sw, sh, k, ck, fade, clip, rot)
			end
		end
	end
	visit(root, left or 0, top or 0, width, height, 1, 0, nil, {})
	return out
end

return Gui
