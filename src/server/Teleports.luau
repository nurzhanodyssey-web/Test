--!nonstrict
-- Moves players to another server of the game: a team into its own new world, or back to the lobby.
local HttpService = game:GetService("HttpService")
local Players = game:GetService("Players")
local TeleportService = game:GetService("TeleportService")

local Teleports = {}

local TRIES = 3
local PATIENCE = 40 -- seconds until a player who is still here gets the controls back

type Trip = { again: { [Player]: number } }
local trips: { [Player]: Trip } = {} -- the latest teleport of every player
local distrust = false
local stay = function(_player: Player, _reason: string) end

-- Roblox opens a closed server for every id that it has not seen yet, there is nothing to wait for.
-- The old way (ask for an access code first) is the reserve in case the new one does not work.
local function ownServer(options: TeleportOptions, id: string, old: boolean)
	local ok = not old and pcall(function()
		(options :: any).ReservedServerId = id
	end)
	if not ok then
		options.ReservedServerAccessCode = (TeleportService:ReserveServerAsync(game.PlaceId))
	end
end

-- A team was sent to a new world but came out in the lobby: use only the old way from now on.
function Teleports.UseOldWay()
	distrust = true
end

-- onStay(player, reason): the teleport did not work, the player is still here.
function Teleports.Start(onStay: (Player, string) -> ())
	stay = onStay
	Players.PlayerRemoving:Connect(function(player)
		trips[player] = nil
	end)
	-- Roblox can give up on one player after the start: two more tries to the same server.
	TeleportService.TeleportInitFailed:Connect(function(player: Player, _result, message, placeId, options)
		local trip = trips[player]
		if not trip then
			return
		end
		local again = (trip.again[player] or 0) + 1
		trip.again[player] = again
		if again <= 2 and placeId and options then
			task.wait(1.5)
			local ok = player.Parent == Players and pcall(function()
				TeleportService:TeleportAsync(placeId, { player }, options)
			end)
			if ok then
				return
			end
		end
		if trips[player] == trip then
			trips[player] = nil
			stay(player, "Teleport failed: " .. tostring(message))
		end
	end)
end

-- newWorld: a server that only this team can enter, otherwise the lobby. Yields until Roblox has
-- started to move everybody who is still in the game.
function Teleports.Send(players: { Player }, newWorld: boolean, data: { [string]: any })
	local trip: Trip = { again = {} }
	for _, p in players do
		trips[p] = trip
	end
	local function present(): { Player }
		local out = {}
		for _, p in players do
			if p.Parent == Players and trips[p] == trip then
				table.insert(out, p)
			end
		end
		return out
	end
	local function giveUp(reason: string)
		for _, p in present() do
			trips[p] = nil
			stay(p, reason)
		end
	end

	local id = HttpService:GenerateGUID(false) -- one id for all tries: the team meets on one server
	for try = 1, TRIES do
		local team = present() -- somebody may have left in the meantime
		if #team == 0 then
			return
		end
		local ok, err = pcall(function()
			local options = Instance.new("TeleportOptions")
			if newWorld then
				ownServer(options, id, distrust or try == TRIES)
				data.team = #team
			end
			options:SetTeleportData(data)
			TeleportService:TeleportAsync(game.PlaceId, team, options)
		end)
		if ok then
			task.delay(PATIENCE, giveUp, "Roblox did not open the other server. Try again!")
			return
		end
		warn("[Teleports] try", try, "failed:", err)
		task.wait(1)
	end
	giveUp("Could not teleport (it works only in the published game). Try again!")
end

return Teleports
