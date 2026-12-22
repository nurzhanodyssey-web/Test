--!nonstrict
-- Everything about the saved profile that a player can change with a button: the workshop,
-- goals, the daily gift, trails and settings. Works the same in the lobby and in a world.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Config = require(Shared.Config)
local Net = require(Shared.Net)
local Cosmetics = require(script.Parent.Cosmetics)
local DataService = require(script.Parent.DataService)
local Store = require(script.Parent.Store)

local Meta = {}

local SETTINGS = { music = "number", sound = "number", shake = "boolean", autoLift = "boolean" }

local function notify(player: Player, text: string, kind: string)
	Net.Get("Notify"):FireClient(player, text, kind)
end

function Meta.Send(player: Player)
	Net.Get("Profile"):FireClient(player, DataService.Public(player))
end

local function buyWorkshop(player: Player, data, id: string): boolean
	local def = Config.GetWorkshop(id)
	local level = def and (data.workshop[id] or 0)
	local cost = def and def.cost[level + 1]
	if not cost then
		return false
	end
	if data.gears < cost then
		notify(player, "Not enough gears! Finish worlds to earn more.", "bad")
		return false
	end
	data.gears -= cost
	data.workshop[id] = level + 1
	notify(player, string.format("%s  ·  level %d", def.name, level + 1), "good")
	return true
end

local actions = {}

function actions.Workshop(player, data, id)
	return buyWorkshop(player, data, id)
end

function actions.Daily(player)
	local gears, day = DataService.ClaimDaily(player)
	if not gears then
		notify(player, "Come back tomorrow for the next gift!", "info")
		return false
	end
	notify(player, string.format("Day %d gift:  +%d gears!", day, gears), "level")
	return true
end

function actions.Goal(player, _, id)
	local gears = DataService.ClaimGoal(player, id)
	if not gears then
		return false
	end
	notify(player, string.format("Goal reached!  +%d gears", gears), "level")
	return true
end

function actions.BuyTrail(player, data, id)
	local def = Config.GetTrail(id)
	if not def or def.vip or data.trails[id] then
		return false
	end
	if data.gears < def.cost then
		notify(player, "Not enough gears for this trail!", "bad")
		return false
	end
	data.gears -= def.cost
	data.trails[id] = true
	data.trail = id
	Cosmetics.Refresh(player)
	notify(player, def.name .. " trail is yours!", "good")
	return true
end

-- id = "" takes the trail off
function actions.Trail(player, data, id)
	local def = Config.GetTrail(id)
	if id ~= "" and not (def and (data.trails[id] or (def.vip and Store.Has(player, "VIP")))) then
		return false
	end
	data.trail = id
	Cosmetics.Refresh(player)
	return true
end

function actions.Setting(_, data, id, value)
	local kind = SETTINGS[id]
	if not kind or type(value) ~= kind then
		return false
	end
	if kind == "number" then
		if value ~= value then
			return false
		end
		value = math.clamp(value, 0, 1)
	end
	data.settings[id] = value
	return true
end

local SAVE = { Workshop = true, Daily = true, Goal = true, BuyTrail = true }

-- onChange(player, action): the server refreshes speed, tags and so on.
function Meta.Start(onChange)
	local last: { [Player]: number } = {}
	Players.PlayerRemoving:Connect(function(player: Player)
		last[player] = nil
	end)
	Net.Get("Meta").OnServerEvent:Connect(function(player: Player, action: any, id: any, value: any)
		local data = DataService.Get(player)
		local fn = type(action) == "string" and actions[action]
		if not data or not fn or (id ~= nil and type(id) ~= "string") then
			return
		end
		if action ~= "Setting" then
			if os.clock() - (last[player] or 0) < 0.08 then
				return
			end
			last[player] = os.clock()
		end
		if fn(player, data, id or "", value) then
			Meta.Send(player)
			onChange(player, action)
			if SAVE[action] then
				task.spawn(DataService.Save, player)
			end
		end
	end)
end

return Meta
