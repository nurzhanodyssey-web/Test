--!nonstrict
-- Robux purchases on the client: real prices, what is owned, purchase prompts.
local MarketplaceService = game:GetService("MarketplaceService")
local Players = game:GetService("Players")

local Shared = game:GetService("ReplicatedStorage"):WaitForChild("Shared")
local Products = require(Shared.Products)

local StoreClient = {}

local player = Players.LocalPlayer
local prices: { [string]: number } = {}

function StoreClient.Owned(key: string): boolean
	return player:GetAttribute("Pass_" .. key) == true
end

-- An item that is not created on Roblox yet cannot be bought.
function StoreClient.Ready(def): boolean
	return def ~= nil and def.id ~= 0
end

function StoreClient.Price(def): number
	return prices[def.key] or def.price
end

-- Asks Roblox for the current prices (they can differ by region); fn() is called when they are known.
function StoreClient.LoadPrices(fn)
	task.spawn(function()
		for kind, list in { [Enum.InfoType.GamePass] = Products.Passes, [Enum.InfoType.Product] = Products.Items } do
			for _, def in list do
				if def.id ~= 0 then
					local ok, info = pcall(function()
						return MarketplaceService:GetProductInfo(def.id, kind)
					end)
					if ok and info and info.PriceInRobux then
						prices[def.key] = info.PriceInRobux
					end
				end
			end
		end
		fn()
	end)
end

function StoreClient.Prompt(def)
	if not StoreClient.Ready(def) then
		return
	end
	if Products.Pass(def.key) then
		if not StoreClient.Owned(def.key) then
			MarketplaceService:PromptGamePassPurchase(player, def.id)
		end
	else
		MarketplaceService:PromptProductPurchase(player, def.id)
	end
end

return StoreClient
