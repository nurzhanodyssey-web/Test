-- Plays the trailer of the game (src/client/Trailer.luau) on the fake Roblox and writes down
-- everything the camera can see, 30 pictures a second: what stands, moved, changed its colour,
-- which particles were thrown and what was heard. tools/view/film.html draws the video from it.
--   lune run tools/view/film      -> build/view/film.json (the set) and film-frames.txt (a line per picture)
local fs = require("@lune/fs")
local roblox = require("@lune/roblox")
local serde = require("@lune/serde")
local Mock = require("../test/mock")
local Scene = require("./scene")

local FPS, W, H = 30, 1280, 720
local OWNER = 501
local real = os.clock()
math.randomseed(11) -- the same film every time

local function r(n: number): number
	return math.floor(n * 1000 + 0.5) / 1000
end
local function join(row, cf)
	for _, c in { cf:GetComponents() } do
		table.insert(row, r(c))
	end
	return row
end

------------------------------------------------------------------------
-- The owner opens the trailer
------------------------------------------------------------------------
Mock.Setup({ world = true, owner = OWNER })
Mock.game:GetService("UserInputService").TouchEnabled = false
Mock.game:GetService("UserInputService").KeyboardEnabled = true
Mock.Run(Mock.serverFolder:FindFirstChild("Main"))
local player, ctx = Mock.AddPlayer("Ann", { id = OWNER, joinData = { TeleportData = { team = 1, difficulty = 1, trailer = true } } })
ctx.camera.ViewportSize = roblox.Vector2.new(W, H)
Mock.StartClient(ctx)
local function find(name: string)
	return player.PlayerGui:FindFirstChild(name, true)
end
assert(
	Mock.Until(function()
		return find("TrailerPlay") ~= nil
	end, 8),
	"the trailer panel did not open"
)
Mock.Wait(9) -- the lifts go up

------------------------------------------------------------------------
-- The set: what never changes is written once
------------------------------------------------------------------------
local terrain = Mock.workspace.Terrain
local world = Mock.workspace:FindFirstChild("World")
local moving = {} -- everything in here is looked at in every picture
for _, name in { "Giant", "Dirt", "Hunter", "Lift4", "Lift8" } do
	table.insert(moving, world:FindFirstChild(name))
end
table.insert(moving, world:FindFirstChild("Gate"):FindFirstChild("Top"))
table.insert(moving, Mock.workspace:FindFirstChild("ClientEffects"))
local lamps = {} -- blinking parts, turning gears
local function within(d, list): boolean
	for _, root in list do
		if d:IsDescendantOf(root) then
			return true
		end
	end
	return false
end
for _, d in Mock.workspace:GetDescendants() do
	for _, tag in { "Flicker", "Blink", "SpinZ", "Bob", "Train", "Flyer" } do
		if d:HasTag(tag) and not within(d, moving) then
			if d:IsA("BasePart") then
				table.insert(lamps, d)
			end
			for _, c in d:GetDescendants() do
				if c:IsA("BasePart") then
					table.insert(lamps, c)
				end
			end
			break
		end
	end
end
local isLamp = {}
for _, d in lamps do
	isLamp[d] = true
end

local materials, matIndex = {}, {}
local function material(d): number
	local name = d.Material.Name
	if not matIndex[name] then
		table.insert(materials, name)
		matIndex[name] = #materials - 1
	end
	return matIndex[name]
end
local function colour(d)
	local c = d.Color
	return math.floor(c.R * 255 + 0.5), math.floor(c.G * 255 + 0.5), math.floor(c.B * 255 + 0.5)
end
local function sequence(s)
	local out = {}
	for _, k in s.Keypoints do
		table.insert(out, if typeof(k.Value) == "Color3" then { r(k.Time), math.floor(k.Value.R * 255 + 0.5), math.floor(k.Value.G * 255 + 0.5), math.floor(k.Value.B * 255 + 0.5) } else { r(k.Time), r(k.Value) })
	end
	return out
end
local function emitter(e)
	return {
		texture = string.match(e.Texture, "([%w_]+)%.%w+$") or e.Texture,
		color = sequence(e.Color),
		size = sequence(e.Size),
		alpha = sequence(e.Transparency),
		speed = { e.Speed.Min, e.Speed.Max },
		life = { e.Lifetime.Min, e.Lifetime.Max },
		accel = { e.Acceleration.X, e.Acceleration.Y, e.Acceleration.Z },
		spread = e.SpreadAngle.X,
		light = e.LightEmission,
		turn = { e.RotSpeed.Min, e.RotSpeed.Max },
		drag = e.Drag,
	}
