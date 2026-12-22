--!nonstrict
-- The lobby: step into a square pad to create a party, others step in to join, and the whole
-- party is teleported to its own new world. Also: workshop, goals, daily gift, store, leaderboard.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TeleportService = game:GetService("TeleportService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Config = require(Shared.Config)
local L = require(Shared.LobbyLayout)
local Net = require(Shared.Net)

local Cosmetics = require(script.Parent.Cosmetics)
local DataService = require(script.Parent.DataService)
local LobbyBuilder = require(script.Parent.LobbyBuilder)
local Meta = require(script.Parent.Meta)
local Store = require(script.Parent.Store)
local Tags = require(script.Parent.Tags)

local LobbyServer = {}

local V = Vector3.new
local COLORS = {
	idle = Color3.fromRGB(60, 225, 255),
	setup = Color3.fromRGB(255, 186, 70),
	open = Color3.fromRGB(92, 232, 148),
	launch = Color3.fromRGB(196, 130, 255),
}

function LobbyServer.Start()
	local remote = {}
	for _, n in Net.Names do
		remote[n] = Net.Get(n)
	end
	local lobby = LobbyBuilder.Build()

	local function notify(player: Player, text: string, kind: string?)
		remote.Notify:FireClient(player, text, kind or "info")
	end

	------------------------------------------------------------------------
	-- Players
	------------------------------------------------------------------------
	local function refresh(player: Player)
		local data = DataService.Get(player)
		if not data then
			return
		end
		Tags.SetStat(player, "Gears", data.gears)
		Tags.SetStat(player, "Wins", data.wins)
		local hum = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
		if hum then
			hum.WalkSpeed = 16 + 2 * (data.workshop.Run or 0)
		end
	end

	local function onCharacter(player: Player, character: Model)
		Tags.OnCharacter(player, character, DataService.Level(player))
		Cosmetics.Refresh(player)
		refresh(player)
	end

	local function onPlayerAdded(player: Player, spawnNow: boolean?)
		DataService.Load(player)
		if player.Parent ~= Players then
			return
		end
		Store.Load(player)
		local data = DataService.Get(player)
		Tags.Setup(player, DataService.Level(player), { { "Wins", data.wins }, { "Gears", data.gears } })
		player.CharacterAdded:Connect(function(c)
			onCharacter(player, c)
		end)
		if player.Character then
			task.spawn(onCharacter, player, player.Character)
		elseif spawnNow then
			player:LoadCharacter()
		end
		Meta.Send(player)
	end

	Store.Start({
		onPerks = function(player)
			Tags.Update(player, DataService.Level(player))
			Cosmetics.Refresh(player)
		end,
		onProfile = function(player)
			refresh(player)
			Meta.Send(player)
		end,
	})
	Meta.Start(refresh)

	------------------------------------------------------------------------
	-- Parties: one per pad
	------------------------------------------------------------------------
	-- state: idle -> setup (the first player picks the options) -> open (countdown) -> launch
	local parties = {}
	for i, pad in lobby.pads do
		parties[i] = { id = i, pad = pad, state = "idle", members = {}, max = Config.Party.maxPlayers, difficulty = 1, friends = false }
	end
	local busy: { [Player]: boolean } = {} -- being teleported
	local ignored: { [Player]: number } = {} -- pressed LEAVE: ignored until they step off that pad
	local warned: { [Player]: number } = {}
	local friendship = {} -- [player][leader UserId] = boolean
	local changed = true

	local function warnOnce(player: Player, text: string)
		if os.clock() - (warned[player] or 0) > 3 then
			warned[player] = os.clock()
			notify(player, text, "bad")
		end
	end

	-- nil = not known yet
	local function isFriend(player: Player, leader: Player): boolean?
		local list = friendship[player]
		if not list then
			list = {}
			friendship[player] = list
		end
		local id = leader.UserId
		if list[id] == nil then
			list[id] = "asking"
			task.spawn(function()
				local ok, result = pcall(function()
					return player:IsFriendsWith(id)
				end)
				list[id] = ok and result == true
			end)
		end
		return if list[id] == "asking" then nil else list[id]
	end

	local function reset(party)
		party.state = "idle"
		party.members = {}
		party.leader = nil
		party.launchAt = nil
		party.setupAt = nil
		party.full = nil
		party.code = nil
		party.max = Config.Party.maxPlayers
		party.difficulty = 1
		party.friends = false
		changed = true
	end

	local function bestWins(list: { Player }): number
		local best = 0
		for _, p in list do
			local data = DataService.Get(p)
			best = math.max(best, if data then data.wins else 0)
		end
		return best
	end

	local function reserve(): string
		local ok, code = pcall(function()
			return (TeleportService:ReserveServerAsync(game.PlaceId))
		end)
		if not ok then
			code = (TeleportService:ReserveServer(game.PlaceId))
		end
		return code
	end

	-- Asks Roblox for the world's server early, so START does not have to wait for it.
	local function prepare(party)
		party.code = nil
		local token = {}
		party.token = token
		task.spawn(function()
			local ok, code = pcall(reserve)
			if ok and party.token == token then
				party.code = code
			end
		end)
	end

	local function present(list: { Player })
		local out = {}
		for _, p in list do
			if p.Parent == Players then
				table.insert(out, p)
			end
		end
		return out
	end

	-- trailer: the owner films the game, see Trailer.luau
	local function launch(team: { Player }, difficulty: number, party, trailer: boolean?)
		for _, p in team do
			busy[p] = true
			remote.Teleporting:FireClient(p, { to = "World", team = #team, difficulty = difficulty })
		end
		task.spawn(function()
			DataService.SaveAll(team)
			local ok, err = false, nil
			for attempt = 1, 3 do
				team = present(team)
				if #team == 0 then
					return
				end
				ok, err = pcall(function()
					local code = party and party.code or reserve()
					local options = Instance.new("TeleportOptions")
					options.ReservedServerAccessCode = code
					options:SetTeleportData({ team = #team, difficulty = difficulty, trailer = trailer })
					TeleportService:TeleportAsync(game.PlaceId, team, options)
				end)
				if ok then
					break
				end
				warn("[Lobby] teleport failed, attempt", attempt, err)
				if party then
					party.code = nil
				end
				task.wait(1)
			end
			if ok then
				task.wait(40) -- still here after that: let them try again
			end
			for _, p in present(team) do
				busy[p] = nil
				remote.Teleporting:FireClient(p, { to = "" })
				if not ok then
					notify(p, "Could not open the world (it works only in the published game). Try again!", "bad")
				end
			end
		end)
	end

	local retries: { [Player]: number } = {}
	TeleportService.TeleportInitFailed:Connect(function(player: Player, _result, message, placeId, options)
		retries[player] = (retries[player] or 0) + 1
		if retries[player] <= 2 and placeId and options then
			task.wait(1.5)
			local ok = player.Parent == Players and pcall(function()
				TeleportService:TeleportAsync(placeId, { player }, options)
			end)
			if ok then
				return
			end
		end
		retries[player] = nil
		busy[player] = nil
		remote.Teleporting:FireClient(player, { to = "" })
		notify(player, "Teleport failed: " .. tostring(message), "bad")
	end)

	local function open(party, max: number, difficulty: number, friends: boolean)
		party.state = "open"
		party.max = math.clamp(math.floor(max), 1, Config.Party.maxPlayers)
		party.difficulty = math.clamp(math.floor(difficulty), 1, Config.MaxDifficulty(bestWins({ party.leader })))
		party.friends = friends
		party.full = nil
		party.launchAt = os.clock() + (if party.max == 1 then Config.Party.soloSeconds else Config.Party.waitSeconds)
		prepare(party)
		changed = true
	end

	-- Puts a character next to the pad (runway side) or into it.
	local function move(player: Player, pad, inside: boolean)
		local c = player.Character
		if not c then
			return
		end
		local side = math.sign(pad.position.X)
		local spot = pad.position + V(if inside then math.random(-4, 4) else -side * (L.PadHalf + 6), L.DeckY + 3.2, if inside then math.random(-4, 4) else math.random(-3, 3))
		c:PivotTo(CFrame.lookAt(spot, spot + V(0, 0, -1)))
	end

	local function partyOf(player: Player)
		for _, party in parties do
			if table.find(party.members, player) then
				return party
			end
		end
		return nil
	end

	local actions = {}
	function actions.Create(player, args)
		local party = partyOf(player)
		if party and party.leader == player and party.state == "setup" and type(args) == "table" then
			local max, difficulty = args.max, args.difficulty
			if type(max) == "number" and type(difficulty) == "number" and max == max and difficulty == difficulty then
				open(party, max, difficulty, args.friends == true)
			end
		end
	end
	function actions.Start(player)
		local party = partyOf(player)
		if party and party.leader == player and party.state == "open" then
			party.launchAt = math.min(party.launchAt, os.clock() + Config.Party.startNowSeconds)
			changed = true
		end
	end
	function actions.Leave(player)
		local party = partyOf(player)
		if party and party.state ~= "launch" then
			ignored[player] = party.id
			table.remove(party.members, table.find(party.members, player))
			move(player, party.pad, false)
			changed = true
		end
	end
	function actions.Join(player, id)
		local party = type(id) == "number" and parties[id]
		if party and party.state == "open" and #party.members < party.max and partyOf(player) ~= party then
			ignored[player] = nil
			move(player, party.pad, true)
		end
	end
	-- a free pad for the player
	function actions.Host(player)
		if partyOf(player) then
			return
		end
		for _, party in parties do
			if party.state == "idle" then
				ignored[player] = nil
				move(player, party.pad, true)
				return
			end
		end
		notify(player, "All pads are taken. Join a party or play solo!", "bad")
	end
	-- straight into a world, without a pad
	function actions.Solo(player, difficulty)
		local party = partyOf(player)
		if party and party.state == "launch" then
			return
		end
		if party then
			table.remove(party.members, table.find(party.members, player))
			changed = true
		end
		local tier = if type(difficulty) == "number" and difficulty == difficulty then math.floor(difficulty) else 1
		launch({ player }, math.clamp(tier, 1, Config.MaxDifficulty(bestWins({ player }))), nil)
	end
	function actions.Trailer(player)
		if Config.IsOwner(player) and not partyOf(player) then
			launch({ player }, 1, nil, true)
		end
	end

	remote.PartyAction.OnServerEvent:Connect(function(player: Player, action: any, args: any)
		local fn = type(action) == "string" and actions[action]
		if fn and DataService.Get(player) and not busy[player] then
			fn(player, args)
		end
	end)

	local function standingOn(pad)
		local out = {}
		for _, player in Players:GetPlayers() do
			local c = player.Character
			local root = c and c:FindFirstChild("HumanoidRootPart")
			local hum = c and c:FindFirstChildOfClass("Humanoid")
			if root and hum and hum.Health > 0 and not busy[player] and DataService.Get(player) then
				local d = root.Position - pad.position
				if math.abs(d.X) <= L.PadHalf and math.abs(d.Z) <= L.PadHalf and d.Y > 0 and d.Y < 14 then
					table.insert(out, player)
				end
			end
		end
		return out
	end

	local function updateParty(party)
		local t = os.clock()
		if party.state == "launch" then
			if t > party.launchAt + 3 then
				reset(party)
			end
			return
		end
		local on = standingOn(party.pad)
		for player, id in ignored do
			if id == party.id and not table.find(on, player) then
				ignored[player] = nil
			end
		end
		for i = #party.members, 1, -1 do
			if not table.find(on, party.members[i]) then
				table.remove(party.members, i)
				changed = true
			end
		end
		for _, player in on do
			if table.find(party.members, player) or ignored[player] == party.id then
				continue
			end
			local limit = if party.state == "open" then party.max else Config.Party.maxPlayers
			if #party.members >= limit then
				warnOnce(player, "This party is full. Try another square!")
			elseif party.friends and party.leader and party.leader ~= player then
				local friend = isFriend(player, party.leader)
				if friend then
					table.insert(party.members, player)
					changed = true
				elseif friend == false then
					warnOnce(player, "Only friends of " .. party.leader.DisplayName .. " can join this party.")
				end
			else
				table.insert(party.members, player)
				changed = true
			end
		end
		if #party.members == 0 then
			if party.state ~= "idle" then
				reset(party)
			end
			return
		end
		if not party.leader or not table.find(party.members, party.leader) then
			party.leader = party.members[1]
			changed = true
		end
		if party.state == "idle" then
			party.state = "setup"
			party.setupAt = t
			changed = true
		elseif party.state == "setup" then
			if t - party.setupAt > Config.Party.setupSeconds then
				open(party, Config.Party.maxPlayers, 1, false) -- no answer: start with the usual options
			end
		elseif party.state == "open" then
			-- more people than the leader wanted (they stood here before CREATE)
			while #party.members > party.max do
				local extra = table.remove(party.members, if party.members[#party.members] == party.leader then 1 else #party.members)
				ignored[extra] = party.id
				move(extra, party.pad, false)
				notify(extra, "This party is only for " .. party.max .. (if party.max == 1 then " player." else " players."), "bad")
				changed = true
			end
			if #party.members >= party.max then
				if not party.full then
					party.full = true
					party.launchAt = math.min(party.launchAt, t + Config.Party.fullSeconds)
					changed = true
				end
			elseif party.full then
				party.full = false
				party.launchAt = math.max(party.launchAt, t + 10)
				changed = true
			end
			if t >= party.launchAt then
				party.state = "launch"
				changed = true
				launch(table.clone(party.members), party.difficulty, party)
			end
		end
	end

	------------------------------------------------------------------------
	-- What everybody sees: screens above the pads and the server list
	------------------------------------------------------------------------
	local function describe(party)
		local members = {}
		for i, p in party.members do
			members[i] = { id = p.UserId, name = p.DisplayName }
		end
		return {
			id = party.id,
			state = party.state,
			leader = if party.leader then party.leader.UserId else 0,
			leaderName = if party.leader then party.leader.DisplayName else "",
			members = members,
			max = party.max,
			difficulty = party.difficulty,
			friends = party.friends,
			-- server time of the start, so the clients can count down smoothly
			launchAt = if party.launchAt then Workspace:GetServerTimeNow() + party.launchAt - os.clock() else 0,
		}
	end
	local function sendParties(player: Player?)
		local list = {}
		for i, party in parties do
			list[i] = describe(party)
		end
		if player then
			remote.PartyState:FireClient(player, list)
		else
			remote.PartyState:FireAllClients(list)
		end
	end

	local function paint(party)
		local pad = party.pad
		local g = pad.gui
		local color = COLORS[party.state]
		if party.shown ~= party.state then
			party.shown = party.state
			for _, l in pad.lines do
				l.Color = color
			end
			pad.glow.Color = color
			for _, b in pad.curtain do
				b.Color = ColorSequence.new(color)
			end
			if pad.light then
				pad.light.Color = color
			end
			g.title.TextColor3 = color
		end
		local count = #party.members
		if party.state == "idle" then
			g.status.Text = "STEP IN"
			g.detail.Text = "to create a party"
			g.tier.Text = ""
		else
			local tier = Config.Difficulty(party.difficulty)
			g.tier.Text = tier.name
			g.tier.TextColor3 = Color3.fromRGB(tier.color[1], tier.color[2], tier.color[3])
			if party.state == "setup" then
				g.status.Text = party.leader.DisplayName
				g.detail.Text = "is setting up the party..."
				g.tier.Text = ""
			elseif party.state == "launch" then
				g.status.Text = "LAUNCHING"
				g.detail.Text = "good luck!"
			else
				g.status.Text = string.format("%d / %d   ·   %ds", count, party.max, math.max(0, math.ceil(party.launchAt - os.clock())))
				g.detail.Text = if party.friends then "friends of " .. party.leader.DisplayName .. " only" elseif party.max == 1 then "solo run" else "step in to join " .. party.leader.DisplayName
			end
		end
		for i, slot in g.slots do
			local p = party.members[i]
			local image = if p then string.format("rbxthumb://type=AvatarHeadShot&id=%d&w=150&h=150", p.UserId) else ""
			if slot.Image ~= image then
				slot.Image = image
			end
			slot.Visible = party.state == "idle" or i <= math.max(party.max, count)
		end
	end

	Players.PlayerRemoving:Connect(function(player: Player)
		busy[player] = nil
		ignored[player] = nil
		warned[player] = nil
		retries[player] = nil
		friendship[player] = nil
		DataService.Release(player)
	end)
	remote.Ready.OnServerEvent:Connect(function(player: Player)
		sendParties(player)
		if DataService.Get(player) then
			Meta.Send(player)
		end
	end)

	task.spawn(function()
		while true do
			task.wait(0.1)
			for _, party in parties do
				updateParty(party)
				paint(party)
			end
			if changed then
				changed = false
				sendParties()
			end
		end
	end)

	------------------------------------------------------------------------
	-- Everything is ready: let the players in
	------------------------------------------------------------------------
	local early = Players:GetPlayers()
	Players.CharacterAutoLoads = true
	Players.PlayerAdded:Connect(function(player: Player)
		onPlayerAdded(player)
	end)
	for _, p in early do
		task.spawn(onPlayerAdded, p, true)
	end
	DataService.StartAutosave(Config.AutosaveSeconds)

	-- leaderboard
	task.spawn(function()
		while true do
			local top = DataService.TopWins(#lobby.rows)
			for i, row in lobby.rows do
				local e = top[i]
				row.name.Text = if e then e.name else "-"
				row.wins.Text = if e then tostring(e.wins) else ""
			end
			task.wait(90)
		end
	end)
end

return LobbyServer
