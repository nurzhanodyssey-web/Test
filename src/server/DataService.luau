--!nonstrict
-- Permanent player profiles (shared by the lobby and every world: DataStores are per experience).
-- Coins and tools live only inside one world, so they are not saved here.
-- Works without DataStore access too (e.g. in Studio with API access off).
local DataStoreService = game:GetService("DataStoreService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage:WaitForChild("Shared").Config)

local DataService = {}

local STORE_NAME = "CleanRobot_v1"
local BOARD_NAME = "CleanRobot_Wins_v1"
local store, board = nil, nil
do
	local ok, result = pcall(function()
		return DataStoreService:GetDataStore(STORE_NAME)
	end)
	if ok then
		store = result
	else
		warn("[Data] DataStore unavailable, progress will not be saved:", result)
	end
	pcall(function()
		board = DataStoreService:GetOrderedDataStore(BOARD_NAME)
	end)
end

local profiles: { [Player]: any } = {}
local loaded: { [Player]: boolean } = {} -- false = loading failed, so never overwrite the saved data
local boardWins: { [Player]: number } = {}
local savedPrint: { [Player]: string } = {} -- what the DataStore holds, to skip saves without changes
local saving: { [Player]: boolean } = {} -- a write is on its way to the DataStore

-- Same content -> same text (keys in a fixed order).
local function fingerprint(v: any): string
	if type(v) ~= "table" then
		return tostring(v)
	end
	local keys = {}
	for k in v do
		table.insert(keys, k)
	end
	table.sort(keys, function(a, b)
		return tostring(a) < tostring(b)
	end)
	local out = {}
	for _, k in keys do
		table.insert(out, tostring(k) .. "=" .. fingerprint(v[k]))
	end
	return "{" .. table.concat(out, ";") .. "}"
end

local function default()
	return {
		gears = 0,
		wins = 0,
		runs = 0,
		cleaned = 0,
		repairs = 0,
		coop = 0, -- worlds finished in a team
		xp = 0,
		workshop = {},
		goals = {}, -- [goal id] = how many tiers are claimed
		dailyDay = 0, -- number of the day of the last daily reward
		dailyStreak = 0,
		trails = {}, -- [trail id] = true
		trail = "", -- the one in use
		receipts = {}, -- ids of the last Robux purchases, so nothing is given twice
		settings = {}, -- client preferences: music, sounds, shake
	}
end

local function key(player: Player): string
	return "u_" .. player.UserId
end

function DataService.Load(player: Player)
	local data = default()
	local ok = store == nil
	if store then
		for attempt = 1, 3 do
			local success, saved = pcall(function()
				return store:GetAsync(key(player))
			end)
			if success then
				ok = true
				if type(saved) == "table" then
					for k in data do
						if saved[k] ~= nil and type(saved[k]) == type(data[k]) then
							data[k] = saved[k]
						end
					end
				end
				break
			end
			warn("[Data] load failed for", player.Name, "attempt", attempt, saved)
			task.wait(1)
		end
	end
	loaded[player] = ok
	boardWins[player] = data.wins
	savedPrint[player] = fingerprint(data)
	profiles[player] = data
	return data, ok
end

function DataService.Get(player: Player)
	return profiles[player]
end

-- What the client may know about the profile.
function DataService.Public(player: Player)
	local data = profiles[player]
	if not data then
		return nil
	end
	local level, into, need = Config.LevelFromXP(data.xp)
	return {
		gears = data.gears,
		wins = data.wins,
		runs = data.runs,
		cleaned = data.cleaned,
		repairs = data.repairs,
		coop = data.coop,
		workshop = data.workshop,
		goals = data.goals,
		dailyStreak = data.dailyStreak,
		dailyReady = DataService.DailyReady(player),
		trails = data.trails,
		trail = data.trail,
		settings = data.settings,
		xp = data.xp,
		level = level,
		xpInto = into,
		xpNeed = need,
	}
end

function DataService.Level(player: Player): number
	local data = profiles[player]
	return if data then (Config.LevelFromXP(data.xp)) else 1
end

-- Adds XP; every new level gives gears. Returns how many levels were gained.
function DataService.AddXP(player: Player, amount: number): number
	local data = profiles[player]
	if not data or amount <= 0 then
		return 0
	end
	local before = Config.LevelFromXP(data.xp)
	data.xp += math.floor(amount + 0.5)
	local after = Config.LevelFromXP(data.xp)
	local gained = after - before
	if gained > 0 then
		data.gears += Config.GearsPerLevel * gained
	end
	return gained
end

------------------------------------------------------------------------
-- Daily reward, goals
------------------------------------------------------------------------
local function today(): number
	return math.floor(os.time() / 86400)
end

function DataService.DailyReady(player: Player): boolean
	local data = profiles[player]
	return data ~= nil and today() > data.dailyDay
end

-- Gives the reward of the day. Returns the gears (or nil) and the day of the streak.
function DataService.ClaimDaily(player: Player): (number?, number)
	local data = profiles[player]
	if not data or today() <= data.dailyDay then
		return nil, 0
	end
	data.dailyStreak = if today() == data.dailyDay + 1 then data.dailyStreak % #Config.Daily + 1 else 1
	data.dailyDay = today()
	local gears = Config.Daily[data.dailyStreak]
	data.gears += gears
	return gears, data.dailyStreak
end

function DataService.ClaimGoal(player: Player, id: string): number?
	local data = profiles[player]
	local goal = Config.GetGoal(id)
	if not data or not goal then
		return nil
	end
	local claimed = data.goals[id] or 0
	local value = if id == "level" then DataService.Level(player) else data[id] or 0
	local state = Config.GoalState(goal, claimed, value)
	if not state or not state.ready then
		return nil
	end
	data.goals[id] = claimed + 1
	data.gears += state.gears
	return state.gears
end

------------------------------------------------------------------------
-- Saving
------------------------------------------------------------------------
-- Returns true when the DataStore holds the current profile.
function DataService.Save(player: Player): boolean
	while saving[player] do
		task.wait(0.05) -- one write at a time: the newest data must be the last to arrive
	end
	local data = profiles[player]
	if not data or not loaded[player] then
		return false
	end
	if not store then
		return true -- no DataStore at all (Studio): nothing to lose
	end
	local print_ = fingerprint(data)
	local done = savedPrint[player] == print_
	saving[player] = true
	for attempt = 1, 2 do
		if done then
			break
		end
		local ok, err = pcall(function()
			store:SetAsync(key(player), data)
		end)
		if ok then
			done = true
			savedPrint[player] = print_
		else
			warn("[Data] save failed for", player.Name, "attempt", attempt, err)
			task.wait(1)
		end
	end
	-- leaderboard of wins (only when it changed)
	if board and boardWins[player] ~= data.wins and data.wins > 0 then
		boardWins[player] = data.wins
		pcall(function()
			board:SetAsync(tostring(player.UserId), data.wins)
		end)
	end
	saving[player] = nil
	return done
end

-- Applies a Robux purchase exactly once and saves it. fn(data) changes the profile.
-- Returns true when the purchase is safely stored (only then may Roblox take the Robux).
function DataService.GrantOnce(player: Player, purchaseId: string, fn): boolean
	local data = profiles[player]
	if not data or not loaded[player] then
		return false
	end
	if not table.find(data.receipts, purchaseId) then
		fn(data)
		table.insert(data.receipts, purchaseId)
		while #data.receipts > 60 do
			table.remove(data.receipts, 1)
		end
	end
	return DataService.Save(player)
end

-- Saves several players at the same time and waits until all are done (before a teleport),
-- but not longer than so many seconds.
function DataService.SaveAll(list: { Player }, seconds: number?)
	local left = #list
	for _, p in list do
		task.spawn(function()
			DataService.Save(p)
			left -= 1
		end)
	end
	local t0 = os.clock()
	while left > 0 and os.clock() - t0 < (seconds or 6) do
		task.wait(0.05)
	end
end

function DataService.Release(player: Player)
	DataService.Save(player)
	profiles[player] = nil
	loaded[player] = nil
	boardWins[player] = nil
	savedPrint[player] = nil
end

function DataService.StartAutosave(interval: number)
	task.spawn(function()
		while true do
			task.wait(interval)
			for _, player in Players:GetPlayers() do
				task.spawn(DataService.Save, player)
			end
		end
	end)
	-- The server closes right after the last player leaves: wait until every profile is written,
	-- also those of players who are gone already (Release is still busy with them).
	game:BindToClose(function()
		local list = {}
		for player in profiles do
			table.insert(list, player)
		end
		DataService.SaveAll(list, 25)
	end)
end

-- Top players by wins: { { name, wins } }
function DataService.TopWins(count: number)
	if not board then
		return {}
	end
	local out = {}
	local ok, err = pcall(function()
		local pages = board:GetSortedAsync(false, count)
		for _, entry in pages:GetCurrentPage() do
			local userId = tonumber(entry.key)
			local name = "Player"
			if userId then
				local okName, result = pcall(function()
					return Players:GetNameFromUserIdAsync(userId)
				end)
				if okName then
					name = result
				end
			end
			table.insert(out, { name = name, wins = entry.value })
		end
	end)
	if not ok then
		warn("[Data] leaderboard:", err)
	end
	return out
end

return DataService
