-- The trailer mode on the fake Roblox: the owner opens it from the settings, films it, and
-- everything looks like before afterwards.
--   lune run tools/test/trailer                          the whole check
--   lune run tools/test/trailer stranger                 somebody else asks for it
--   lune run tools/test/trailer shot=<second>:<name> ... pictures for tools/view
local process = require("@lune/process")
local roblox = require("@lune/roblox")
local Mock = require("./mock")
local Scene = require("../view/scene")
local V3, V2 = roblox.Vector3, roblox.Vector2

local OWNER = 501
local stranger = table.find(process.args, "stranger") ~= nil
local real = os.clock()
local ok = true
local function check(cond, text: string)
	if not cond then
		ok = false
		print("FAIL " .. text)
	end
end
local function finish()
	ok = Mock.Summary() and ok
	print(string.format("%s  (%.0f s of real time, %.0f s of game)", if ok then "ALL OK" else "FAILED", os.clock() - real, Mock.now))
	process.exit(if ok then 0 else 1)
end

Mock.Setup({ world = true, owner = OWNER })
Mock.game:GetService("UserInputService").TouchEnabled = false
Mock.game:GetService("UserInputService").KeyboardEnabled = true
local Config = Mock.RequireShared("Config")
Mock.Run(Mock.serverFolder:FindFirstChild("Main"))
local player, ctx = Mock.AddPlayer("Ann", { id = if stranger then 502 else OWNER, joinData = { TeleportData = { team = 1, difficulty = 1, trailer = true } } })
ctx.camera.ViewportSize = V2.new(1280, 720)
Mock.StartClient(ctx)
local gui = player.PlayerGui
local function find(name: string)
	return gui:FindFirstChild(name, true)
end

if stranger then
	Mock.Wait(4)
	check(Mock.Attr("Phase") == "Intro", "a stranger gets the normal game, not " .. tostring(Mock.Attr("Phase")))
	check(find("Trailer") == nil, "a stranger sees the owner's panel")
	finish()
end

check(
	Mock.Until(function()
		return Mock.Attr("Phase") == "Trailer" and find("TrailerPlay") ~= nil
	end, 6),
	"the trailer panel did not open"
)
Mock.Wait(9) -- the lifts go up

-- how everything looks now
local world = Mock.workspace:FindFirstChild("World")
local function look()
	local out = {}
	for _, set in { world.Giant, world.Dirt, world.Gate.Top, world.Lift4, world.Lift8 } do
		for _, d in set:GetDescendants() do
			if d:IsA("BasePart") and not d:HasTag("Flicker") and not d:HasTag("Blink") then
				out[d] = { d.Color:ToHex(), d.Material.Name, d.Transparency, d.CFrame.Position }
			end
		end
	end
	return out
end
local function press(name: string)
	Mock.As(ctx, function()
		Mock.Click(find(name))
	end)
end

local shots = {}
for _, a in process.args do
	local t, name = string.match(a, "^shot=([%d%.]+):([%w_]+)$")
	if t then
		table.insert(shots, { t = tonumber(t), name = name })
	end
end
if #shots > 0 then
	table.sort(shots, function(a, b)
		return a.t < b.t
	end)
	press("TrailerPlay")
	local start = Mock.now
	for _, s in shots do
		while Mock.now - start < s.t - 1e-6 do
			Mock.Step(1 / 30)
		end
		Scene.Save(Mock, s.name, { ctx = ctx, w = 1280, h = 720 })
	end
	finish()
end

-- the hero must not run through anything solid
local solid = {}
for _, d in world:GetDescendants() do
	if d:IsA("BasePart") and d.CanCollide and d.Transparency < 0.98 and d.CFrame.Position.Z > 120 and d.CFrame.Position.Y + d.Size.Magnitude / 2 > 1.5 and d.CFrame.Position.Y < 12 then
		table.insert(solid, d)
	end
end
local hits = {}
local function bump()
	local p = Mock.characters[player].root.CFrame.Position
	if p.Z < 120 then
		return
	end
	for _, d in solid do
		local q = d.CFrame:PointToObjectSpace(p)
		local half = d.Size / 2
		if math.abs(q.X) < half.X + 1 and math.abs(q.Y) < half.Y + 1.8 and math.abs(q.Z) < half.Z + 1 then
			hits[d] = p
		end
	end
end

-- 1: only looking
local before = look()
press("TrailerPlay")
Mock.Wait(0.4, 1 / 20)
check(not find("TrailerPlay").Parent.Parent.Visible, "the panel is hidden while the trailer plays")
local seen = {}
Mock.Wait(28.2, 1 / 20, function()
	bump()
	local caption = find("Caption")
	if caption then
		seen[caption:FindFirstChildOfClass("TextLabel").Text] = true
	end
	seen.logo = seen.logo or find("Logo") ~= nil
end)
Mock.Wait(1)
for d, p in hits do
	check(false, string.format("the hero runs through %s at z %.0f x %.1f", d:GetFullName(), p.Z, p.X))
end
local n = 0
for text in seen do
	n += 1
end
check(n == 8, "seven captions and the logo: " .. n)
check(find("TrailerPlay").Parent.Parent.Visible, "the panel is back after the trailer")

-- 2: filming
press("TrailerFilm")
Mock.Wait(32, 1 / 20)
local rec = Mock.recorder
check(rec.films == 1 and rec.length > 27.9 and rec.length < 29.5, "one film of 28-29 seconds: " .. tostring(rec.length))
check(rec.saved == 1, "Roblox offers to save the film")
check(find("TrailerShare").Visible, "the download button appears")
press("TrailerShare")
Mock.Wait(0.2)
check(rec.shared, "the download button works")
local after, changed = look(), 0
for d, a in before do
	local b = after[d]
	for i = 1, 4 do
		if not b or a[i] ~= b[i] and (i < 4 or (a[4] - b[4]).Magnitude > 0.05) then
			changed += 1
			if changed <= 5 then
				print("  changed: " .. d:GetFullName(), a[i], b and b[i])
			end
			break
		end
	end
end
check(changed == 0, changed .. " parts look different after the second take")

-- 3: a device that cannot record
rec.supported = false
press("TrailerFilm")
Mock.Wait(1)
check(find("TrailerFilm").Parent.Parent.Visible and rec.films == 1, "no film on this device, the panel stays")

-- 4: back to the lobby
press("TrailerExit")
Mock.Wait(1)
check(Mock.teleports ~= nil and #Mock.teleports > 0, "the exit button teleports")
finish()
