-- Player profiles: load, save, autosave. Works without DataStore access too (e.g. in an unpublished place).
local DataStoreService = game:GetService("DataStoreService")
local Players = game:GetService("Players")

local DataService = {}

local STORE_NAME = "CleanRobot_v1"
local store = nil
do
	local ok, result = pcall(function()
		return DataStoreService:GetDataStore(STORE_NAME)
	end)
	if ok then
		store = result
	else
		warn("[Data] DataStore unavailable, progress will not be saved:", result)
	end
end

local profiles: { [Player]: any } = {}

local function default()
	return {
		coins = 0,
		cleaned = 0,
		rebirths = 0,
		owned = { Sponge = true },
		equipped = "Sponge",
	}
end

function DataService.Load(player: Player)
	local data = default()
	if store then
		local ok, saved = pcall(function()
			return store:GetAsync("u_" .. player.UserId)
		end)
		if ok and type(saved) == "table" then
			for k, v in saved do
				data[k] = v
			end
			data.owned.Sponge = true
		elseif not ok then
			warn("[Data] load failed for", player.Name, saved)
		end
	end
	profiles[player] = data
	return data
end

function DataService.Get(player: Player)
	return profiles[player]
end

function DataService.Save(player: Player)
	local data = profiles[player]
	if not data or not store then
		return
	end
	local ok, err = pcall(function()
		store:SetAsync("u_" .. player.UserId, data)
	end)
	if not ok then
		warn("[Data] save failed for", player.Name, err)
	end
end

function DataService.Release(player: Player)
	DataService.Save(player)
	profiles[player] = nil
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
	game:BindToClose(function()
		for _, player in Players:GetPlayers() do
			DataService.Save(player)
		end
	end)
end

return DataService