end

local set = { fps = FPS, w = W, h = H, materials = materials, parts = {}, signs = {}, lights = {}, emitters = {}, kinds = {}, giant = {}, hunter = {}, dirt = {}, tones = {}, tools = {} }
for name, tone in Mock.RequireShared("GiantDef").Tones do
	set.tones[name] = { dusty = { colour({ Color = tone.dusty }) }, clean = { colour({ Color = tone.clean }) } }
end
for _, tool in Mock.RequireShared("Config").Tools do
	set.tools[tool.id] = tool.fx
end
local characters = {}
for _, c in Mock.characters do
	table.insert(characters, c.model)
end
for _, d in Mock.workspace:GetDescendants() do
	if within(d, characters) then
		continue
	end
	if d:IsA("BasePart") and d.ClassName ~= "Terrain" then
		if d.Transparency < 0.98 and not isLamp[d] and not within(d, moving) then
			table.insert(set.parts, join({ Scene.Shape(d), material(d), select(1, colour(d)), select(2, colour(d)), select(3, colour(d)), r(d.Transparency), r(d.Size.X), r(d.Size.Y), r(d.Size.Z) }, d.CFrame))
		end
	elseif d:IsA("SurfaceGui") and d.Parent:IsA("BasePart") and d.Enabled and not within(d, moving) then
		table.insert(set.signs, Scene.Surface(d))
	elseif d:IsA("BillboardGui") and not d:IsDescendantOf(terrain) then
		local sign = Scene.Billboard(Mock, d, ctx, W, H)
		if sign then
			table.insert(set.signs, sign)
		end
	elseif d:IsA("Light") and d.Parent:IsA("BasePart") and d.Enabled and not within(d, moving) then
		local p = d.Parent.CFrame.Position
		table.insert(set.lights, { r(p.X), r(p.Y), r(p.Z), d.Color:ToHex(), d.Range, d.Brightness })
	elseif d:IsA("ParticleEmitter") and d.Enabled and d.Rate > 0 and d.Parent:IsA("BasePart") then
		local e = emitter(d)
		e.rate = d.Rate
		e.at = join({}, d.Parent.CFrame)
		e.box = { d.Parent.Size.X, d.Parent.Size.Y, d.Parent.Size.Z }
		table.insert(set.emitters, e)
	end
end
local lighting = Mock.game:GetService("Lighting")
local air = lighting:FindFirstChild("Atmosphere")
set.mood = { clock = lighting.ClockTime, ambient = lighting.OutdoorAmbient:ToHex(), haze = air.Color:ToHex(), density = air.Density }

