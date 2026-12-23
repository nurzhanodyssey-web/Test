-- The real client on the fake Roblox: a bot plays with the mouse, the keys and the buttons.
--   lune run tools/test/client world [lose] [-v]     a whole run
--   lune run tools/test/client lobby [-v]            menus, party, solo start
--   diff=2 or diff=3: the other monsters
--   add "touch" to play like on a phone, "friend" for a second player in the world, "leave" if it goes away halfway,
--   "stuck" if the motors of the lifts do not work
local process = require("@lune/process")
local roblox = require("@lune/roblox")
local Mock = require("./mock")
local CF = require("./cframe")
local V3, V2 = roblox.Vector3, roblox.Vector2

local function arg(name: string): boolean
	return table.find(process.args, name) ~= nil
end
local mode = if arg("lobby") then "lobby" else "world"
local touch, lose = arg("touch"), arg("lose")
local withFriend = arg("friend") and mode == "world"
local level = tonumber(string.match(table.concat(process.args, " "), "diff=(%d)")) or 1
Mock.verbose = arg("-v")
local real = os.clock()
local ok = true
local function check(cond, text: string)
	if not cond then
		ok = false
		print("FAIL " .. text)
	end
end

Mock.Setup({ world = mode == "world" })
Mock.stuckLifts = arg("stuck")
if touch then
	Mock.game:GetService("UserInputService").TouchEnabled = true
	Mock.game:GetService("UserInputService").KeyboardEnabled = false
else
	Mock.game:GetService("UserInputService").TouchEnabled = false
	Mock.game:GetService("UserInputService").KeyboardEnabled = true
end
local storage = Mock.game:GetService("ReplicatedStorage")
local Config = Mock.RequireShared("Config")
local GiantDef = Mock.RequireShared("GiantDef")

-- a player who has some workshop levels: the run is shorter
Mock.data["CleanRobot_v1"] = {
	u_501 = {
		gears = 60,
		wins = if level > 1 then 9 else 1,
		runs = 3,
		xp = 900,
		cleaned = 380,
		workshop = if mode == "world" then { Power = 7, Coins = 5, StartTool = 3, Drone = if lose then 0 else 2, Core = if lose then 0 else 3 } else { Power = 4, Coins = 3 },
		dailyDay = 0,
	},
	u_502 = { wins = 1, xp = 2600, workshop = { Power = 7, StartTool = 3, Drone = 2 } },
}
Mock.Run(Mock.serverFolder:FindFirstChild("Main"))
local player, ctx = Mock.AddPlayer("Ann", { id = 501, touch = touch, joinData = if mode == "world" then { TeleportData = { team = if withFriend then 2 else 1, difficulty = level } } else nil })
Mock.StartClient(ctx)
local gui = player.PlayerGui
local pads = storage

local function find(name: string)
	local list = {}
	for _, d in gui:GetDescendants() do
		if d.Name == name then
			table.insert(list, d)
		end
	end
	return list[1], #list
end
-- the same, but remembers what it found (for things that are never rebuilt)
local cache = {}
local function known(name: string)
	if not cache[name] then
		cache[name] = find(name)
	end
	return cache[name]
end
local function visible(inst): boolean
	while inst and not inst:IsA("PlayerGui") do
		if inst:IsA("GuiObject") and not inst.Visible then
			return false
		end
		if inst:IsA("ScreenGui") and not inst.Enabled then
			return false
		end
		inst = inst.Parent
	end
	return inst ~= nil
end
local function click(name: string): boolean
	local b = known(name)
	if b and not pcall(function()
		assert(b.Parent)
	end) then
		b = find(name)
		cache[name] = b
	end
	if not b then
		check(false, "no button " .. name)
		return false
	end
	if not visible(b) then
		return false
	end
	Mock.As(ctx, function()
		Mock.Click(b)
	end)
	return true
end
local function text(name: string): string
	local l = find(name)
	return if l then l.Text else ""
end
-- every visible text (to see what the player reads)
local function said(part: string): boolean
	for _, d in gui:GetDescendants() do
		if (d:IsA("TextLabel") or d:IsA("TextButton")) and string.find(d.Text, part, 1, true) and visible(d) then
			return true
		end
	end
	return false
