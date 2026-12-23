-- Purchases for Robux: every pass and every item of the real store, on the fake Roblox.
--   lune run tools/test/store
-- The items that work inside a world are used there by: lune run tools/test/world 1 win buy
local process = require("@lune/process")
local roblox = require("@lune/roblox")
local Mock = require("./mock")
local GRANTED = roblox.Enum.ProductPurchaseDecision.PurchaseGranted

local ok = true
local function check(cond, text: string)
	if not cond then
		ok = false
		print("FAIL " .. text)
	end
end

Mock.Setup({ world = false })
Mock.Run(Mock.serverFolder:FindFirstChild("Main"))
Mock.Wait(1)
local Products = Mock.RequireShared("Products")
local store = Mock.game:GetService("MarketplaceService")
local ann, ctx = Mock.AddPlayer("Ann", { id = 501 })
Mock.Wait(2)
local function gears(): number
	local d = Mock.data["CleanRobot_v1"] and Mock.data["CleanRobot_v1"].u_501
	return d and d.gears or 0
end
local function receipt(item, purchase: string, who: number?)
	local result
	Mock.As(Mock.server, function()
		result = Mock.receiptHandler({ PlayerId = who or 501, ProductId = item.id, PurchaseId = purchase, CurrencySpent = item.price, PlaceIdWherePurchased = 1 })
	end)
	Mock.Wait(3)
	return result
end

local seen = {}
for _, list in { Products.Passes, Products.Items } do
	for _, def in list do
		check(def.id > 0 and not seen[def.id], def.key .. " has its own id")
		seen[def.id] = true
	end
end

for i, item in Products.Items do
	local before = gears()
	check(receipt(item, "buy" .. i) == GRANTED, item.key .. " is granted")
	check(gears() == before + (item.gears or item.price), string.format("%s gives gears in the lobby: %d -> %d", item.key, before, gears()))
	local after = gears()
	check(receipt(item, "buy" .. i) == GRANTED and gears() == after, item.key .. ": the same receipt twice pays once")
end
check(receipt(Products.Items[1], "gone", 999) ~= GRANTED, "nothing is confirmed for a player who is not here")

for _, pass in Products.Passes do
	check(not ann:GetAttribute("Pass_" .. pass.key), pass.key .. " is not owned before")
	Mock.As(ctx, function()
		store:PromptGamePassPurchase(ann, pass.id)
	end)
	Mock.Wait(1)
	check(ann:GetAttribute("Pass_" .. pass.key) == true, pass.key .. " works right after the purchase")
end

-- gone and back: the gears and the passes are still there
local before = gears()
Mock.RemovePlayer(ann)
Mock.Wait(1)
for _, pass in Products.Passes do
	Mock.passes[pass.id] = true
end
local again = Mock.AddPlayer("Ann", { id = 501 })
Mock.Wait(3)
check(gears() >= before and before > 0, "the bought gears are saved")
for _, pass in Products.Passes do
	check(again:GetAttribute("Pass_" .. pass.key) == true, pass.key .. " is still owned after coming back")
end
ok = Mock.Summary() and ok
print(if ok then "ALL OK" else "FAILED")
process.exit(if ok then 0 else 1)
