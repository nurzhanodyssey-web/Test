-- The lobby: a ruined future city square with 4 portals (for teams of 1, 2, 3 and 4 players)
-- and the workshop where gears are spent. Stepping on a portal pad joins its team;
-- when the countdown ends the team is teleported to its own new world.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TeleportService = game:GetService("TeleportService")
local Workspace = game:GetService("Workspace")

local Config = require(ReplicatedStorage.Shared.Config)
local DataService = require(script.Parent.DataService)
local Ruins = require(script.Parent.Ruins)

local Remotes = ReplicatedStorage:WaitForChild("Remotes")

local LobbyServer = {}

local PORTAL_COLORS = {
	Color3.fromRGB(90, 255, 140),
	Color3.fromRGB(80, 180, 255),
	Color3.fromRGB(190, 110, 255),
	Color3.fromRGB(255, 150, 50),
}
local PAD_RADIUS = 8

local function part(props): Part
	local p = Instance.new("Part")
	p.Anchored = true
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	for k, v in props do
		p[k] = v
	end
	return p
end

local function billboard(adornee: BasePart, offsetY: number, lines: { { string } })
	local bb = Instance.new("BillboardGui")
	bb.Size = UDim2.fromOffset(260, 40 * #lines)
	bb.StudsOffset = Vector3.new(0, offsetY, 0)
	bb.AlwaysOnTop = false
	bb.MaxDistance = 160
	bb.Adornee = adornee
	local labels = {}
	for i, l in lines do
		local t = Instance.new("TextLabel")
		t.Name = l[1]
		t.BackgroundTransparency = 1
		t.Size = UDim2.new(1, 0, 1 / #lines, 0)
		t.Position = UDim2.new(0, 0, (i - 1) / #lines, 0)
		t.Font = Enum.Font.FredokaOne
		t.TextScaled = true
		t.TextColor3 = Color3.new(1, 1, 1)
		t.TextStrokeTransparency = 0
		t.Text = l[2]
		t.Parent = bb
		labels[l[1]] = t
	end
	bb.Parent = adornee
	return labels
end

local function buildPortal(index: number, cf: CFrame, parent: Instance)
	local model = Instance.new("Model")
	model.Name = "Portal" .. index
	local color = PORTAL_COLORS[index]
	local stone = Color3.fromRGB(70, 72, 80)
	for _, s in { -1, 1 } do
		part({
			Name = "Pillar",
			Size = Vector3.new(3, 22, 3),
			CFrame = cf * CFrame.new(7.5 * s, 11, 0),
			Color = stone,
			Material = Enum.Material.Slate,
			Parent = model,
		})
		part({
			Name = "Glow",
			Size = Vector3.new(0.6, 20, 0.6),
			CFrame = cf * CFrame.new(6 * s, 11, 0),
			Color = color,
			Material = Enum.Material.Neon,
			Parent = model,
		})
	end
	local top = part({
		Name = "Top",
		Size = Vector3.new(18, 3, 3.4),
		CFrame = cf * CFrame.new(0, 23.5, 0),
		Color = stone,
		Material = Enum.Material.Slate,
		Parent = model,
	})
	local field = part({
		Name = "Field",
		Size = Vector3.new(12, 20, 0.4),
		CFrame = cf * CFrame.new(0, 11, 0),
		Color = color,
		Material = Enum.Material.ForceField,
		Transparency = 0.1,
		CanCollide = false,
		Parent = model,
	})
	local swirl = Instance.new("ParticleEmitter")
	swirl.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	swirl.Color = ColorSequence.new(color)
	swirl.Rate = 25
	swirl.Lifetime = NumberRange.new(1, 2)
	swirl.Speed = NumberRange.new(1, 3)
	swirl.Size = NumberSequence.new(0.6, 0)
	swirl.Parent = field
	local light = Instance.new("PointLight")
	light.Color = color
	light.Range = 20
	light.Brightness = 2
	light.Parent = field

	local pad = part({
		Name = "Pad",
		Shape = Enum.PartType.Cylinder,
		Size = Vector3.new(0.6, PAD_RADIUS * 2, PAD_RADIUS * 2),
		CFrame = cf * CFrame.new(0, 0.3, 10) * CFrame.Angles(0, 0, math.rad(90)),
		Color = color,
		Material = Enum.Material.Neon,
		Transparency = 0.45,
		CanCollide = false,
		Parent = model,
	})
	local title = if index == 1 then "SOLO" else string.format("TEAM OF %d", index)
	local labels = billboard(top, 5, { { "Title", title }, { "Status", "Step on the circle" } })
	labels.Title.TextColor3 = color
	model.Parent = parent
	return { index = index, pad = pad, labels = labels, field = field }
end

local function buildWorkshop(cf: CFrame, parent: Instance)
	local model = Instance.new("Model")
	model.Name = "Workshop"
	local wood = Color3.fromRGB(110, 80, 55)
	part({ Name = "Floor", Size = Vector3.new(20, 1, 14), CFrame = cf * CFrame.new(0, 0.5, 0), Color = Color3.fromRGB(70, 70, 75), Material = Enum.Material.DiamondPlate, Parent = model })
	for _, x in { -9, 9 } do
		for _, z in { -6, 6 } do
			part({ Name = "Post", Size = Vector3.new(1, 12, 1), CFrame = cf * CFrame.new(x, 6.5, z), Color = Color3.fromRGB(255, 190, 40), Material = Enum.Material.Metal, Parent = model })
		end
	end
	part({ Name = "Roof", Size = Vector3.new(22, 1, 16), CFrame = cf * CFrame.new(0, 12.8, 0) * CFrame.Angles(math.rad(8), 0, 0), Color = Color3.fromRGB(140, 60, 45), Material = Enum.Material.CorrodedMetal, Parent = model })
	local counter = part({ Name = "Counter", Size = Vector3.new(14, 4, 3), CFrame = cf * CFrame.new(0, 3, 3), Color = wood, Material = Enum.Material.WoodPlanks, Parent = model })
	local gear = part({
		Name = "Gear",
		Shape = Enum.PartType.Cylinder,
		Size = Vector3.new(1, 8, 8),
		CFrame = cf * CFrame.new(0, 9, -5) * CFrame.Angles(0, math.rad(90), 0),
		Color = Color3.fromRGB(255, 190, 40),
		Material = Enum.Material.Metal,
		Parent = model,
	})
	for i = 0, 7 do
		local a = i / 8 * math.pi * 2
		part({
			Name = "Tooth",
			Size = Vector3.new(1.6, 1.6, 1),
			CFrame = gear.CFrame * CFrame.Angles(a, 0, 0) * CFrame.new(0, 4.4, 0) * CFrame.Angles(0, math.rad(90), 0),
			Color = Color3.fromRGB(255, 190, 40),
			Material = Enum.Material.Metal,
			Parent = model,
		})
	end
	billboard(gear, 6, { { "Title", "WORKSHOP" }, { "Sub", "Spend gears on upgrades" } })
	local prompt = Instance.new("ProximityPrompt")
	prompt.ActionText = "Open workshop"
	prompt.ObjectText = "Workshop"
	prompt.HoldDuration = 0
	prompt.MaxActivationDistance = 14
	prompt.RequiresLineOfSight = false
	prompt.Parent = counter
	model.Parent = parent
	return prompt
end

-- The giant asleep in the distance: a teaser for what is waiting in the world.
local function buildTeaser(parent: Instance)
	local m = Instance.new("Model")
	m.Name = "SleepingGiant"
	local dusty = Color3.fromRGB(120, 105, 85)
	local base = CFrame.new(-40, 0, -210) * CFrame.Angles(0, math.rad(25), 0)
	part({ Name = "Torso", Size = Vector3.new(34, 18, 34), CFrame = base * CFrame.new(0, 9, 0), Color = dusty, Material = Enum.Material.Metal, Parent = m })
	part({ Name = "Head", Size = Vector3.new(24, 18, 20), CFrame = base * CFrame.new(0, 10, -30) * CFrame.Angles(0, 0, math.rad(15)), Color = dusty, Material = Enum.Material.Metal, Parent = m })
	for _, s in { -1, 1 } do
		part({ Name = "Leg", Size = Vector3.new(10, 10, 40), CFrame = base * CFrame.new(9 * s, 5, 36), Color = dusty, Material = Enum.Material.Metal, Parent = m })
		part({ Name = "Arm", Size = Vector3.new(9, 9, 30), CFrame = base * CFrame.new(24 * s, 4.5, 2) * CFrame.Angles(0, math.rad(12 * s), 0), Color = dusty, Material = Enum.Material.Metal, Parent = m })
	end
	part({ Name = "Eye", Size = Vector3.new(5, 3, 0.8), CFrame = base * CFrame.new(-6, 12, -40.4), Color = Color3.fromRGB(40, 40, 50), Material = Enum.Material.Neon, Parent = m })
	part({ Name = "Eye", Size = Vector3.new(5, 3, 0.8), CFrame = base * CFrame.new(6, 12, -40.4), Color = Color3.fromRGB(40, 40, 50), Material = Enum.Material.Neon, Parent = m })
	m.Parent = parent
end

function LobbyServer.Start()
	-- ground and light: dusty sunset over the ruins
	local ground = Workspace:FindFirstChild("Ground")
	if ground then
		ground.Color = Color3.fromRGB(85, 80, 74)
		ground.Material = Enum.Material.Asphalt
	end
	local Lighting = game:GetService("Lighting")
	Lighting.ClockTime = 17.6
	local atmo = Instance.new("Atmosphere")
	atmo.Density = 0.35
	atmo.Haze = 2
	atmo.Color = Color3.fromRGB(230, 190, 150)
	atmo.Decay = Color3.fromRGB(120, 90, 70)
	atmo.Parent = Lighting

	local lobby = Instance.new("Folder")
	lobby.Name = "Lobby"
	lobby.Parent = Workspace

	-- plaza
	part({
		Name = "Plaza",
		Shape = Enum.PartType.Cylinder,
		Size = Vector3.new(0.4, 120, 120),
		CFrame = CFrame.new(0, 0.2, 50) * CFrame.Angles(0, 0, math.rad(90)),
		Color = Color3.fromRGB(110, 108, 104),
		Material = Enum.Material.Cobblestone,
		Parent = lobby,
	})

	-- 4 portals on an arc, facing the spawn
	local center = Vector3.new(0, 0, 66)
	local portals = {}
	local avoid = { Vector3.new(0, 0, 70), Vector3.new(44, 0, 76) }
	for i, deg in { -54, -18, 18, 54 } do
		local a = math.rad(deg)
		local pos = center + Vector3.new(math.sin(a) * 40, 0, -math.cos(a) * 40)
		local cf = CFrame.lookAt(pos, Vector3.new(center.X, 0, center.Z)) * CFrame.Angles(0, math.pi, 0)
		portals[i] = buildPortal(i, cf, lobby)
		table.insert(avoid, pos)
	end
	local workshopPrompt = buildWorkshop(CFrame.new(44, 0, 76) * CFrame.Angles(0, math.rad(-90), 0), lobby)
	buildTeaser(lobby)
	Ruins.Build(Workspace, { center = Vector3.new(0, 0, 50), inner = 75, outer = 230, count = 30, seed = 3, avoid = avoid })

	------------------------------------------------------------------------
	-- Players and the workshop
	------------------------------------------------------------------------
	local function sendState(player: Player)
		local data = DataService.Get(player)
		if not data then
			return
		end
		Remotes.StateUpdate:FireClient(player, {
			gears = data.gears,
			wins = data.wins,
			runs = data.runs,
			workshop = data.workshop,
		})
		local ls = player:FindFirstChild("leaderstats")
		if ls then
			ls.Gears.Value = data.gears
			ls.Wins.Value = data.wins
		end
		local hum = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
		if hum then
			hum.WalkSpeed = 16 + 2 * (data.workshop.Run or 0)
		end
	end

	local function onPlayerAdded(player: Player)
		DataService.Load(player)
		local ls = Instance.new("Folder")
		ls.Name = "leaderstats"
		for _, name in { "Gears", "Wins" } do
			local v = Instance.new("IntValue")
			v.Name = name
			v.Parent = ls
		end
		ls.Parent = player
		player.CharacterAdded:Connect(function(c)
			c:WaitForChild("Humanoid", 10)
			sendState(player)
		end)
		sendState(player)
		Remotes.Notify:FireClient(player, "Step into a portal to start a new world with your team!", "info")
	end
	Players.PlayerAdded:Connect(onPlayerAdded)
	for _, p in Players:GetPlayers() do
		task.spawn(onPlayerAdded, p)
	end
	Players.PlayerRemoving:Connect(function(player)
		DataService.Release(player)
	end)
	DataService.StartAutosave(Config.AutosaveSeconds)

	workshopPrompt.Triggered:Connect(function(player)
		Remotes.OpenWorkshop:FireClient(player)
	end)

	Remotes.BuyWorkshop.OnServerEvent:Connect(function(player: Player, id: any)
		local data = DataService.Get(player)
		local def = type(id) == "string" and Config.GetWorkshop(id)
		if not data or not def then
			return
		end
		local level = data.workshop[def.id] or 0
		local cost = def.cost[level + 1]
		if not cost then
			return
		end
		if data.gears < cost then
			Remotes.Notify:FireClient(player, "Not enough gears! Win worlds to earn more.", "bad")
			return
		end
		data.gears -= cost
		data.workshop[def.id] = level + 1
		sendState(player)
		task.spawn(DataService.Save, player)
		Remotes.Notify:FireClient(player, string.format("%s level %d!", def.name, level + 1), "good")
	end)

	------------------------------------------------------------------------
	-- Portals: queue -> countdown -> reserved server -> teleport
	------------------------------------------------------------------------
	local busy: { [Player]: boolean } = {} -- players being teleported
	local timers = {} -- [portal index] = os.clock() when it launches
	local fullWarned: { [Player]: number } = {}
	Players.PlayerRemoving:Connect(function(player)
		busy[player] = nil
		fullWarned[player] = nil
	end)

	local function playersOn(portal)
		local list = {}
		local padPos = portal.pad.Position
		for _, player in Players:GetPlayers() do
			local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
			local hum = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
			if root and hum and hum.Health > 0 and not busy[player] then
				local flat = Vector3.new(root.Position.X - padPos.X, 0, root.Position.Z - padPos.Z).Magnitude
				if flat <= PAD_RADIUS and root.Position.Y < padPos.Y + 8 then
					table.insert(list, player)
				end
			end
		end
		return list
	end

	local function launch(portal, team: { Player })
		for _, p in team do
			busy[p] = true
			Remotes.Notify:FireClient(p, "Creating your world...", "big")
		end
		task.spawn(function()
			local ok, err = pcall(function()
				local code = TeleportService:ReserveServer(game.PlaceId)
				local options = Instance.new("TeleportOptions")
				options.ReservedServerAccessCode = code
				options:SetTeleportData({ team = #team })
				TeleportService:TeleportAsync(game.PlaceId, team, options)
			end)
			if not ok then
				warn("[Lobby] teleport failed:", err)
				for _, p in team do
					busy[p] = nil
					if p.Parent then
						Remotes.Notify:FireClient(p, "Could not create a world (teleports only work in the published game). Try again!", "bad")
					end
				end
			else
				-- if a teleport stalls, let them try again after a while
				task.delay(30, function()
					for _, p in team do
						busy[p] = nil
					end
				end)
			end
		end)
	end

	TeleportService.TeleportInitFailed:Connect(function(player, _result, message)
		busy[player] = nil
		Remotes.Notify:FireClient(player, "Teleport failed: " .. tostring(message), "bad")
	end)

	task.spawn(function()
		while true do
			task.wait(0.25)
			for i, portal in portals do
				local on = playersOn(portal)
				local cap = portal.index
				local team = {}
				for k = 1, math.min(cap, #on) do
					team[k] = on[k]
				end
				if #team == 0 then
					timers[i] = nil
					portal.labels.Status.Text = "Step on the circle"
				else
					local now = os.clock()
					local wait = if #team >= cap then Config.PortalFullSeconds else Config.PortalWaitSeconds
					if not timers[i] or timers[i] - now > wait then
						timers[i] = now + wait
					end
					local left = math.max(0, math.ceil(timers[i] - now))
					portal.labels.Status.Text = string.format("%d/%d players · starts in %d", #team, cap, left)
					if now >= timers[i] then
						timers[i] = nil
						portal.labels.Status.Text = "Teleporting..."
						launch(portal, team)
					end
				end
				if #on > cap then
					for k = cap + 1, #on do
						local p = on[k]
						if os.clock() - (fullWarned[p] or 0) > 4 then
							fullWarned[p] = os.clock()
							Remotes.Notify:FireClient(p, "This portal is full! Try another one.", "bad")
						end
					end
				end
			end
		end
	end)
end

return LobbyServer