end

-- pictures of the game for tools/view: shot=<phase>+<seconds>:<name> (the phase "Lobby" = from the start)
local Scene = require("../view/scene")
local shots = {}
local W, H = tonumber(string.match(table.concat(process.args, " "), "w=(%d+)")) or 1280, tonumber(string.match(table.concat(process.args, " "), " h=(%d+)")) or 720
ctx.camera.ViewportSize = V2.new(W, H)
for _, a in process.args do
	local phase, zone, after, name = string.match(a, "^shot=(%a+)(%d*)%+([%d%.]+):([%w_]+)$")
	if phase then
		table.insert(shots, { phase = phase, zone = tonumber(zone), after = tonumber(after), name = name })
	end
end
local shotFrom = {}
local function photograph()
	local phase = if mode == "lobby" then "Lobby" else Mock.Attr("Phase")
	local zone = Mock.Attr("Zone")
	for _, key in { phase, tostring(phase) .. tostring(zone), tostring(Mock.Attr("ZoneState")) .. tostring(zone) } do
		shotFrom[key] = shotFrom[key] or Mock.now
	end
	for i = #shots, 1, -1 do
		local s = shots[i]
		local from = shotFrom[if s.zone then s.phase .. s.zone else s.phase]
		if from and Mock.now - from >= s.after then
			table.remove(shots, i)
			Scene.Save(Mock, s.name, { ctx = ctx, w = W, h = H })
		end
	end
	return #shots == 0
end
local onlyShots = #shots > 0

local function station(def)
	local x = if def.pylon == "+X" then 1 elseif def.pylon == "-X" then -1 else 0
	local z = if x ~= 0 then 0 elseif def.pylon == "-Z" then -1 else 1
	local half = (if x ~= 0 then def.sx else def.sz) / 2 + 9
	return V3.new(def.x + x * half + z * 4, 3.2, def.z + z * half - x * 4)
end

local seenHints = {}
local limit = tonumber(string.match(table.concat(process.args, " "), "max=(%d+)"))
if arg("-p") then
	Mock.profile = {}