------------------------------------------------------------------------
-- One line per picture
------------------------------------------------------------------------
local ids, known, count = {}, {}, 0 -- known[part] = { alpha, r, g, b, material, size, 12 numbers of the place }
local seen = {}
local function look(d, frame, faint: boolean)
	seen[d] = frame.n
	local alpha = r(if faint then 1 - (1 - d.Transparency) * (1 - Mock.Hidden(d)) else d.Transparency)
	local k = known[d]
	if alpha > 0.98 then
		if k and k.alpha <= 0.98 then
			k.alpha = 1
			table.insert(frame.paint, { ids[d], 1 })
		end
		return
	end
	local red, green, blue = colour(d)
	local mat = material(d)
	local cf = { d.CFrame:GetComponents() }
	for i, v in cf do
		cf[i] = r(v)
	end
	local size = d.Size
	if not k then
		ids[d] = count
		count += 1
		known[d] = { alpha = alpha, r = red, g = green, b = blue, mat = mat, size = size, cf = cf }
		local row = { ids[d], Scene.Shape(d), mat, red, green, blue, alpha, r(size.X), r(size.Y), r(size.Z) }
		table.move(cf, 1, 12, #row + 1, row)
		table.insert(frame.add, row)
		return
	end
	if k.alpha ~= alpha or k.r ~= red or k.g ~= green or k.b ~= blue or k.mat ~= mat then
		k.alpha, k.r, k.g, k.b, k.mat = alpha, red, green, blue, mat
		table.insert(frame.paint, { ids[d], alpha, red, green, blue, mat })
	end
	if k.size ~= size then
		k.size = size
		table.insert(frame.size, { ids[d], r(size.X), r(size.Y), r(size.Z) })
	end
	for i, v in cf do
		if v ~= k.cf[i] then
			k.cf = cf
			table.insert(frame.move, { ids[d], table.unpack(cf) })
			break
		end
	end
end

local frame
Mock.onEmit = function(e, n: number)
	if not frame then
		return
	end
	if not set.kinds[e.Name] then
		set.kinds[e.Name] = emitter(e)
	end
	table.insert(frame.emit, join({ e.Name, n }, Mock.G.__get(e.Parent, "WorldCFrame")))
end
Mock.onSound = function(s)
	if frame then
		table.insert(frame.sound, { s.Name, r(s.PlaybackSpeed), r(s.Volume), string.match(s.SoundId, "%d+") })
	end
end

local signs = {} -- signs on moving things: [gui] = index
local lines = {}
local length = Mock.Trailer or 28
local shapes = { [moving[1]] = set.giant, [moving[2]] = set.dirt, [moving[3]] = set.hunter }
frame = nil
Mock.As(ctx, function()
	frame = { n = 0, emit = {}, sound = {} }
	Mock.Click(find("TrailerPlay"))
end)
local first = frame
for n = 1, math.ceil((length + 0.25) * FPS) do
	frame = { n = n, add = {}, paint = {}, size = {}, move = {}, gone = {}, signs = {}, emit = if n == 1 then first.emit else {}, sound = if n == 1 then first.sound else {} }
	Mock.Step(1 / FPS)
	for _, root in moving do
		local faint = root.Name == "Lift4" or root.Name == "Lift8" or root.Name == "Top"
		for _, d in root:GetDescendants() do
			if d:IsA("BasePart") then
				local new = not ids[d]
				look(d, frame, faint)
				if new and ids[d] and shapes[root] then
					table.insert(shapes[root], { ids[d], d:GetAttribute("Tone") or "" }) -- which numbers belong to the robots
				end
			elseif d:IsA("SurfaceGui") and d.Parent:IsA("BasePart") then
				local s = signs[d]
				if not s and d.Enabled then
					table.insert(set.signs, Scene.Surface(d))
					s = { index = #set.signs - 1, on = false }
					signs[d] = s
				end
				if s and s.on ~= d.Enabled then
					s.on = d.Enabled
					table.insert(frame.signs, { s.index, if s.on then 1 else 0 })
				end
			end
		end
	end
	for _, d in lamps do
		look(d, frame, false)
	end
	for d, k in known do
		if seen[d] ~= n then
			table.insert(frame.gone, ids[d])
			known[d] = nil
		end
	end
	-- the camera, the hero, its spray, the words
	frame.cam = join({}, ctx.camera.CFrame)
	frame.fov = r(ctx.camera.FieldOfView)
	local character = player.Character
	local tool = character:FindFirstChild("CleaningTool")
	frame.hero = join({}, character:FindFirstChild("HumanoidRootPart").CFrame)
	frame.tool = tool and tool:GetAttribute("ToolId")
	frame.ui = {}
	for _, d in terrain:GetDescendants() do
		if d:IsA("Beam") and d.Enabled and d.Attachment1 and not frame.spray then
			local p = Mock.G.__get(d.Attachment1, "WorldCFrame").Position
			frame.spray = { r(p.X), r(p.Y), r(p.Z) }
		elseif d:IsA("BillboardGui") then
			local _, list = Scene.Billboard(Mock, d, ctx, W, H)
			table.move(list or {}, 1, #(list or {}), #frame.ui + 1, frame.ui)
		end
	end
	local screens = Scene.Interface(Mock, ctx, W, H)
	table.move(screens, 1, #screens, #frame.ui + 1, frame.ui)
	for key, v in frame do
		if type(v) == "table" and next(v) == nil then
			frame[key] = nil -- nothing happened: shorter lines
		end
	end
	table.insert(lines, serde.encode("json", frame))
	if n % 100 == 0 then
		print(string.format("%d pictures, %.0f s", n, os.clock() - real))
	end
end

fs.writeDir("build/view")
fs.writeFile("build/view/film-frames.txt", table.concat(lines, "\n"))
fs.writeFile("build/view/film.json", serde.encode("json", set))
print(string.format("%d pictures, %d standing parts, %d moving parts, %d signs, %d emitters", #lines, #set.parts, count, #set.signs, #set.emitters))
Mock.Summary()
