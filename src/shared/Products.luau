--!nonstrict
-- Everything sold for Robux. An item with id = 0 does not exist on Roblox yet and is not shown.
-- tools/create-products.ps1 creates the items on the Creator Dashboard and fills in the ids.
local Products = {}

-- Game passes: bought once, kept forever.
Products.Passes = {
	{ key = "VIP", id = 2129277146, price = 199, name = "VIP", desc = "+20% coins, +20% gears, golden name and the Royal trail" },
	{ key = "DoubleCoins", id = 2130253266, price = 249, name = "x2 Coins", desc = "Twice as many coins in every world, forever" },
	{ key = "DoubleGears", id = 2132425106, price = 299, name = "x2 Gears", desc = "Twice as many gears at the end of every world" },
	{ key = "DroneSquad", id = 2132454793, price = 149, name = "Drone Squad", desc = "Start every world with 2 cleaning drones" },
	{ key = "AutoClean", id = 2128729328, price = 99, name = "Auto Clean", desc = "Your tool scrubs the nearest dirt by itself" },
}

-- Developer products: can be bought again and again.
Products.Items = {
	{ key = "Gears25", id = 3750352366, price = 25, name = "25 Gears", desc = "A handful of gears for the workshop", gears = 25 },
	{ key = "Gears100", id = 3750352391, price = 79, name = "100 Gears", desc = "A box of gears: 20% cheaper", gears = 100 },
	{ key = "Gears300", id = 3750352424, price = 199, name = "300 Gears", desc = "A crate of gears: 33% cheaper", gears = 300 },
	{ key = "CoinBoost", id = 3750352469, price = 59, name = "Team Coin Boost", desc = "x2 coins for your whole team for 10 minutes", world = "Clean" },
	{ key = "CleanZone", id = 3750352498, price = 49, name = "Clean This Zone", desc = "A foam bomb cleans the current zone at once", world = "Clean" },
	{ key = "RepairGiant", id = 3750352520, price = 39, name = "Repair the Giant", desc = "Gives your giant half of its health back", world = "Boss" },
}

function Products.Pass(key: string)
	for _, p in Products.Passes do
		if p.key == key then
			return p
		end
	end
	return nil
end

function Products.Item(key: string)
	for _, p in Products.Items do
		if p.key == key then
			return p
		end
	end
	return nil
end

function Products.ItemById(id: number)
	for _, p in Products.Items do
		if p.id == id and id ~= 0 then
			return p
		end
	end
	return nil
end

return Products