end
local function finishTest()
	if Mock.profile then
		local list = {}
		for k, t in Mock.profile do
			table.insert(list, { k, t })
		end
		table.sort(list, function(a, b)
			return a[2] > b[2]
		end)
		for i = 1, math.min(14, #list) do
			print(string.format("  %6.2f s  %s", list[i][2], list[i][1]))
		end
	end
	if arg("-r") then
		for k, n in Mock.remoteLog do
			print("  " .. k .. " " .. n)
		end
		for k, n in Mock.sounds do
			print("  sound " .. k .. " " .. n)
		end
	end
	local moved = 0
	for _, w in Mock.warnings do
		if string.find(w, "is stuck", 1, true) then
			moved += 1
		end
	end
	check(moved == 0 or arg("stuck"), "the motors of the lifts work, but " .. moved .. " were replaced")
	ok = Mock.Summary() and ok
	print(string.format("%s  (%.0f s of real time, %.0f s of game)", if ok then "ALL OK" else "FAILED", os.clock() - real, Mock.now))
	process.exit(if ok then 0 else 1)
end

------------------------------------------------------------------------
if mode == "world" then
	local world
	local marks, lastPhase = {}, ""
	local held = {}
	local function key(name: string, down: boolean)
		if (held[name] or false) ~= down then
			held[name] = down
			Mock.As(ctx, function()
				Mock.Key(ctx, name, down)
			end)
		end
	end
	local finger = nil
	local function mouse(down: boolean)
		if (held.mouse or false) ~= down then
			held.mouse = down
			Mock.As(ctx, function()
				if touch and down then
					finger = Mock.Finger(ctx, known("CleanButton"))
					finger.Down()
					finger.Slide() -- a thumb never stays exactly on the button: the cleaning must go on
				elseif touch then
					finger.Up()
				else
					Mock.MouseButton(ctx, down)
				end
			end)
		end
	end
	local function look(at)
		local c = Mock.characters[player]
		if not c or ctx.camera.CameraType == roblox.Enum.CameraType.Scriptable then
			return
		end
		local p = c.root.CFrame.Position + V3.new(0, 2, 0)
		local dir = (at - p)
		dir = if dir.Magnitude > 0.1 then dir.Unit else V3.new(0, 0, -1)
		ctx.camera.CFrame = CF.lookAt(p - dir * 12 + V3.new(0, 3, 0), at)
		local size = ctx.camera.ViewportSize
		ctx.mouse = V2.new(size.X / 2, size.Y / 2)
	end
	local function pressPrompts()
		local c = Mock.characters[player]
		for _, d in world:GetDescendants() do
			if d:IsA("ProximityPrompt") and d.Enabled and d.ActionText ~= "Call lift" and d.Parent and c then
				local p = d.Parent.CFrame.Position
				if (p - c.root.CFrame.Position).Magnitude <= d.MaxActivationDistance then
					Mock.Fire(d, "Triggered", player)
					return
				end
			end
		end
	end
	local function onLift(lift, platform)
		local c = Mock.characters[player]
		local d = c.root.CFrame.Position - platform.CFrame.Position
		return math.abs(d.X) <= lift.sx / 2 and math.abs(d.Z) <= lift.sz / 2 and d.Y > 0 and d.Y < 7
	end
	-- stand on the lift near a point and ride to its height
	local function rideTo(at)
		local zone = Mock.Attr("Zone")
		local lift = GiantDef.Zones[zone].lift
		local model = world:FindFirstChild("Lift" .. zone)
		local platform = model and model:FindFirstChild("Platform")
		local c = Mock.characters[player]
		if not platform or not c then
			return
		end
		local py = platform.CFrame.Position.Y
		if not onLift(lift, platform) then
			Mock.Put(player, V3.new(lift.x, py + 3.6, lift.z))
		end
		local x = math.clamp(at.X, lift.x - lift.sx / 2 + 1, lift.x + lift.sx / 2 - 1)
		local z = math.clamp(at.Z, lift.z - lift.sz / 2 + 1, lift.z + lift.sz / 2 - 1)
		Mock.WalkTo(player, V3.new(x, 0, z))
		local dy = at.Y - (py + 3.5)
		if dy > 5 and py < lift.h then
			key("Q", false)
			key("E", true)
		elseif dy < -5 and py > 1.3 then
			key("E", false)
			key("Q", true)
		else
			key("E", false)
			key("Q", false)
		end
	end

	local nextBuy, bought, percents = 0, {}, {}
	local prepAt = nil
	local shopOpened = false
	local order = { "Power", "Greed", "Speed", "Crit", "Range", "Splash", "Combo", "Drones" }
	local function buy()
		if Mock.now < nextBuy then
			return
		end
		nextBuy = Mock.now + 0.5
		-- tools: number keys (or taps on the tool bar)
		local run = Mock.runInfo
		if not run then
			return
		end
		for i = #Config.Tools, 1, -1 do
			local t = Config.Tools[i]
			if not run.owned[t.id] and run.coins >= t.price then
				if touch then
					click(t.id)
				else
					key(({ "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight" })[i], true)
					key(({ "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight" })[i], false)
				end
				bought[t.id] = true
				return
			end
		end
		if not shopOpened and visible(known("Toolbar")) then
			shopOpened = true
			if touch then
				click("ShopButton")
			else
				key("B", true)
				key("B", false)
			end
			Mock.Step(0.05)
			check(visible(known("Shop")), "B opens the shop")
			click("TabUpgrades")
			return
		end
		local best, cost = nil, math.huge
		for _, id in order do
			local u = Config.GetUpgrade(id)
			local lv = run.upgrades[id] or 0
			local c = Config.UpgradeCost(u, lv)
			if lv < u.max and c < cost then
				best, cost = id, c
			end
		end
		if best and run.coins > cost then
			if touch and not visible(known("Shop")) then
				click("ShopButton")
				Mock.Step(0.05)
			end
			click("Buy" .. best)
			bought[best] = true
		elseif touch and visible(known("Shop")) then
			-- on a phone the shop covers the CLEAN button: close it to go on
			check(not visible(known("CleanButton")), "the CLEAN button hides behind the shop")
			click("ShopClose")
			Mock.Step(0.1)
			check(visible(known("CleanButton")), "the CLEAN button is back")
			held.mouse = false -- the finger has to press again
			nextBuy = Mock.now + 3
		end
	end
	local attack, sold = nil, 0
	local fought = { punch = 0, block = 0 }
	Mock.As(ctx, function()
		storage:WaitForChild("Remotes")
		storage.Remotes:WaitForChild("RunUpdate").OnClientEvent:Connect(function(r)
			Mock.runInfo = r
		end)
		storage.Remotes:WaitForChild("Hit").OnClientEvent:Connect(function(h)
			if Mock.runInfo then
				Mock.runInfo.coins = h.total
				Mock.runInfo.dust = h.dust or Mock.runInfo.dust
			end
		end)
		storage.Remotes:WaitForChild("Effect").OnClientEvent:Connect(function(name, d)
			if name == "Attack" then
				attack = { kind = d.kind, hit = Mock.now + d.time }
			elseif name == "Sold" then
				sold += 1
			end
		end)
	end)

	-- the second player: a bot that sends what its client would send
	local friend, friendCtx, friendNext, friendCooldown, friendSprays, friendVoted = nil, nil, 0, 0.5, 0, false
	if withFriend then
		friend, friendCtx = Mock.AddPlayer("Ben", { id = 502, joinData = { TeleportData = { team = 2, difficulty = 1 } } })
		Mock.workspace.CurrentCamera = ctx.camera
		Mock.As(friendCtx, function()
			storage.Remotes.RunUpdate.OnClientEvent:Connect(function(r)
				friendCooldown = r.stats and r.stats.cooldown or friendCooldown
			end)
			storage.Remotes.Ready:FireServer()
		end)
		Mock.As(ctx, function()
			storage.Remotes.Effect.OnClientEvent:Connect(function(name, d)
				if name == "Spray" and d.player == friend then
					friendSprays += 1
				end
			end)
		end)
	end
	local function runners(): number
		local n = 0
		for _, d in gui:GetDescendants() do
			if d:IsA("TextLabel") and d.Text == "🏃" and visible(d) then
				n += 1
			end
		end
		return n
	end
	-- is a beam drawn from the tool of the other player?
	local function friendBeam(): boolean
		local at = Mock.characters[friend].root.CFrame.Position
		for _, d in Mock.workspace:GetDescendants() do
			if d:IsA("Beam") and d.Enabled and d.Attachment0 and (Mock.G.__get(d.Attachment0, "WorldPosition") - at).Magnitude < 7 then
				return true
			end
		end
		return false
	end
	-- the final fight with the buttons of the cockpit
	local thumb, bossAt = nil, nil
	local function press(button: string, k: string, down: boolean)
		if not touch then
			key(k, down)
			return
		end
		if (held[button] or false) == down then
			return
		end
		held[button] = down
		Mock.As(ctx, function()
			if down then
				thumb = Mock.Finger(ctx, known(button))
				thumb.Down()
			else
				thumb.Up()
			end
		end)
	end
	local function fight()
		if Mock.now < (bossAt or math.huge) + 8 and not visible(known("PunchButton")) then
			bossAt = bossAt or Mock.now
			return -- the monster is still being introduced
		end
		local soon = attack and Mock.now < attack.hit + 0.4 and attack
		local block = soon and soon.kind == "Swipe" and Mock.now > soon.hit - 0.3 or false
		if fought.punch == 0 then
			check(visible(known("PunchButton")) and visible(known("BlockButton")) and visible(known("LaserButton")), "the buttons of the cockpit are on the screen")
			check(ctx.camera.CameraType == roblox.Enum.CameraType.Scriptable, "the player looks out of the head")
			check(not visible(known("ShopButton")) and not visible(known("Toolbar")), "no shop and no tools in the cockpit")
		end
		fought.punch += 1
		if touch then
			-- one finger: raise the block or punch
			if block then
				press("PunchButton", "", false)
				press("BlockButton", "", true)
			else
				press("BlockButton", "", false)
				press("PunchButton", "", true)
			end
		else
			press("BlockButton", "F", block)
			Mock.As(ctx, function()
				if (held.mouse or false) ~= not block then
					held.mouse = not block
					Mock.MouseButton(ctx, not block)
				end
			end)
		end
		-- on a phone these keys stand in for the stick
		key("W", not soon)
		key("S", soon and soon.kind == "Stomp" or false)
		key("D", soon and soon.kind == "Beam" or false)
		if block then
			fought.block += 1
		end
		if (Mock.Attr("GCharge") or 0) >= 100 and not block then
			if touch then
				press("PunchButton", "", false)
				press("LaserButton", "", true)
				press("LaserButton", "", false)
			else
				key("E", true)
				key("E", false)
			end
		end
	end
	local friendSeen = {}
	local function friendStep(phase: string)
		if not friend or not Mock.characters[friend] then
			return
		end
		local scrub = nil
		if phase == "Chase" then
			Mock.WalkTo(friend, V3.new(7, 0, 80))
			friendSeen.runners = math.max(friendSeen.runners or 0, runners())
		elseif phase == "Clean" and Mock.Attr("ZoneState") == "dirty" then
			local zone = Mock.Attr("Zone")
			if arg("leave") and zone == 3 and Mock.Attr("ZoneProgress") > 0.4 then
				Mock.RemovePlayer(friend, true)
				friendSeen.left = Mock.now
				return
			end
			for _, d in world.Dirt:GetChildren() do
				if d:GetAttribute("Zone") == zone then
					scrub = d -- the last one: Ann takes the nearest
				end
			end
			if scrub and Mock.now >= friendNext then
				local lift, at = GiantDef.Zones[zone].lift, scrub.CFrame.Position
				local x = math.clamp(at.X, lift.x - lift.sx / 2 + 1, lift.x + lift.sx / 2 - 1)
				local z = math.clamp(at.Z, lift.z - lift.sz / 2 + 1, lift.z + lift.sz / 2 - 1)
				Mock.Put(friend, V3.new(x, math.clamp(at.Y, 4, lift.h), z))
			end
			if friendSprays > 4 and not friendSeen.beam then
				friendSeen.beam = friendBeam()
			end
		elseif phase == "Boss" and not lose then
			if Mock.now >= friendNext then
				friendNext = Mock.now + 0.1
				Mock.As(friendCtx, function()
					storage.Remotes.Pilot:FireServer("Punch")
				end)
			end
		elseif phase == "Prep" and Mock.now > (friendSeen.sold or 0) + 1 then
			friendSeen.sold = Mock.now
			Mock.Put(friend, V3.new(0, 3.5, 38))
		elseif (phase == "Victory" or phase == "Defeat") and not friendVoted and find("EndAgain") then
			friendVoted = true
			Mock.As(friendCtx, function()
				storage.Remotes.EndChoice:FireServer("Again")
			end)
			Mock.Wait(0.3)
			check(said("Ben wants to play again"), "the vote of the other player is on the screen")
		end
		if scrub and Mock.now >= friendNext then
			friendNext = Mock.now + friendCooldown
			Mock.As(friendCtx, function()
				if friendSprays % 12 == 11 then
					storage.Remotes.Sell:FireServer()
				end
				storage.Remotes.Scrub:FireServer(scrub)
			end)
		end
	end

	-- off the lift and right under it: after a while it comes down and takes the player along
	local wasUnder = false
	local function standUnder()
		local zone = Mock.Attr("Zone")
		local lift, model = GiantDef.Zones[zone].lift, world:FindFirstChild("Lift" .. zone)
		local platform = model and model:FindFirstChild("Platform")
		if wasUnder or zone < 2 or withFriend or not platform then
			return
		end
		wasUnder = true
		mouse(false)
		Mock.WalkTo(player, nil)
		Mock.Put(player, V3.new(lift.x, platform.CFrame.Position.Y + 3.6, lift.z))
		key("E", true)
		local up = Mock.Until(function()
			return platform.CFrame.Position.Y > 20
		end, 6, 0.1)
		key("E", false)
		check(up, "the lift goes up with the player")
		Mock.Put(player, V3.new(lift.x, 3.6, lift.z))
		local taken = Mock.Until(function()
			return onLift(lift, platform)
		end, 14, 0.1)
		check(taken, "the lift takes the player along instead of squeezing")
		check(platform.CFrame.Position.Y > 3, "it happens in the air, at " .. platform.CFrame.Position.Y)
	end

	local scriptedSeen, titles = 0, {}
	local fullFor, dropSeen = nil, false
	local endShot = false
	local function step()
		world = Mock.workspace:FindFirstChild("World")
		local phase = Mock.Attr("Phase")
		if phase ~= lastPhase then
			table.insert(marks, string.format("%s at %.0f s", tostring(phase), Mock.now))
			lastPhase = phase
			Mock.WalkTo(player, nil)
			if friend then
				Mock.WalkTo(friend, nil)
			end
			for k in held do
				if k == "mouse" then
					mouse(false)
				elseif string.find(k, "Button", 1, true) then
					held[k] = false
				else
					key(k, false)
				end
			end
		end
		if ctx.camera.CameraType == roblox.Enum.CameraType.Scriptable then
			scriptedSeen += 1
		end
		local hint = known("Hint")
		if hint and hint.Visible then
			seenHints[hint:FindFirstChildOfClass("TextLabel").Text] = true
		end
		local c = Mock.characters[player]
		if not c or not world then
			return
		end
		friendStep(phase)
		if phase == "Chase" then
			Mock.WalkTo(player, V3.new(0, 0, 80))
			look(V3.new(0, 8, 60))
			check(c.hum.WalkSpeed > 20 or Mock.now < 1, "sprint in the chase, speed " .. c.hum.WalkSpeed)
		elseif phase == "Clean" then
			local zone, state = Mock.Attr("Zone"), Mock.Attr("ZoneState")
			if state == "dirty" then
				standUnder()
				buy()
				local run = Mock.runInfo
				if run and run.stats and (run.dust or 0) >= run.stats.tank - 0.01 then
					-- the tank is full: down to the station (or throw it away with G, now and then)
					mouse(false)
					fullFor = fullFor or Mock.now
					local dropping = visible(known("DropButton")) -- only high above the station
					dropSeen = dropSeen or dropping
					if sold % 3 == 2 and dropping then
						if touch then
							click("DropButton")
						else
							key("G", true)
							key("G", false)
						end
					elseif Mock.now - fullFor > 1 then
						key("E", false)
						key("Q", false)
						Mock.Put(player, station(GiantDef.Zones[zone].lift))
					end
					return
				end
				fullFor = nil
				local best, bestD = nil, math.huge
				for _, d in world.Dirt:GetChildren() do
					if d:GetAttribute("Zone") == zone then
						local dist = (d.CFrame.Position - c.root.CFrame.Position).Magnitude
						if dist < bestD then
							best, bestD = d, dist
						end
					end
				end
				if best then
					local at = best.CFrame.Position
					look(at)
					rideTo(at)
					if touch and not visible(known("CleanButton")) then
						held.mouse = false
					else
						mouse(true)
					end
				end
				percents[zone] = math.max(percents[zone] or 0, Mock.Attr("ZoneProgress"))
				if arg("-d") and math.floor(Mock.now * 10) % 20 == 0 then
					local ret = known("Reticle")
					local p = c.root.CFrame.Position
					print(
						string.format(
							"%.1f zone %d %.1f%% me %.0f,%.0f,%.0f near %.0f reticle %s adornee %s scrubs %d held %s",
							Mock.now,
							zone,
							Mock.Attr("ZoneProgress") * 100,
							p.X,
							p.Y,
							p.Z,
							bestD,
							tostring(ret and ret.Enabled),
							tostring(ret and ret.Adornee),
							Mock.remoteLog["c->s Scrub"] or 0,
							tostring(held.mouse)
						)
					)
				end
			elseif state == "repair" then
				mouse(false)
				for _, d in world.Giant:GetChildren() do
					if d:GetAttribute("Repair") then
						rideTo(d.CFrame.Position)
						look(d.CFrame.Position)
						break
					end
				end
				pressPrompts()
			else
				mouse(false)
				key("E", false)
				key("Q", false)
			end
		elseif phase == "Prep" then
			if not lose and Mock.now > nextBuy then
				nextBuy = Mock.now + 0.3
				prepAt = prepAt or Mock.now
				check(visible(known("Shop")) or Mock.now - prepAt < 1, "the shop opens by itself before the fight")
				click("Buy" .. Config.GiantUpgrades[math.floor(Mock.now * 3) % #Config.GiantUpgrades + 1].id)
				if Mock.now - prepAt > 6 and not player:GetAttribute("Cockpit") then
					Mock.Put(player, V3.new(0, 3.5, 38))
				end
			end
		elseif phase == "Boss" then
			if not lose then
				fight()
			end
		elseif phase == "Victory" or phase == "Defeat" then
			mouse(false)
			if find("EndScreen") and not endShot and find("EndAgain") then
				endShot = true
				Mock.Wait(2)
				titles.victory = said(if lose then "THE GIANT FELL" else "VICTORY!")
				check(titles.victory, "the end screen has a title")
				click("EndAgain")
			end
		end
	end

	local ended = Mock.Until(function()
		if onlyShots and photograph() then
			finishTest()
		end
		return #Mock.teleports > 0
	end, limit or 1500, 0.1, step)
	if limit then
		print(string.format("  %.0f s of game in %.0f s", Mock.now, os.clock() - real))
		finishTest()
	end
	Mock.Wait(1)
	for _, m in marks do
		print("  " .. m)
	end
	print(string.format("  scripted camera %d steps, animations %d, sprays %d", scriptedSeen, Mock.animations or 0, (Mock.sounds.Scrub or 0) + (Mock.sounds.Water or 0) + (Mock.sounds.Steam or 0) + (Mock.sounds.Laser or 0)))
	for h in seenHints do
		print("  hint: " .. h)
	end
	check(ended, "the run ends (phase " .. tostring(Mock.Attr("Phase")) .. ", zone " .. tostring(Mock.Attr("Zone")) .. " " .. tostring(Mock.Attr("ZoneState")) .. ")")
	check(Mock.Attr("ZonesDone") == 8, "all 8 zones done, got " .. tostring(Mock.Attr("ZonesDone")))
	check(Mock.Attr("Phase") == (if lose then "Defeat" else "Victory"), "phase " .. tostring(Mock.Attr("Phase")))
	check(#world.Dirt:GetChildren() == 0, "no dirt left")
	check(dropSeen, "the button to drop the dust was there")
	check(sold >= 4, "the dust was sold " .. sold .. " times")
	check(lose or (fought.punch > 50 and fought.block > 0), string.format("fought with the buttons (%d steps, %d blocked)", fought.punch, fought.block))
	check(scriptedSeen > 100, "cutscenes move the camera")
	check(ctx.camera.CameraType == roblox.Enum.CameraType.Custom, "the camera is free after the cutscenes")
	check(Mock.animations and Mock.animations >= 1, "the arm holds the tool")
	check(player:GetAttribute("Loaded"), "the loading screen closes")
	check(select(2, find("LoadingScreen")) == 1, "one loading screen while travelling, got " .. select(2, find("LoadingScreen")))
	local tp = Mock.teleports[1]
	local together = withFriend and not friendSeen.left
	check(tp and tp.data and tp.data.team == (if together then 2 else 1), "PLAY AGAIN starts a new world")
	check(tp and #tp.players == (if together then 2 else 1), "PLAY AGAIN takes everybody who wants it")
	if withFriend then
		check(friendSeen.runners == 2, "both players are on the line of the chase, got " .. tostring(friendSeen.runners))
		check(friendSprays > 20 and friendSeen.beam, string.format("the other player is seen cleaning (%d sprays, beam %s)", friendSprays, tostring(friendSeen.beam)))
		check(arg("leave") == (friendSeen.left ~= nil), "the other player left halfway")
	end
	finishTest()
end

------------------------------------------------------------------------
-- Lobby
------------------------------------------------------------------------
local L = Mock.RequireShared("LobbyLayout")
-- "pics": saves the screen at the interesting moments for tools/view
local function pic(name: string)
	if arg("pics") then
		Scene.Save(Mock, "l_" .. name, { ctx = ctx, w = W, h = H })
	end
end
local function follow()
	-- the usual Roblox camera behind the character
	local c = Mock.characters[player]
	if c and ctx.camera.CameraType == roblox.Enum.CameraType.Custom then
		local p = c.root.CFrame.Position + V3.new(0, 2, 0)
		ctx.camera.CFrame = CF.lookAt(p + V3.new(0, 5, 14), p + V3.new(0, 1.5, 0))
	end
end
Mock.Wait(1.5, 0.05)
if arg("pics") then
	Mock.Wait(1.2, 0.05)
	pic("fly1")
	Mock.Wait(2.4, 0.05)
	pic("fly2")
end
check(find("Menu") ~= nil, "the side menu exists")
Mock.Wait(9, 0.05) -- the fly-by
check(ctx.camera.CameraType == roblox.Enum.CameraType.Custom, "the camera is free after the fly-by")
check(visible(find("Menu")), "the menu is visible after the fly-by")
check(player:GetAttribute("Loaded"), "loaded")
check(select(2, find("LoadingScreen")) == 0, "the loading screen is gone")
local daily = find("DAILY GIFT")
check(daily and daily.Visible, "the daily gift opens by itself")
follow()
pic("daily")
click("Claim")
Mock.Wait(0.5)
check(not daily.Visible or text("Claim") == "COME BACK TOMORROW", "the gift is claimed: " .. text("Claim"))
for _, name in { "Workshop", "Daily", "Goals", "Store", "Trails", "Settings", "Play" } do
	check(click(name), "menu button " .. name)
	Mock.Wait(0.3)
	local n = 0
	for _, w in { "GEAR WORKSHOP", "GOALS", "TRAILS", "STORE", "SETTINGS", "CHOOSE A PARTY", "DAILY GIFT" } do
		local f = find(w)
		if f and f.Visible then
			n += 1
		end
	end
	check(n == 1, "exactly one window after " .. name .. ", got " .. n)
	if name ~= "Daily" then
		pic(string.lower(name))
	end
end
click("Workshop")
Mock.Wait(0.2)
local saved = Mock.data["CleanRobot_v1"].u_501
click("BuyPower")
Mock.Wait(0.5)
click("Daily")
Mock.Wait(0.2)
click("Goals")
Mock.Wait(0.2)
click("Goalcleaned")
Mock.Wait(0.5)
click("Store")
Mock.Wait(0.2)
click("Trails")
Mock.Wait(0.2)
click("TrailSoap")
Mock.Wait(0.5)
click("Settings")
Mock.Wait(0.2)
click("music1")
click("Shake")
Mock.Wait(0.5)
check(text("Shake") == "OFF", "shake is off")
click("Settings")
Mock.Wait(0.3)

-- step on a pad: the setup panel opens
local function pad(id: number)
	local row = math.ceil(id / 2)
	return V3.new(if id % 2 == 1 then -L.PadX else L.PadX, 3.4, L.PadZ[row])
end
Mock.Put(player, pad(3))
Mock.Wait(0.6)
check(visible(find("Setup")), "the party panel opens on the pad")
follow()
pic("setup")
click("Players2")
click("Difficulty3")
Mock.Wait(0.2)
check(said("Win 3 times to unlock NIGHTMARE"), "locked difficulty is explained")
click("Difficulty2")
click("Friends")
Mock.Wait(0.1)
check(string.find(text("Friends"), "✓", 1, true) ~= nil, "friends only is on")
click("Create")
Mock.Wait(0.6)
check(not visible(find("Setup")) and visible(find("PartyBar")), "the party bar replaces the panel")
pic("party")
click("LeaveParty")
Mock.Wait(0.8)
check(not visible(find("PartyBar")), "left the party")
-- solo from the menu
click("Play")
Mock.Wait(0.3)
check(visible(find("Solo")), "the list of parties has START NOW")
click("Solo")
local t0 = Mock.now
Mock.Until(function()
	return #Mock.teleports > 0
end, 15, 0.05)
print(string.format("  solo start: %.1f s from the click to the teleport", Mock.now - t0))
check(#Mock.teleports == 1, "solo teleport")
check(select(2, find("LoadingScreen")) == 1, "the travel screen is shown")
Mock.Wait(2)
local after = Mock.data["CleanRobot_v1"].u_501
local _ = saved
check(after.workshop.Power == 5, "the workshop upgrade was bought, level " .. tostring(after.workshop.Power))
check(after.goals and after.goals.cleaned == 1, "the goal was claimed")
check(after.trail == "Soap", "the trail is worn: " .. tostring(after.trail))
_ = pads
finishTest()
