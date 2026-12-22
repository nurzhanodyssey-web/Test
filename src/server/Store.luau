--!nonstrict
-- Robux purchases: game passes (kept forever) and developer products (used at once).
-- A purchase is confirmed to Roblox only after it is saved, so nobody can lose Robux.
local MarketplaceService = game:GetService("MarketplaceService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Net = require(Shared.Net)
local Products = require(Shared.Products)
local DataService = require(script.Parent.DataService)

local Store = {}

local perks: { [Player]: { [string]: boolean } } = {}
local NONE = {}

-- { VIP = true, ... } of the passes this player owns.
function Store.Perks(player: Player)
	return perks[player] or NONE
end

function Store.Has(player: Player, key: string): boolean
	return Store.Perks(player)[key] == true
end

-- opts.onPerks(player): a pass was found or bought
-- opts.onProfile(player): gears changed
-- opts.use[key](player) -> boolean: applies a product inside a world; false = not possible now
function Store.Start(opts)
	local function give(player: Player, key: string)
		local list = perks[player]
		if list and not list[key] then
			list[key] = true
			player:SetAttribute("Pass_" .. key, true) -- the client shows it as owned
			opts.onPerks(player)
		end
	end

	function Store.Load(player: Player)
		perks[player] = {}
		for _, pass in Products.Passes do
			if pass.id ~= 0 then
				task.spawn(function()
					for _ = 1, 3 do
						local ok, owns = pcall(function()
							return MarketplaceService:UserOwnsGamePassAsync(player.UserId, pass.id)
						end)
						if ok then
							if owns then
								give(player, pass.key)
							end
							return
						end
						task.wait(2)
					end
				end)
			end
		end
	end
	Players.PlayerRemoving:Connect(function(player: Player)
		perks[player] = nil
	end)

	MarketplaceService.PromptGamePassPurchaseFinished:Connect(function(player: Player, passId: number, bought: boolean)
		for _, pass in Products.Passes do
			if bought and pass.id == passId and pass.id ~= 0 then
				give(player, pass.key)
				Net.Get("Notify"):FireClient(player, pass.name .. " is active. Thank you!", "level")
			end
		end
	end)

	MarketplaceService.ProcessReceipt = function(info)
		local player = Players:GetPlayerByUserId(info.PlayerId)
		local item = Products.ItemById(info.ProductId)
		if not player or not item then
			return Enum.ProductPurchaseDecision.NotProcessedYet
		end
		local t0 = os.clock()
		while not DataService.Get(player) and os.clock() - t0 < 15 do
			task.wait(0.25)
		end
		local text = nil
		local saved = DataService.GrantOnce(player, tostring(info.PurchaseId), function(data)
			local use = opts.use and opts.use[item.key]
			if use and use(player) then
				text = item.name .. " activated. Thank you!"
				return
			end
			-- gears, or gears of the same price when the item cannot be used right now
			local gears = item.gears or item.price
			data.gears += gears
			text = string.format("+%d gears. Thank you!", gears)
		end)
		if text then
			Net.Get("Notify"):FireClient(player, text, "level")
			opts.onProfile(player)
		end
		return if saved then Enum.ProductPurchaseDecision.PurchaseGranted else Enum.ProductPurchaseDecision.NotProcessedYet
	end
end

return Store
