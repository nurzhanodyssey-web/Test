-- Is progress really written down? Slow data store, quick purchases, players who leave at the last
-- moment, a server that closes at once.
--   lune run tools/test/save
local process = require("@lune/process")
local Mock = require("./mock")

Mock.verbose = table.find(process.args, "-v") ~= nil
Mock.Setup({ world = true })
local storage = Mock.game:GetService("ReplicatedStorage")
local ok = true
local function check(cond, text: string)
	if not cond then
		ok = false
		print("FAIL " .. text)
	end
end
local real = os.clock()

Mock.data["CleanRobot_v1"] = {
	u_1 = { gears = 100 },
	u_2 = { gears = 5, xp = 500 },
	u_3 = { gears = 7 },
}
Mock.Players.CharacterAutoLoads = false
Mock.Run(Mock.TestScript([[
	local Net = require(game:GetService("ReplicatedStorage").Shared.Net)
	Net.Create(Net.Names)
	require(game:GetService("ServerScriptService").Server.WorldServer).Start()
]]))
local remotes = storage:FindFirstChild("Remotes")
local function join(id: number)
	local p, ctx = Mock.AddPlayer("Player" .. id, { id = id, joinData = { TeleportData = { team = 3, difficulty = 1 } } })
	Mock.As(ctx, function()
		remotes.Ready:FireServer()
	end)
	return { player = p, ctx = ctx }
end
local function buy(bot, id: string)
	Mock.As(bot.ctx, function()
		remotes.Meta:FireServer("Workshop", id)
	end)
end
local function saved(id: number)
	return Mock.data["CleanRobot_v1"]["u_" .. id]
end

local anna, ben, carl = join(1), join(2), join(3)
Mock.Until(function()
	return Mock.Attr("Phase") == "Clean"
end, 160)
check(Mock.Attr("Phase") == "Clean", "the team is cleaning")
check(Mock.Attr("TeamHave") == 3, "three players")

-- 1. three quick purchases while the data store is slow: the last state must win
Mock.dataDelay = 1.5
buy(anna, "Power")
Mock.Wait(0.1)
buy(anna, "Coins")
Mock.Wait(0.1)
buy(anna, "Run")
Mock.Wait(5)
local a = saved(1)
check(a.gears == 100 - 3 - 3 - 2, "all three purchases are paid: " .. tostring(a.gears))
check(a.workshop.Power == 1 and a.workshop.Coins == 1 and a.workshop.Run == 1, "all three purchases are saved")

-- 2. a teammate leaves, whatever the order of events: the others stay a team of two, then one
local function dirt(): number
	local hp = 0
	for _, p in Mock.workspace.World.Dirt:GetChildren() do
		hp += p:GetAttribute("HP") or 0
	end
	return hp
end
local before = dirt()
Mock.RemovePlayer(carl.player, true)
Mock.Wait(0.2)
check(Mock.Attr("TeamHave") == 2, "two players are left: " .. tostring(Mock.Attr("TeamHave")))
check(math.abs(dirt() / before - 1.8 / 2.6) < 0.01, "dirt for two players: " .. dirt() / before)
Mock.RemovePlayer(anna.player)
Mock.Wait(0.2)
check(Mock.Attr("TeamHave") == 1, "one player is left: " .. tostring(Mock.Attr("TeamHave")))
check(math.abs(dirt() / before - 1 / 2.6) < 0.01, "dirt for one player: " .. dirt() / before)

-- 3. the last player buys something, changes a setting (not written at once) and leaves while the
-- purchase is still on its way to the data store; the server closes right after that
buy(ben, "Power")
Mock.Wait(0.2)
Mock.As(ben.ctx, function()
	remotes.Meta:FireServer("Setting", "music", 0.3)
end)
Mock.Wait(0.2)
check(saved(2).gears == 5, "the purchase is still on its way")
Mock.RemovePlayer(ben.player, true)
local seconds = Mock.Close()
local b = saved(2) -- nothing runs any more: only what is in the data store now counts
check(b.gears == 2 and b.workshop.Power == 1, "the last purchase survived the closing: " .. tostring(b.gears))
check(b.settings.music == 0.3, "the last setting survived the closing")
check(seconds > 1 and seconds < 10, string.format("closing took %.1f s", seconds))

ok = Mock.Summary() and ok
print(string.format("%s  (%.0f s of real time)", if ok then "ALL OK" else "FAILED", os.clock() - real))
process.exit(if ok then 0 else 1)
