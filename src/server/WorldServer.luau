--!nonstrict
-- One world = one team. The run, phase by phase:
--   Gather  wait for the team          Intro   the monster climbs out behind them
--   Chase   run to the safe zone       Arrive  the gate closes, meet the giant
--   Clean   8 zones: scrub, sell the dust, repair      Awaken  the giant stands up
--   Prep    buy giant upgrades, climb in               Boss    the team drives the giant and fights
--   Victory / Defeat, then back to the lobby
-- World state is published as attributes of ReplicatedStorage; personal state goes through remotes.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local TweenService = game:GetService("TweenService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Config = require(Shared.Config)
local GiantDef = require(Shared.GiantDef)
local Monsters = require(Shared.Monsters)
local Net = require(Shared.Net)
local L = require(Shared.WorldLayout)

local Cosmetics = require(script.Parent.Cosmetics)
local DataService = require(script.Parent.DataService)
local HandTool = require(script.Parent.HandTool)
local Lifts = require(script.Parent.Lifts)
local Meta = require(script.Parent.Meta)
local Store = require(script.Parent.Store)
local Tags = require(script.Parent.Tags)
local Teleports = require(script.Parent.Teleports)
local WorldBuilder = require(script.Parent.WorldBuilder)

local WorldServer = {}

local V = Vector3.new
local AMBER = Color3.fromRGB(255, 180, 92)
local TICK = 0.1

function WorldServer.Start()
	local remote = {}
	for _, n in Net.Names do
		remote[n] = Net.Get(n)
	end

	local world = WorldBuilder.Build(1)
	local giant = world.giant
	local hunter = nil -- the monster: built when the difficulty is known

	------------------------------------------------------------------------
	-- Shared state
	------------------------------------------------------------------------
	local phase = "Gather"
	local currentZone = 1
	local zoneState = "locked" -- locked | dirty | repair | done
	local zonesDone = 0
	local difficulty = 1
	local tier = Config.Difficulty(1)
	local dirtMult, coinMult = 1, 1 -- how much tougher / richer the dirt is than the map builder made it
	local boostEnd = 0 -- os.clock() when the team coin boost ends
	local frozen = false
	local lift, oldLift = nil, nil -- of the zone being cleaned; of the zone before, while it sinks away
	local runs: { [Player]: any } = {}
	local ready: { [Player]: boolean } = {}
	local giantLevels = {}
	local startedAt = os.clock()
	local boss = nil
	local trailer = false -- the owner came to film the game: no run, see Trailer.luau

	local function now(): number
		return Workspace:GetServerTimeNow()
	end
	local function setState(name: string, value: any)
		ReplicatedStorage:SetAttribute(name, value)
	end
	local function setPhase(name: string, seconds: number?)
		phase = name
		setState("PhaseEnd", if seconds then now() + seconds else 0)
		setState("Phase", name)
	end
	local function notify(player: Player, text: string, kind: string?)
		remote.Notify:FireClient(player, text, kind or "info")
	end
	local function notifyAll(text: string, kind: string?)
		remote.Notify:FireAllClients(text, kind or "info")
	end
	local function effectAll(name: string, data: any?)
		remote.Effect:FireAllClients(name, data)
	end

	setState("Phase", "Gather")
	setState("PhaseEnd", 0)
	setState("Zone", 1)
	setState("ZoneState", "locked")
	setState("ZoneProgress", 0)
	setState("ZonesDone", 0)
	setState("TeamNeed", 1)
	setState("TeamHave", 0)
	setState("BossHP", 0)
	setState("BossMaxHP", 1)
	setState("GiantHP", 0)
	setState("GiantMaxHP", Config.Boss.giantMaxHP)
	setState("GiantShield", 0)
	setState("GX", 0) -- where the giant is, while the team drives it
	setState("GZ", 0)
	setState("GYaw", 0)
	setState("GBlock", false)
	setState("GCharge", 0)
	setState("Difficulty", 1)
	setState("BoostEnd", 0)
	for _, u in Config.GiantUpgrades do
		giantLevels[u.id] = 0
		setState("G_" .. u.id, 0)
	end

	------------------------------------------------------------------------
	-- Zones and dirt
	------------------------------------------------------------------------
	local zones = {}
	local patchesOnPart = {}
	for i, list in giant.patches do
		local z = { left = #list, count = #list, total = 0, remaining = 0 }
		for _, p in list do
			z.total += p:GetAttribute("MaxHP")
			local k = p:GetAttribute("PartIndex")
			patchesOnPart[k] = (patchesOnPart[k] or 0) + 1
		end
		z.remaining = z.total
		zones[i] = z
	end

	local function tween(inst: Instance, seconds: number, props)
		TweenService:Create(inst, TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), props):Play()
	end

	-- dusty -> clean look of one robot part
	local function cleanPart(part: BasePart)
		if part:GetAttribute("Clean") then
			return
		end
		part:SetAttribute("Clean", true)
		local tone = GiantDef.Tones[part:GetAttribute("Tone")]
		if not tone then
			return
		end
		if tone.cleanMaterial then
			part.Material = tone.cleanMaterial
		end
		tween(part, 1.2, { Color = tone.clean })
	end

	-- Makes the dirt tougher / richer for the real team size and the difficulty.
	local function rescale(teamSize: number)
		local team = Config.TeamMult(math.max(1, teamSize))
		local k = team * tier.dirt / dirtMult
		local coins = team * tier.coins / coinMult
		dirtMult, coinMult = team * tier.dirt, team * tier.coins
		if math.abs(k - 1) < 1e-6 and math.abs(coins - 1) < 1e-6 then
			return
		end
		for i, list in giant.patches do
			for _, p in list do
				if p.Parent then
					p:SetAttribute("MaxHP", p:GetAttribute("MaxHP") * k)
					p:SetAttribute("HP", p:GetAttribute("HP") * k)
					p:SetAttribute("Value", p:GetAttribute("Value") * coins)
				end
			end
			zones[i].total *= k
			zones[i].remaining *= k
		end
	end

	------------------------------------------------------------------------
	-- Players
	------------------------------------------------------------------------
	local function rootOf(player: Player): BasePart?
		local c = player.Character
		local hum = c and c:FindFirstChildOfClass("Humanoid")
		local root = c and c:FindFirstChild("HumanoidRootPart")
		if hum and root and hum.Health > 0 then
			return root
		end
		return nil
	end
	local function workshopOf(player: Player)
		local data = DataService.Get(player)
		return if data then data.workshop else {}
	end
	local function statsOf(player: Player)
		local run = runs[player]
		run.boosted = os.clock() < boostEnd
		return Config.Stats(run, workshopOf(player), Store.Perks(player))
	end
	local function applySpeed(player: Player)
		local c = player.Character
		local hum = c and c:FindFirstChildOfClass("Humanoid")
		if hum and runs[player] then
			local rush = if phase == "Chase" then Config.Chase.runBoost else 1
			hum.WalkSpeed = if frozen then 0 else statsOf(player).walkSpeed * rush
			hum.JumpHeight = if frozen then 0 else 7.2
			hum.JumpPower = if frozen then 0 else 50
		end
	end
	local function freeze(value: boolean)
		frozen = value
		for player in runs do
			applySpeed(player)
		end
	end

	local function sendRun(player: Player)
		local run = runs[player]
		if not run then
			return
		end
		local stats = statsOf(player)
		remote.RunUpdate:FireClient(player, {
			coins = run.coins,
			dust = run.dust,
			worth = run.worth,
			equipped = run.equipped,
			owned = run.owned,
			upgrades = run.upgrades,
			stats = stats,
			giant = giantLevels,
		})
		player:SetAttribute("Drones", stats.drones)
		player:SetAttribute("Tool", run.equipped)
		Tags.SetStat(player, "Coins", run.coins)
	end
	local lastProfile: { [Player]: number } = {}
	local function sendProfile(player: Player, force: boolean?)
		if not force and os.clock() - (lastProfile[player] or 0) < 1 then
			return
		end
		lastProfile[player] = os.clock()
		remote.Profile:FireClient(player, DataService.Public(player))
	end
	local function addXP(player: Player, amount: number)
		local run = runs[player]
		if not run then
			return
		end
		amount *= tier.xp
		run.xp += amount
		local gained = DataService.AddXP(player, amount)
		if gained > 0 then
			local level = DataService.Level(player)
			Tags.Update(player, level)
			notify(player, string.format("LEVEL UP!  Lv %d  ·  +%d gears", level, gained * Config.GearsPerLevel), "level")
			sendProfile(player, true)
		else
			sendProfile(player)
		end
	end
	local function addCoins(player: Player, amount: number)
		local run = runs[player]
		if run then
			run.coins += amount
			run.earned += amount
		end
	end

	local function newRun(player: Player)
		local ws = workshopOf(player)
		local first = math.clamp(1 + (ws.StartTool or 0), 1, #Config.Tools)
		local owned = {}
		for i = 1, first do
			owned[Config.Tools[i].id] = true
		end
		return {
			coins = 0,
			dust = 0, -- in the tank
			worth = 0, -- what it brings
			equipped = Config.Tools[first].id,
			owned = owned,
			upgrades = {},
			combo = 0,
			lastCombo = 0,
			lastScrub = 0,
			lastHint = 0,
			lastSpray = 0,
			earned = 0,
			cleaned = 0,
			bossDamage = 0,
			xp = 0,
			startLevel = DataService.Level(player),
		}
	end

	-- Empties the tank for coins. share = the part of the price the player gets.
	local function sell(player: Player, share: number)
		local run = runs[player]
		if not run or run.worth <= 0 then
			return
		end
		local coins = run.worth * share
		run.dust, run.worth = 0, 0
		addCoins(player, coins)
		remote.Effect:FireClient(player, "Sold", { coins = coins, share = share })
		sendRun(player)
	end

	-- The seats in the giant's head. The characters wait under the ground, the camera is in the head.
	local pilots: { [Player]: any } = {}
	local function board(player: Player)
		local c = player.Character
		local hum = c and c:FindFirstChildOfClass("Humanoid")
		local root = c and c:FindFirstChild("HumanoidRootPart")
		if not runs[player] or not hum or not root or hum.Health <= 0 or (pilots[player] and pilots[player].character == c) then
			return
		end
		pilots[player] = { x = 0, z = 0, block = false, blockAt = 0, punchAt = 0, character = c }
		c:PivotTo(CFrame.new((player.UserId % 7) * 8 - 24, -40, 0))
		root.Anchored = true
		player:SetAttribute("Cockpit", true)
	end
	local function unboard(player: Player, place: number)
		if not pilots[player] then
			return
		end
		pilots[player] = nil
		player:SetAttribute("Cockpit", nil)
		local c = player.Character
		local root = c and c:FindFirstChild("HumanoidRootPart")
		if root then
			c:PivotTo(CFrame.new(L.PlazaSpawn + V((place - 2.5) * 6, 4, 8)))
			root.Anchored = false
		end
	end

	local products = {} -- Robux items that work inside a world, see "Robux items" below

	local function onCharacter(player: Player, character: Model)
		Tags.OnCharacter(player, character, DataService.Level(player))
		local run = runs[player]
		if run then
			HandTool.Give(character, run.equipped)
		end
		Cosmetics.Refresh(player)
		applySpeed(player)
		if phase == "Boss" then
			task.delay(0.5, board, player)
		end
	end

	-- spawnNow: the player joined while the map was being built, when automatic spawning was off
	local function onPlayerAdded(player: Player, spawnNow: boolean?)
		DataService.Load(player)
		if player.Parent ~= Players then
			return
		end
		runs[player] = newRun(player)
		Store.Load(player)
		Tags.Setup(player, DataService.Level(player), { { "Coins", 0 } })
		player.CharacterAdded:Connect(function(c)
			onCharacter(player, c)
		end)
		if player.Character then
			task.spawn(onCharacter, player, player.Character)
		elseif spawnNow then
			player:LoadCharacter()
		end
		sendRun(player)
		sendProfile(player, true)
		setState("TeamHave", #Players:GetPlayers())
	end

	Players.PlayerRemoving:Connect(function(player: Player)
		local present = 0 -- the others (the one who leaves may still be in the list or not)
		for _, p in Players:GetPlayers() do
			present += if p ~= player then 1 else 0
		end
		if phase == "Clean" and present >= 1 then
			rescale(present) -- the rest of the team must not suffer
		end
		runs[player] = nil
		pilots[player] = nil
		ready[player] = nil
		lastProfile[player] = nil
		setState("TeamHave", present)
		DataService.Release(player)
	end)
	Store.Start({
		onPerks = function(player: Player)
			Tags.Update(player, DataService.Level(player))
			Cosmetics.Refresh(player)
			if runs[player] then
				sendRun(player)
			end
		end,
		onProfile = function(player: Player)
			sendProfile(player, true)
		end,
		use = products,
	})
	Meta.Start(applySpeed)

	local early = Players:GetPlayers()
	Players.RespawnTime = 3
	Players.CharacterAutoLoads = true
	Players.PlayerAdded:Connect(function(player: Player)
		onPlayerAdded(player)
	end)
	for _, p in early do
		task.spawn(onPlayerAdded, p, true)
	end
	DataService.StartAutosave(Config.AutosaveSeconds)

	remote.Ready.OnServerEvent:Connect(function(player: Player)
		ready[player] = true
		sendRun(player)
		sendProfile(player, true)
	end)

	------------------------------------------------------------------------
	-- Scrubbing
	------------------------------------------------------------------------
	local onZoneClean -- set by the cleaning phase

	local cleanedOne
	function cleanedOne(player: Player?, patch: BasePart)
		local zone = patch:GetAttribute("Zone")
		local k = patch:GetAttribute("PartIndex")
		effectAll("Cleaned", { pos = patch.Position, normal = patch.CFrame.RightVector, color = patch.Color, zone = zone })
		giant.reveal(patch)
		patch:Destroy()
		patchesOnPart[k] = (patchesOnPart[k] or 1) - 1
		if patchesOnPart[k] <= 0 and giant.partsByIndex[k] then
			cleanPart(giant.partsByIndex[k])
		end
		local z = zones[zone]
		z.left -= 1
		if player and runs[player] then
			runs[player].cleaned += 1
			local data = DataService.Get(player)
			if data then
				data.cleaned += 1
			end
			addXP(player, Config.XPPerPatch * zone)
		end
		if z.left > 0 and z.left <= z.count * Config.Tank.autoFinish and not z.finishing then
			-- the last crumbs come off by themselves
			z.finishing = true
			for i, p in giant.patches[zone] do
				if p.Parent then
					task.delay(0.15 + i * 0.004, function()
						if p.Parent then
							cleanedOne(nil, p)
						end
					end)
				end
			end
		end
		if z.left <= 0 then
			z.remaining = 0
			if onZoneClean then
				onZoneClean(zone)
			end
		end
	end

	-- Returns the damage dealt and whether the patch is gone now.
	local function damagePatch(player: Player?, patch: BasePart, damage: number): (number, boolean)
		local hp = patch:GetAttribute("HP") or 0
		if hp <= 0 or not patch.Parent then
			return 0, false
		end
		local maxHP = patch:GetAttribute("MaxHP")
		local dealt = math.min(hp, damage)
		hp -= dealt
		local z = zones[patch:GetAttribute("Zone")]
		z.remaining = math.max(0, z.remaining - dealt)
		if hp <= maxHP * 1e-4 then
			patch:SetAttribute("HP", 0)
			cleanedOne(player, patch)
			return dealt, true
		end
		patch:SetAttribute("HP", hp)
		local share = hp / maxHP
		for _, b in patch:GetChildren() do
			if share <= (b:GetAttribute("At") or 0) then
				b:Destroy()
			end
		end
		return dealt, false
	end

	local function hint(player: Player, run, text: string)
		if os.clock() - run.lastHint > 2.5 then
			run.lastHint = os.clock()
			notify(player, text, "bad")
		end
	end

	local function spray(player: Player, run, pos: Vector3, fx: string)
		if os.clock() - run.lastSpray < 0.25 then
			return
		end
		run.lastSpray = os.clock()
		for _, other in Players:GetPlayers() do
			if other ~= player then
				remote.Effect:FireClient(other, "Spray", { player = player, pos = pos, fx = fx })
			end
		end
	end

	local function scrubPatch(player: Player, run, stats, target: BasePart)
		local zone = target:GetAttribute("Zone")
		if zoneState ~= "dirty" then
			return -- between zones: a repair is going on
		elseif zone ~= currentZone then
			hint(player, run, "Clean the " .. Config.Zones[currentZone].name .. " first!")
			return
		end
		local root = rootOf(player)
		if not root then
			return
		end
		if (root.Position - target.Position).Magnitude > stats.range + 5 then
			hint(player, run, "Too far! Come closer or ride the lift.")
			return
		end
		local t = os.clock()
		local at = target.Position -- the patch may be gone after the hit
		run.lastScrub = t
		run.combo = if t - run.lastCombo <= Config.ComboWindow + stats.cooldown then math.min(run.combo + 1, Config.ComboMax) else 1
		run.lastCombo = t
		local crit = math.random() < stats.crit
		local damage = stats.power * (if crit then Config.CritMult else 1)
		if run.dust >= stats.tank - 0.01 then
			hint(player, run, "The tank is FULL!  Sell the dust at the station")
			return
		end
		local list = { { target, damage } }
		if stats.splash > 0 then
			local near = {}
			for _, p in giant.patches[zone] do
				if p ~= target and p.Parent then
					local d = (p.Position - target.Position).Magnitude
					if d < 11 then
						table.insert(near, { p, d })
					end
				end
			end
			table.sort(near, function(a, b)
				return a[2] < b[2]
			end)
			for i = 1, math.min(stats.splash, #near) do
				table.insert(list, { near[i][1], damage * 0.5 })
			end
		end
		local comboMult = 1 + stats.combo * run.combo / Config.ComboMax
		local hits, earned, dust = {}, 0, 0
		for _, item in list do
			local patch = item[1]
			local max = patch:GetAttribute("MaxHP")
			local value = patch:GetAttribute("Value") / max
			local pos = patch.Position
			local dealt, gone = damagePatch(player, patch, item[2])
			if dealt > 0 then
				local coins = dealt * value * stats.coinMult * comboMult
				if gone then
					coins += value * max * stats.coinMult * Config.Tank.plateBonus
				end
				earned += coins
				dust += dealt / max * Config.Tank.perPlate
				table.insert(hits, { p = pos, d = dealt, c = gone })
			end
		end
		run.dust = math.min(stats.tank, run.dust + dust)
		run.worth += earned
		remote.Hit:FireClient(player, { hits = hits, crit = crit, coins = earned, total = run.coins, combo = run.combo, dust = run.dust, worth = run.worth, got = dust })
		spray(player, run, at, Config.GetTool(run.equipped).fx)
	end

	local function hitBoss(player: Player, amount: number, by: string)
		local run = runs[player]
		if not boss or boss.hp <= 0 or not run then
			return
		end
		local stats = statsOf(player)
		local crit = by ~= "Drones" and math.random() < stats.crit
		local damage = amount * (if crit then 2 else 1) * (if os.clock() < boss.stun then Config.Boss.stunDamage else 1)
		boss.hp = math.max(0, boss.hp - damage)
		run.bossDamage += damage
		addCoins(player, damage * Config.Boss.coinShare * stats.coinMult)
		effectAll("BossHit", { damage = damage, by = by, crit = crit, player = player })
		remote.Hit:FireClient(player, { spot = true, total = run.coins })
	end
	remote.Sell.OnServerEvent:Connect(function(player: Player)
		if phase == "Clean" then
			sell(player, Config.Tank.dropShare)
		end
	end)
	-- whoever stands at the station sells
	task.spawn(function()
		while true do
			task.wait(0.2)
			local l = lift
			if phase == "Clean" and l and not l.removed then
				for player, run in runs do
					local root = run.worth > 0 and rootOf(player)
					if root then
						local d = root.Position - l.shop
						if d.Y < 9 and V(d.X, 0, d.Z).Magnitude < Config.Tank.sellRadius then
							sell(player, 1)
						end
					end
				end
			end
		end
	end)

	remote.Scrub.OnServerEvent:Connect(function(player: Player, target: any)
		if typeof(target) ~= "Instance" or not target:IsA("BasePart") then
			return
		end
		local run = runs[player]
		if not run or not rootOf(player) then
			return
		end
		local stats = statsOf(player)
		if os.clock() - run.lastScrub < stats.cooldown * 0.7 then
			return
		end
		if phase == "Clean" and target.Parent == giant.dirtFolder then
			scrubPatch(player, run, stats, target)
		end
	end)

	-- Drones: each one scrubs a patch near its owner every couple of seconds.
	local function dronePatch(root: BasePart): BasePart?
		local best = {}
		for _, p in giant.patches[currentZone] do
			if p.Parent then
				table.insert(best, { p, (p.Position - root.Position).Magnitude })
			end
		end
		if #best == 0 then
			return nil
		end
		table.sort(best, function(a, b)
			return a[2] < b[2]
		end)
		return best[math.random(1, math.min(6, #best))][1]
	end
	task.spawn(function()
		while true do
			task.wait(Config.DroneInterval)
			for player, run in runs do
				local root = rootOf(player)
				local stats = statsOf(player)
				if stats.drones > 0 and root then
					if phase == "Clean" and zoneState == "dirty" then
						local hits, earned = {}, 0
						for d = 1, stats.drones do
							local patch = dronePatch(root)
							if patch then
								local value = patch:GetAttribute("Value") / patch:GetAttribute("MaxHP")
								local pos = patch.Position
								local dealt, gone = damagePatch(player, patch, stats.dronePower)
								if dealt > 0 then
									earned += dealt * value * stats.coinMult
									table.insert(hits, { p = pos, d = dealt, c = gone, drone = d })
								end
							end
						end
						if #hits > 0 then
							addCoins(player, earned)
							remote.Hit:FireClient(player, { hits = hits, drone = true, coins = earned, total = run.coins })
						end
					elseif phase == "Boss" then
						hitBoss(player, Config.Boss.droneDamage * stats.drones, "Drones")
					end
				end
			end
		end
	end)

	------------------------------------------------------------------------
	-- Robux items: each returns false when it cannot be used now (then the player gets gears)
	------------------------------------------------------------------------
	function products.CoinBoost(player: Player): boolean
		boostEnd = math.max(boostEnd, os.clock()) + Config.Perks.boostSeconds
		setState("BoostEnd", now() + boostEnd - os.clock())
		notifyAll(player.DisplayName .. " bought x2 COINS for the whole team!", "big")
		for p in runs do
			sendRun(p)
		end
		task.delay(boostEnd - os.clock() + 0.1, function()
			for p in runs do
				sendRun(p)
			end
		end)
		return true
	end

	function products.CleanZone(player: Player): boolean
		local run = runs[player]
		if phase ~= "Clean" or zoneState ~= "dirty" or not run then
			return false
		end
		local zone = currentZone
		notifyAll(player.DisplayName .. " dropped a FOAM BOMB!", "big")
		effectAll("FoamBomb", { zone = zone })
		task.spawn(function()
			task.wait(0.8)
			local list = table.clone(giant.patches[zone])
			local each = 1.6 / math.max(1, #list)
			local waited = 0
			for _, patch in list do
				if patch.Parent and runs[player] then
					local coins = patch:GetAttribute("HP") / patch:GetAttribute("MaxHP") * patch:GetAttribute("Value") * statsOf(player).coinMult
					addCoins(player, coins)
					damagePatch(player, patch, math.huge)
				elseif patch.Parent then
					damagePatch(nil, patch, math.huge)
				end
				waited += each
				if waited > 0.05 then
					task.wait(waited)
					waited = 0
				end
			end
			if runs[player] then
				sendRun(player)
			end
		end)
		return true
	end

	function products.RepairGiant(player: Player): boolean
		if phase ~= "Boss" or not boss or boss.hp <= 0 or boss.giantHP <= 0 then
			return false
		end
		boss.giantHP = math.min(Config.Boss.giantMaxHP, boss.giantHP + Config.Boss.giantMaxHP * 0.5)
		notifyAll(player.DisplayName .. " repaired the giant!", "big")
		effectAll("GiantHeal", {})
		return true
	end

	------------------------------------------------------------------------
	-- Shop: tools and upgrades (personal), giant upgrades (shared by the team)
	------------------------------------------------------------------------
	remote.Shop.OnServerEvent:Connect(function(player: Player, action: any, id: any)
		local run = runs[player]
		if not run or type(id) ~= "string" then
			return
		end
		if action == "BuyTool" then
			local def = Config.GetTool(id)
			if not def or run.owned[id] then
				return
			end
			if run.coins < def.price then
				notify(player, "Not enough coins for the " .. def.name .. "!", "bad")
				return
			end
			run.coins -= def.price
			run.owned[id] = true
			run.equipped = id
			HandTool.Give(player.Character, id)
			notify(player, "New tool: " .. def.name .. "!", "good")
		elseif action == "Film" then
			if trailer and Config.GetTool(id) then
				HandTool.Give(player.Character, id)
			end
			return
		elseif action == "Equip" then
			if not run.owned[id] or run.equipped == id then
				return
			end
			run.equipped = id
			HandTool.Give(player.Character, id)
		elseif action == "Upgrade" then
			local def = Config.GetUpgrade(id)
			local level = def and (run.upgrades[id] or 0)
			if not def or level >= def.max then
				return
			end
			local cost = Config.UpgradeCost(def, level)
			if run.coins < cost then
				notify(player, "Not enough coins!", "bad")
				return
			end
			run.coins -= cost
			run.upgrades[id] = level + 1
		elseif action == "Giant" then
			local def = Config.GetGiantUpgrade(id)
			local level = def and giantLevels[id]
			if not def or level >= def.max then
				return
			end
			local cost = Config.UpgradeCost(def, level)
			if run.coins < cost then
				notify(player, "Not enough coins!", "bad")
				return
			end
			run.coins -= cost
			giantLevels[id] = level + 1
			setState("G_" .. id, level + 1)
			notifyAll(string.format("%s upgraded the giant: %s %d", player.DisplayName, def.name, level + 1), "good")
			for p in runs do
				if p ~= player then
					sendRun(p)
				end
			end
		else
			return
		end
		sendRun(player)
	end)

	------------------------------------------------------------------------
	-- Lift controls
	------------------------------------------------------------------------
	remote.LiftControl.OnServerEvent:Connect(function(player: Player, direction: any)
		local root = rootOf(player)
		if not lift or not root or type(direction) ~= "number" or direction ~= direction then
			return
		end
		if lift.HasRider(root) then
			lift.Move(math.clamp(direction, -1, 1))
		end
	end)
	-- Is somebody on it? Who stands under a platform that comes down is put on top of it.
	local function attend(l): boolean
		local riding = false
		for player in runs do
			local root = rootOf(player)
			if root and (l.PickUp(player.Character, root) or l.HasRider(root)) then
				riding = true
			end
		end
		return riding
	end
	task.spawn(function()
		while true do
			task.wait(0.5)
			if oldLift and oldLift.platform.Parent then
				attend(oldLift) -- sinks because its zone is done
			end
			local l = lift
			if l and not l.removed then
				if attend(l) then
					l.lastRider = os.clock()
				elseif os.clock() - l.lastRider > 7 and l.slider.TargetPosition > 0.5 then
					l.Move(-1) -- nobody on it: come down for the others
				end
			end
		end
	end)

	------------------------------------------------------------------------
	-- The monster (clients animate it from these attributes)
	------------------------------------------------------------------------
	local hx, hz = 0, L.HunterStartZ
	local function hunterAnim(name: string)
		hunter:SetAttribute("HAnimStart", now())
		hunter:SetAttribute("HAnim", name)
	end
	local function hunterAt(x: number, z: number, yaw: number?)
		hx, hz = x, z
		hunter:SetAttribute("HX", x)
		hunter:SetAttribute("HZ", z)
		if yaw then
			hunter:SetAttribute("HYaw", yaw)
		end
	end
	-- Walks in a straight line; yields until it arrives.
	local function hunterWalk(x: number, z: number, speed: number, anim: string)
		local d = math.sqrt((x - hx) ^ 2 + (z - hz) ^ 2)
		if d < 1 then
			return
		end
		hunter:SetAttribute("HYaw", math.atan2(x - hx, z - hz))
		hunterAnim(anim)
		local steps = math.max(1, math.ceil(d / speed / TICK))
		local x0, z0 = hx, hz
		for i = 1, steps do
			local k = i / steps
			hunterAt(x0 + (x - x0) * k, z0 + (z - z0) * k)
			task.wait(TICK)
		end
	end

	------------------------------------------------------------------------
	-- Phase: Gather + Intro + Chase + Arrive
	------------------------------------------------------------------------
	local function bestWins(): number
		local best = 0
		for player in runs do
			local data = DataService.Get(player)
			best = math.max(best, if data then data.wins else 0)
		end
		return best
	end

	local function gather()
		setPhase("Gather")
		local need = 1
		local wanted = 1
		local first = nil
		while true do
			task.wait(0.2)
			local list = Players:GetPlayers()
			for _, p in list do
				local ok, data = pcall(function()
					return p:GetJoinData()
				end)
				local td = ok and data and data.TeleportData
				if type(td) == "table" and type(td.team) == "number" then
					need = math.clamp(td.team, 1, Config.Party.maxPlayers)
					if type(td.difficulty) == "number" then
						wanted = td.difficulty
					end
					trailer = trailer or (td.trailer == true and Config.IsOwner(p))
				end
			end
			setState("TeamNeed", need)
			setState("TeamHave", #list)
			if #list > 0 then
				first = first or os.clock()
				local allReady = #list >= need
				for _, p in list do
					if not ready[p] or not rootOf(p) then
						allReady = false
					end
				end
				if allReady or os.clock() - first > Config.Chase.waitForTeam then
					break
				end
			end
		end
		difficulty = math.clamp(math.floor(wanted), 1, Config.MaxDifficulty(bestWins()))
		tier = Config.Difficulty(difficulty)
		hunter = WorldBuilder.Monster(world.folder, difficulty)
		setState("Difficulty", difficulty)
		rescale(#Players:GetPlayers())
	end

	local function intro()
		setPhase("Intro", 5.2)
		freeze(true)
		hunterAt(0, L.HunterStartZ, math.pi)
		hunterAnim("Rise")
		effectAll("Cinematic", { scene = "Intro" })
		task.wait(2.4)
		hunterAnim("Roar")
		task.wait(2.8)
		freeze(false)
	end

	local function chase()
		if world.startWall then
			world.startWall:Destroy()
			world.startWall = nil
		end
		setPhase("Chase", Config.Chase.maxSeconds)
		for player in runs do
			applySpeed(player)
		end
		hunterAnim("Run")
		local t0 = os.clock()
		local caughtAt = {}
		while true do
			task.wait(TICK)
			local elapsed = os.clock() - t0
			local behind = {}
			for player in runs do
				local root = rootOf(player)
				if root and root.Position.Z > L.GateZ - 3 then
					table.insert(behind, { player, root })
				end
			end
			if (#behind == 0 and elapsed > 4) or elapsed > Config.Chase.maxSeconds then
				break
			end
			-- run after the last player who is still ahead of it
			local last, lastZ = nil, -math.huge
			for _, item in behind do
				local z = item[2].Position.Z
				if z < hz + 5 and z > lastZ then
					last, lastZ = item[2], z
				end
			end
			local speed = Config.Chase.hunterSpeed
			if last then
				local gap = hz - lastZ
				speed = if gap > 80 then speed * 1.6 elseif gap < 24 then speed * 0.7 else speed
				local tx = math.clamp(last.Position.X * 0.4, -5, 5)
				hunterAt(hx + math.clamp(tx - hx, -0.6, 0.6), math.max(L.HunterGateZ, math.max(lastZ + 2, hz - speed * TICK)), math.pi)
			else
				hunterAt(hx, math.max(L.HunterGateZ, hz - speed * TICK), math.pi)
			end
			-- caught: thrown forward, no damage
			for _, item in behind do
				local p = item[2].Position
				local d = math.sqrt((p.X - hx) ^ 2 + (p.Z - hz) ^ 2)
				if d < Config.Chase.catchDistance and os.clock() - (caughtAt[item[1]] or 0) > 3 then
					caughtAt[item[1]] = os.clock()
					remote.Effect:FireClient(item[1], "Caught", { ahead = Config.Chase.knockAhead })
				end
			end
		end
		-- stragglers are carried inside
		for player in runs do
			local root = rootOf(player)
			if root and root.Position.Z > L.GateZ - 3 then
				player.Character:PivotTo(CFrame.new(L.PlazaSpawn + V(math.random(-8, 8), 4, 26)))
				notify(player, "Made it to the safe zone!", "good")
			end
		end
	end

	local function arrive()
		setPhase("Arrive", 7)
		world.streetSpawn.Enabled = false
		world.plazaSpawn.Enabled = true
		local wall = world.gate.wall
		wall.CanCollide = true
		tween(wall, 0.4, { Transparency = 0.15 })
		freeze(true)
		effectAll("Cinematic", { scene = "Arrive" })
		task.spawn(function()
			hunterWalk(0, L.HunterGateZ, 30, "Run")
			hunter:SetAttribute("HYaw", math.pi)
			hunterAnim("Roar")
			task.wait(3)
			hunterWalk(0, L.HunterRetreatZ, 26, "Run")
			if phase ~= "Boss" and phase ~= "Prep" then
				hunterAnim("Hidden")
			end
		end)
		task.wait(6.5)
		freeze(false)
	end

	------------------------------------------------------------------------
	-- Phase: Clean (zone after zone, each with its own lift, then a repair)
	------------------------------------------------------------------------
	local function publishProgress(zone: number)
		local z = zones[zone]
		setState("ZoneProgress", if z.total > 0 then 1 - z.remaining / z.total else 1)
	end

	local function zoneBonus(zone: number)
		local coins = Config.ZoneClearBonus * Config.ZoneValueMult ^ (zone - 1)
		for player in runs do
			sell(player, 1) -- the rest of the tank
			addCoins(player, coins * statsOf(player).coinMult)
			addXP(player, Config.XPPerZone * zone)
			sendRun(player)
		end
		return coins
	end

	local function repairZone(zone: number)
		zoneState = "repair"
		setState("ZoneProgress", 1)
		setState("ZoneState", "repair")
		local def = Config.Zones[zone]
		local parts = giant.zones[zone]
		for _, s in parts.sockets do
			s:SetAttribute("Repair", true)
		end
		local socket = parts.sockets[1]
		local done = false
		local fixer: Player? = nil
		if socket then
			local prompt = Instance.new("ProximityPrompt")
			prompt.ActionText = def.repair
			prompt.ObjectText = def.name
			prompt.KeyboardKeyCode = Enum.KeyCode.F
			prompt.GamepadKeyCode = Enum.KeyCode.ButtonX
			prompt.HoldDuration = Config.RepairHoldSeconds
			prompt.MaxActivationDistance = 18
			prompt.RequiresLineOfSight = false
			prompt.Parent = socket
			prompt.Triggered:Connect(function(player: Player)
				fixer = player
				done = true
			end)
			local t0 = os.clock()
			while not done and os.clock() - t0 < 25 do
				task.wait(TICK)
			end
			prompt:Destroy()
		end
		-- the new part appears, accents light up, the zone shines
		for _, p in parts.fixed do
			local target = p.CFrame
			p.CFrame = target * CFrame.new(0, 0, 3) -- slides into place
			tween(p, 0.6, { Transparency = 0, CFrame = target })
		end
		for _, s in parts.sockets do
			s:SetAttribute("Repair", nil)
			cleanPart(s)
		end
		for _, p in parts.accents do
			cleanPart(p)
		end
		for _, p in parts.parts do
			cleanPart(p)
		end
		for _, d in giant.deco[zone] do
			tween(d, 0.9, { Transparency = 1 })
		end
		task.delay(1, function()
			for _, d in giant.deco[zone] do
				d:Destroy()
			end
		end)
		effectAll("Repaired", { zone = zone, pos = if socket then socket.Position else giant.model:GetPivot().Position, player = fixer })
		if fixer and runs[fixer] then
			local data = DataService.Get(fixer)
			if data then
				data.repairs += 1
			end
			addXP(fixer, Config.XPPerZone)
			addCoins(fixer, Config.ZoneClearBonus * Config.ZoneValueMult ^ (zone - 1))
			sendRun(fixer)
		end
	end

	local function clean()
		setPhase("Clean")
		for zone = 1, #Config.Zones do
			local def = Config.Zones[zone]
			currentZone = zone
			zoneState = "dirty"
			setState("Zone", zone)
			setState("ZoneProgress", 0)
			setState("ZoneState", "dirty")
			lift = Lifts.Create(world.folder, zone, GiantDef.Zones[zone].lift, AMBER)
			effectAll("ZoneStart", { zone = zone })
			local finished = zones[zone].left <= 0
			onZoneClean = function(z)
				if z == zone then
					finished = true
				end
			end
			while not finished do
				task.wait(TICK)
				publishProgress(zone)
				if next(runs) == nil then
					task.wait(1) -- everyone left: the server is about to close
				end
			end
			onZoneClean = nil
			notifyAll(string.format("%s is clean! Now: %s", def.name, def.repair), "good")
			repairZone(zone)
			zonesDone = zone
			zoneState = "done"
			setState("ZonesDone", zone)
			setState("ZoneState", "done")
			local coins = zoneBonus(zone)
			if world.statusLabel then
				world.statusLabel.Text = string.format("TITAN-01\nREPAIRED: %d/%d", zone, #Config.Zones)
			end
			effectAll("ZoneDone", { zone = zone, coins = coins, text = def.repaired })
			lift.Remove(1.2)
			oldLift, lift = lift, nil
			task.wait(2.6)
		end
	end

	------------------------------------------------------------------------
	-- Phase: Awaken + Prep
	------------------------------------------------------------------------
	local function awaken()
		setPhase("Awaken", 9)
		freeze(true)
		-- off the last lift, down to the plaza
		Lifts.Clear(world.folder)
		giant.tiles:Destroy() -- the plates under them are clean by now
		local place = 0
		for player in runs do
			if rootOf(player) then
				place += 1
				player.Character:PivotTo(CFrame.new(L.PlazaSpawn + V((place - 2.5) * 6, 4, 8)))
			end
		end
		effectAll("Cinematic", { scene = "Awaken" })
		task.wait(1.2)
		for _, e in giant.eyes do
			cleanPart(e)
		end
		if world.statusLabel then
			world.statusLabel.Text = "TITAN-01\nONLINE"
		end
		setState("GiantAwake", true)
		task.wait(7.8)
		freeze(false)
	end

	local function prep()
		setPhase("Prep", Config.PrepSeconds)
		notifyAll("IT IS COMING BACK.  Upgrade the giant and climb in!", "big")
		hunterAt(0, L.HunterRetreatZ, math.pi)
		hunter:SetAttribute("HScale", Monsters.Get(difficulty).Boss) -- it has grown
		local entry = WorldBuilder.Entry(world.folder)
		task.spawn(function()
			hunterWalk(0, L.HunterGateZ, 14, "Run")
			local wall = world.gate.wall
			hunterAnim("Swipe")
			task.wait(0.35)
			wall.CanCollide = false
			tween(wall, 0.5, { Transparency = 1 })
			world.gate.top:Destroy()
			effectAll("GateBreak", { pos = wall.Position })
			hunterWalk(0, L.HunterBossZ, 10, "Run")
			hunter:SetAttribute("HYaw", math.pi)
			hunterAnim("Stand")
		end)
		local t0 = os.clock()
		while os.clock() - t0 < Config.PrepSeconds do
			task.wait(0.2)
			local all = next(runs) ~= nil
			for player in runs do
				local root = rootOf(player)
				if root and not pilots[player] then
					all = false
					if V(root.Position.X - L.EntryPad.X, 0, root.Position.Z - L.EntryPad.Z).Magnitude < 8 and root.Position.Y < 12 then
						board(player)
					end
				end
			end
			-- everybody is in: no need to wait, but the monster has to get here
			if all and os.clock() - t0 < Config.PrepSeconds - 4 and hz <= L.HunterBossZ + 1 then
				break
			end
		end
		entry:Destroy()
	end

	------------------------------------------------------------------------
	-- Phase: Boss
	------------------------------------------------------------------------
	local function bossFight(): boolean
		local B = Config.Boss
		local monster = Monsters.Get(difficulty)
		local team = math.max(1, #Players:GetPlayers())
		boss = { hp = B.baseHP * (1 + 0.85 * (team - 1)) * tier.boss, giantHP = B.giantMaxHP, stun = 0 }
		boss.max = boss.hp
		local shield = 0
		local core = 0
		for player in runs do
			core = math.max(core, workshopOf(player).Core or 0)
		end
		setState("BossMaxHP", boss.max)
		setState("BossHP", boss.hp)
		setState("GiantHP", boss.giantHP)
		setState("GCharge", 0)
		setPhase("Boss", B.timeLimit)
		for player in runs do
			board(player)
		end
		hunterAt(0, L.HunterBossZ, math.pi)
		hunterAnim("Roar")
		effectAll("Cinematic", { scene = "BossStart" })
		task.wait(3)

		local gx, gz, gyaw = 0, 0, 0
		local charge = 0
		local start = os.clock()
		local nextAttack, nextShield = 2, 2
		local busyUntil = 0 -- the monster stands still while it strikes
		local moving = false
		local raged = false

		local function alive(): boolean
			return boss ~= nil and boss.hp > 0 and boss.giantHP > 0
		end
		local front = monster.Front or 0
		local function gap(): number
			return math.sqrt((hx - gx) ^ 2 + (hz - gz) ^ 2) - front
		end
		-- the pilot who raised the block last, if anybody holds it
		local function blocker()
			local best = nil
			for _, p in pilots do
				if p.block and (not best or p.blockAt > best.blockAt) then
					best = p
				end
			end
			return best
		end
		-- the monster hits the giant; left = what a block leaves of it
		local function giantHit(kind: string, left: number)
			local b = blocker()
			if shield > 0 then
				shield -= 1
				setState("GiantShield", shield)
				effectAll("GiantHit", { kind = kind, result = "Shield" })
				return
			end
			local perfect = b ~= nil and kind == "Swipe" and os.clock() - b.blockAt <= B.perfect
			local damage = B[kind].damage * tier.damage * (1 - 0.08 * giantLevels.Armor)
			damage *= if perfect then 0 elseif b then left else 1
			boss.giantHP = math.max(0, boss.giantHP - damage)
			if perfect then
				boss.stun = os.clock() + B.stun
				busyUntil = boss.stun
				nextAttack = os.clock() - start + B.stun + 1.2
				charge = math.min(100, charge + 20)
				hunterAnim("Stagger")
			end
			effectAll("GiantHit", { kind = kind, damage = damage, result = if perfect then "Perfect" elseif b then "Block" else "Hit" })
		end

		local attacks = {}
		function attacks.Swipe()
			task.wait(B.Swipe.warn)
			if not alive() then
				return
			end
			hunterAnim("Swipe")
			task.wait(0.16)
			if gap() <= B.Swipe.reach then
				giantHit("Swipe", B.blockLeft)
			else
				effectAll("GiantHit", { kind = "Swipe", result = "Miss" })
			end
		end
		function attacks.Beam()
			hunterAnim("Beam")
			task.wait(B.Beam.warn * 0.45)
			local ax, az = gx, gz -- it aims here
			task.wait(B.Beam.warn * 0.55)
			if not alive() then
				return
			end
			local dx, dz = ax - hx, az - hz
			local d = math.max(1, math.sqrt(dx * dx + dz * dz))
			local side = math.abs((gx - hx) * dz - (gz - hz) * dx) / d
			effectAll("MonsterBeam", { x = ax, z = az })
			if side < B.Beam.width then
				giantHit("Beam", B.blockPart)
			else
				effectAll("GiantHit", { kind = "Beam", result = "Miss" })
			end
		end
		function attacks.Stomp()
			task.wait(B.Stomp.warn - 0.55)
			hunterAnim("Stomp")
			task.wait(0.55)
			if not alive() then
				return
			end
			effectAll("Shock", { pos = V(hx, 0, hz), reach = B.Stomp.reach })
			if gap() <= B.Stomp.reach then
				giantHit("Stomp", B.blockPart)
			else
				effectAll("GiantHit", { kind = "Stomp", result = "Miss" })
			end
		end
		local function choose(): string
			local far = gap() > B.Swipe.reach
			local total = 0
			for name, weight in monster.Style do
				total += if far and name ~= "Beam" then 0 else weight
			end
			local roll = math.random() * total
			for _, name in { "Swipe", "Stomp", "Beam" } do
				roll -= if far and name ~= "Beam" then 0 else monster.Style[name]
				if roll <= 0 then
					return name
				end
			end
			return "Beam"
		end

		boss.punch = function(player: Player, pilot)
			local t = os.clock()
			if pilot.block or t - pilot.punchAt < B.punchEvery * 0.8 then
				return
			end
			pilot.punchAt = t
			pilot.hand = if pilot.hand == "L" then "R" else "L"
			local hit = gap() <= B.punchReach
			effectAll("Punch", { player = player, hand = pilot.hand, hit = hit })
			if hit then
				task.delay(0.22, function()
					if alive() then
						charge = math.min(100, charge + B.laserPerPunch)
						hitBoss(player, B.punchDamage * (1 + 0.12 * giantLevels.Fist), "Punch")
					end
				end)
			end
		end
		boss.laser = function(player: Player)
			if charge < 100 then
				return
			end
			charge = 0
			setState("GCharge", 0)
			effectAll("Laser", { player = player })
			task.delay(0.55, function()
				if alive() then
					hitBoss(player, B.laserDamage * (1 + 0.15 * giantLevels.Laser) * (1 + 0.15 * core), "Laser")
				end
			end)
		end

		local lastState, last = 0, os.clock()
		while true do
			task.wait()
			local t = os.clock() - start
			local dt = math.min(0.2, os.clock() - last)
			last = os.clock()
			if not alive() or t > B.timeLimit or #Players:GetPlayers() == 0 then
				break
			end
			-- our giant: every pilot pushes it a little
			boss.giantHP = math.min(B.giantMaxHP, boss.giantHP + B.repairPerLevel * giantLevels.Repair * dt)
			charge = math.min(100, charge + B.laserPerSecond * (1 + 0.1 * giantLevels.Laser) * dt)
			if giantLevels.Shield > 0 and t > nextShield then
				nextShield = t + B.shieldEvery
				if shield < giantLevels.Shield then
					shield += 1
					setState("GiantShield", shield)
					effectAll("ShieldUp", { count = shield })
				end
			end
			local ix, iz, n = 0, 0, 0
			for _, p in pilots do
				if p.x ~= 0 or p.z ~= 0 then
					ix += p.x
					iz += p.z
					n += 1
				end
			end
			local toX, toZ = hx - gx, hz - gz
			local d = math.max(0.1, math.sqrt(toX * toX + toZ * toZ))
			toX, toZ = toX / d, toZ / d
			d -= front
			gyaw = math.atan2(toX, toZ) -- it always looks at the enemy
			if n > 0 then
				local speed = B.walkSpeed * (if blocker() then 0.45 else 1) * dt / n
				-- forward = towards the enemy, right = (-toZ, toX)
				local nx = gx + (toX * iz - toZ * ix) * speed
				local nz = gz + (toZ * iz + toX * ix) * speed
				local fromMonster = math.sqrt((hx - nx) ^ 2 + (hz - nz) ^ 2) - front
				if fromMonster > B.closest or fromMonster > d then
					local r = math.sqrt(nx * nx + nz * nz)
					local k = if r > B.arena then B.arena / r else 1
					gx, gz = nx * k, nz * k
				end
			end
			-- the monster
			local yaw = math.atan2(gx - hx, gz - hz)
			if t > nextAttack and os.clock() > busyUntil then
				local kind = choose()
				local pace = tier.pace * (if raged then 1.2 else 1)
				nextAttack = t + B.attackEvery / pace * (0.85 + math.random() * 0.3)
				busyUntil = os.clock() + B[kind].warn + 0.9
				moving = false
				hunterAnim("Stand")
				effectAll("Attack", { kind = kind, time = B[kind].warn })
				task.spawn(attacks[kind])
			elseif os.clock() > busyUntil then
				if d > B.distance + 5 or (moving and d > B.distance) then
					if not moving then
						moving = true
						hunterAnim("Run")
					end
					hunterAt(hx - toX * B.monsterSpeed * tier.pace * dt, hz - toZ * B.monsterSpeed * tier.pace * dt, yaw)
				elseif moving then
					moving = false
					hunterAnim("Stand")
				end
			end
			if not raged and boss.hp < boss.max * 0.45 then
				raged = true
				effectAll("Rage", {})
			end
			if t - lastState > 0.1 then
				lastState = t
				hunter:SetAttribute("HYaw", yaw)
				setState("GX", gx)
				setState("GZ", gz)
				setState("GYaw", gyaw)
				setState("GBlock", blocker() ~= nil)
				setState("GCharge", math.floor(charge))
				setState("BossHP", boss.hp)
				setState("GiantHP", boss.giantHP)
			end
		end
		setState("BossHP", boss.hp)
		setState("GiantHP", boss.giantHP)
		setState("GBlock", false)
		-- the last shots are taken at the usual places
		setState("GX", 0)
		setState("GZ", 0)
		setState("GYaw", 0)
		hunterAt(0, L.HunterBossZ, math.pi)
		return boss.hp <= 0
	end

	remote.Pilot.OnServerEvent:Connect(function(player: Player, action: any, a: any, b: any)
		local pilot = pilots[player]
		if not pilot or phase ~= "Boss" or not boss then
			return
		end
		if action == "Move" then
			if type(a) == "number" and type(b) == "number" and a == a and b == b then
				local size = math.sqrt(a * a + b * b)
				local k = if size > 1 then 1 / size else 1
				if size < math.huge then
					pilot.x, pilot.z = a * k, b * k
				end
			end
		elseif action == "Block" then
			local on = a == true
			-- the clock starts only when it goes up again after a pause: no hammering for a perfect block
			if on and not pilot.block then
				pilot.blockAt = if os.clock() - (pilot.dropAt or 0) > 0.7 then os.clock() else 0
			elseif not on and pilot.block then
				pilot.dropAt = os.clock()
			end
			pilot.block = on
		elseif action == "Punch" and boss.punch then
			boss.punch(player, pilot)
		elseif action == "Laser" and boss.laser then
			boss.laser(player)
		end
	end)

	------------------------------------------------------------------------
	-- Phase: Victory / Defeat, rewards, back to the lobby
	------------------------------------------------------------------------
	local leaving: { [Player]: boolean } = {}
	local again: { [Player]: string } = {} -- "Again" | "Harder"

	-- to = "Lobby" or "World" (a new world for the same people)
	local function travel(list: { Player }, to: string, nextDifficulty: number?)
		local group = {}
		for _, p in list do
			if not leaving[p] and p.Parent == Players then
				leaving[p] = true
				table.insert(group, p)
			end
		end
		if #group == 0 then
			return
		end
		for _, p in group do
			remote.Teleporting:FireClient(p, { to = to, team = #group, difficulty = nextDifficulty or 1 })
		end
		DataService.SaveAll(group)
		if to == "World" then
			Teleports.Send(group, true, { difficulty = nextDifficulty })
		else
			Teleports.Send(group, false, { from = "World" }) -- no fly-by for people who come back
		end
	end
	Teleports.Start(function(player: Player, reason: string)
		leaving[player] = nil
		remote.Teleporting:FireClient(player, { to = "" })
		notify(player, reason, "bad")
	end)

	local function sendVotes()
		local list = {}
		for p, vote in again do
			if p.Parent == Players then
				table.insert(list, { id = p.UserId, name = p.DisplayName, vote = vote })
			end
		end
		remote.EndChoice:FireAllClients(list)
	end
	remote.EndChoice.OnServerEvent:Connect(function(player: Player, choice: any)
		if phase == "Trailer" and choice == "Lobby" then
			travel({ player }, "Lobby")
			return
		end
		if (phase ~= "Victory" and phase ~= "Defeat") or leaving[player] then
			return
		end
		if choice == "Lobby" then
			again[player] = nil
			sendVotes()
			travel({ player }, "Lobby")
		elseif choice == "Again" or (choice == "Harder" and phase == "Victory") then
			again[player] = choice
			sendVotes()
		end
	end)

	local function finish(won: boolean)
		if won then
			hunterAnim("Fall")
		else
			hunterAnim("Roar")
		end
		effectAll("Cinematic", { scene = if won then "Victory" else "Defeat" })
		setPhase(if won then "Victory" else "Defeat", Config.ReturnToLobbySeconds)
		local seconds = os.clock() - startedAt
		local team = #Players:GetPlayers()
		task.wait(4.5) -- the cutscene
		local place = 0
		for player in runs do
			place += 1
			unboard(player, place)
		end
		for player, run in runs do
			local data = DataService.Get(player)
			if data then
				local before = run.startLevel
				local gears = Config.GearsForPlaying + Config.GearsPerZone * zonesDone + (if won then Config.GearsForWin else 0)
				gears *= tier.gears * (1 + 0.15 * (data.workshop.Gears or 0))
				if Store.Has(player, "VIP") then
					gears *= 1 + Config.Perks.vipGears
				end
				if Store.Has(player, "DoubleGears") then
					gears *= 2
				end
				gears = math.floor(gears + 0.5)
				data.gears += gears
				data.runs += 1
				if won then
					data.wins += 1
				end
				if team >= 2 then
					data.coop += 1
				end
				addXP(player, Config.XPForPlaying + (if won then Config.XPForWin else 0))
				local after = DataService.Level(player)
				sendProfile(player, true)
				remote.EndScreen:FireClient(player, {
					won = won,
					gears = gears,
					levelGears = math.max(0, after - before) * Config.GearsPerLevel,
					xp = run.xp,
					levelBefore = before,
					levelAfter = after,
					seconds = seconds,
					cleaned = run.cleaned,
					coins = run.earned,
					bossDamage = run.bossDamage,
					zones = zonesDone,
					difficulty = difficulty,
					harder = won and Config.MaxDifficulty(bestWins()) > difficulty,
				})
				task.spawn(DataService.Save, player)
			end
		end
		-- wait for the choices: everybody ready = go at once
		local t0 = os.clock()
		while os.clock() - t0 < Config.ReturnToLobbySeconds - 4.5 do
			task.wait(0.25)
			local waiting, ready_ = 0, 0
			for _, p in Players:GetPlayers() do
				if not leaving[p] then
					if again[p] then
						ready_ += 1
					else
						waiting += 1
					end
				end
			end
			if waiting == 0 and ready_ > 0 then
				task.wait(1)
				break
			end
		end
		local group, harder = {}, false
		for p, vote in again do
			table.insert(group, p)
			harder = harder or vote == "Harder"
		end
		local nextDifficulty = math.clamp(difficulty + (if harder then 1 else 0), 1, Config.MaxDifficulty(bestWins()))
		task.spawn(travel, group, "World", nextDifficulty)
		local rest = {}
		for _, p in Players:GetPlayers() do
			if not again[p] then
				table.insert(rest, p)
			end
		end
		travel(rest, "Lobby")
	end

	-- The owner films the game: two lifts wait at the right height, the rest happens on the client.
	local function film()
		for zone, height in { [4] = 43, [8] = 74 } do
			local l = Lifts.Create(world.folder, zone, GiantDef.Zones[zone].lift, AMBER)
			l.slider.TargetPosition = height
			for _, d in l.model:GetDescendants() do
				if d:IsA("ProximityPrompt") then
					d.Enabled = false
				end
			end
		end
		setPhase("Trailer")
	end

	------------------------------------------------------------------------
	-- The run
	------------------------------------------------------------------------
	task.spawn(function()
		gather()
		if trailer then
			film()
			return
		end
		startedAt = os.clock()
		intro()
		chase()
		arrive()
		clean()
		awaken()
		prep()
		finish(bossFight())
	end)
end

return WorldServer
