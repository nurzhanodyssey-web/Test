-- A tiny fake Roblox for Lune: builds the DataModel from src/ like Rojo does and runs the real
-- server and client scripts in virtual time, with fake players, remotes, data stores, tweens,
-- lifts and teleports. Wrong property / enum / child names fail here just like in Roblox.
-- Everything lives in one DataModel (no replication), so it finds script errors, not network ones.
local fs = require("@lune/fs")
local luau = require("@lune/luau")
local process = require("@lune/process")
local roblox = require("@lune/roblox")

local Mock = { now = 0, errors = {}, warnings = {}, output = {}, teleports = {}, teleportTries = {}, reserved = 0, verbose = false }

local root = string.gsub(string.gsub(process.cwd, "\\", "/"), "/$", "")
local CF = require("./cframe")
local V3, V2 = roblox.Vector3, roblox.Vector2
local rawNew = roblox.Instance.new

local game = rawNew("DataModel")
local function service(name: string)
	return game:GetService(name)
end
local workspace = service("Workspace")
local Players = service("Players")
Mock.game, Mock.workspace, Mock.Players = game, workspace, Players

------------------------------------------------------------------------
-- Contexts: the server and one per client
------------------------------------------------------------------------
local server = { kind = "server", name = "server", modules = {} }
Mock.server = server
Mock.clients = {}
local current = server
local threadCtx = setmetatable({}, { __mode = "k" })

local function switch(ctx)
	if current ~= ctx then
		current = ctx
		if ctx.player then
			Players.LocalPlayer = ctx.player
		end
	end
end

local function report(ctx, err, thread)
	local text = string.format("[%.1fs %s] %s", Mock.now, ctx.name, tostring(err))
	local trace = debug.traceback(thread)
	text ..= "\n    " .. string.gsub(string.gsub(trace, "^%s+", ""), "\n", "\n    ")
	Mock.errorCount = (Mock.errorCount or 0) + 1
	local key = string.sub(tostring(err), 1, 160)
	Mock.seen = Mock.seen or {}
	if not Mock.seen[key] then
		Mock.seen[key] = true
		table.insert(Mock.errors, text)
		print("ERROR " .. text)
	end
end

------------------------------------------------------------------------
-- Scheduler (virtual time)
------------------------------------------------------------------------
local queue = {}
local sequence = 0
local cancelled = setmetatable({}, { __mode = "k" })

local function resume(thread, ctx, ...)
	if cancelled[thread] then
		return
	end
	local prev = current
	switch(ctx)
	threadCtx[thread] = ctx
	local ok, err = coroutine.resume(thread, ...)
	switch(prev)
	if not ok then
		report(ctx, err, thread)
	end
end

local function schedule(at: number, thread, ctx, ...)
	sequence += 1
	table.insert(queue, { at = at, seq = sequence, thread = thread, ctx = ctx, args = table.pack(...) })
end

local function toThread(f)
	return if type(f) == "thread" then f else coroutine.create(f)
end

local task = {}
function task.spawn(f, ...)
	local th = toThread(f)
	resume(th, threadCtx[th] or current, ...)
	return th
end
function task.defer(f, ...)
	local th = toThread(f)
	schedule(Mock.now, th, threadCtx[th] or current, ...)
	return th
end
function task.delay(t, f, ...)
	local th = toThread(f)
	schedule(Mock.now + math.max(t or 0, 0), th, threadCtx[th] or current, ...)
	return th
end
function task.wait(t)
	local start = Mock.now
	schedule(Mock.now + math.max(t or 0, 1 / 60), coroutine.running(), current)
	coroutine.yield()
	return Mock.now - start
end
function task.cancel(th)
	cancelled[th] = true
end
function task.synchronize() end
function task.desynchronize() end
Mock.task = task

------------------------------------------------------------------------
-- Signals
------------------------------------------------------------------------
local Signal = {}
Signal.__index = Signal
local function newSignal(name: string)
	return setmetatable({ name = name, list = {}, waiting = {} }, Signal)
end
function Signal:Connect(fn)
	assert(type(fn) == "function", "Connect needs a function for " .. self.name)
	local c = { Connected = true, fn = fn, ctx = current }
	local signal = self
	function c:Disconnect()
		c.Connected = false
		local i = table.find(signal.list, c)
		if i then
			table.remove(signal.list, i)
		end
	end
	table.insert(self.list, c)
	return c
end
function Signal:Once(fn)
	local c
	c = self:Connect(function(...)
		c:Disconnect()
		fn(...)
	end)
	return c
end
function Signal:Wait()
	table.insert(self.waiting, { coroutine.running(), current })
	return coroutine.yield()
end
Mock.profile = nil -- set to {} to measure the real time of every event handler
function Signal:Fire(...)
	for _, c in table.clone(self.list) do
		if c.Connected then
			if Mock.profile then
				local t0 = os.clock()
				resume(coroutine.create(c.fn), c.ctx, ...)
				local file, at = debug.info(c.fn, "sl")
				local k = string.format("%s:%d", tostring(file), at or 0)
				Mock.profile[k] = (Mock.profile[k] or 0) + os.clock() - t0
			else
				resume(coroutine.create(c.fn), c.ctx, ...)
			end
		end
	end
	local waiting = self.waiting
	if #waiting > 0 then
		self.waiting = {}
		for _, w in waiting do
			resume(w[1], w[2], ...)
		end
	end
end
Mock.Signal = newSignal

local store = {} -- [instance] = { [name] = signal }
local function signalOf(inst, name: string)
	local s = store[inst]
	if not s then
		s = {}
		store[inst] = s
	end
	if not s[name] then
		s[name] = newSignal(name)
	end
	return s[name]
end
Mock.SignalOf = signalOf
function Mock.Fire(inst, name: string, ...)
	local s = store[inst]
	if s and s[name] then
		s[name]:Fire(...)
	end
end
local function clientKey(name: string): string
	return name .. "@" .. (if current.player then tostring(current.player.UserId) else "0")
end

local function events(class: string, names: { string }, perClient: boolean?)
	for _, n in names do
		roblox.implementProperty(class, n, function(self)
			return signalOf(self, if perClient then clientKey(n) else n)
		end, function()
			error(n .. " cannot be assigned")
		end)
	end
end
local function method(class: string, name: string, fn)
	roblox.implementMethod(class, name, fn)
end

events("Instance", { "ChildAdded", "ChildRemoved", "DescendantAdded", "DescendantRemoving", "AncestryChanged", "Changed", "AttributeChanged", "Destroying" })
events("BasePart", { "Touched", "TouchEnded" })
events("Players", { "PlayerAdded", "PlayerRemoving" })
events("Player", { "CharacterAdded", "CharacterRemoving", "Chatted", "Idled", "CharacterAppearanceLoaded" })
events("Humanoid", { "Died", "HealthChanged", "StateChanged", "Running", "Jumping", "MoveToFinished", "Seated" })
events("RunService", { "Heartbeat", "Stepped", "RenderStepped", "PreRender", "PreAnimation", "PreSimulation", "PostSimulation" })
events("RemoteEvent", { "OnServerEvent" })
events("RemoteEvent", { "OnClientEvent" }, true)
events("BindableEvent", { "Event" })
events("GuiObject", { "MouseEnter", "MouseLeave", "MouseMoved", "InputBegan", "InputEnded", "InputChanged", "SelectionGained", "SelectionLost" })
events("GuiButton", { "Activated", "MouseButton1Click", "MouseButton1Down", "MouseButton1Up", "MouseButton2Click" })
events("TextBox", { "FocusLost", "Focused" })
events("ProximityPrompt", { "Triggered", "TriggerEnded", "PromptShown", "PromptHidden", "PromptButtonHoldBegan", "PromptButtonHoldEnded" })
events("ProximityPromptService", { "PromptShown", "PromptHidden", "PromptTriggered" }, true)
events("UserInputService", { "InputBegan", "InputEnded", "InputChanged", "LastInputTypeChanged", "TouchTap", "TouchStarted", "TouchEnded", "TouchMoved", "JumpRequest", "WindowFocused", "WindowFocusReleased" }, true)
events("TeleportService", { "TeleportInitFailed", "LocalPlayerArrivedFromTeleport" })
events("MarketplaceService", { "PromptGamePassPurchaseFinished", "PromptProductPurchaseFinished", "PromptPurchaseFinished" })
events("Sound", { "Ended", "Loaded", "Played", "Stopped", "DidLoop" })
events("Tween", { "Completed" })
events("ClickDetector", { "MouseClick" })
events("TextChatService", { "MessageReceived" })
events("GuiService", { "MenuOpened", "MenuClosed" })

-- Property / attribute change signals: polled once per step
local watched = {}
local function watch(inst, name: string, read)
	local s = signalOf(inst, name)
	if not watched[s] then
		watched[s] = { inst = inst, read = read, last = read() }
	end
	return s
end
method("Instance", "GetAttributeChangedSignal", function(self, name)
	return watch(self, "attr:" .. name, function()
		return self:GetAttribute(name)
	end)
end)
method("Instance", "GetPropertyChangedSignal", function(self, name)
	local ok, err = pcall(function()
		return self[name]
	end)
	if not ok and not string.find(tostring(err), "missing default") then
		error(string.format("%s has no property %s", self.ClassName, name))
	end
	return watch(self, "prop:" .. name, function()
		local ok2, v = pcall(function()
			return self[name]
		end)
		return if ok2 then v else nil
	end)
end)
local function pollWatched()
	for s, w in watched do
		local v = w.read()
		if v ~= w.last then
			w.last = v
			s:Fire()
		end
	end
end

------------------------------------------------------------------------
-- Instance helpers that Lune does not have
------------------------------------------------------------------------
method("Instance", "WaitForChild", function(self, name, timeout)
	local t0 = Mock.now
	while true do
		local c = self:FindFirstChild(name)
		if c then
			return c
		end
		if timeout and Mock.now - t0 >= timeout then
			return nil
		end
		if Mock.now - t0 > 120 then
			error(string.format("infinite yield: %s:WaitForChild(%q)", self:GetFullName(), name))
		end
		task.wait(0.05)
	end
end)
method("Instance", "FindFirstChildWhichIsA", function(self, class, recursive)
	for _, c in if recursive then self:GetDescendants() else self:GetChildren() do
		if c:IsA(class) then
			return c
		end
	end
	return nil
end)
method("Instance", "GetActor", function()
	return nil
end)

local function basePart(model)
	return model.PrimaryPart or model:FindFirstChildWhichIsA("BasePart", true)
end
method("Model", "GetPivot", function(self)
	local p = basePart(self)
	return if p then p.CFrame else CF.new()
end)
method("Model", "PivotTo", function(self, cf)
	local p = basePart(self)
	if not p then
		return
	end
	local from = p.CFrame:Inverse()
	for _, d in self:GetDescendants() do
		if d:IsA("BasePart") then
			d.CFrame = cf * (from * d.CFrame)
		end
	end
end)
method("Model", "GetExtentsSize", function(self)
	local _, size = self:GetBoundingBox()
	return size
end)
method("Model", "GetBoundingBox", function(self)
	local lo, hi = V3.new(math.huge, math.huge, math.huge), V3.new(-math.huge, -math.huge, -math.huge)
	for _, d in self:GetDescendants() do
		if d:IsA("BasePart") then
			local r = d.Size.Magnitude / 2
			lo = lo:Min(d.CFrame.Position - V3.new(r, r, r))
			hi = hi:Max(d.CFrame.Position + V3.new(r, r, r))
		end
	end
	return CF.new((lo + hi) / 2), hi - lo
end)
method("BasePart", "GetPivot", function(self)
	return self.CFrame
end)
method("BasePart", "PivotTo", function(self, cf)
	self.CFrame = cf
end)
method("BasePart", "SetNetworkOwner", function(self)
	assert(self:IsDescendantOf(workspace), "SetNetworkOwner: part is not in the Workspace")
	assert(not self.Anchored, "SetNetworkOwner: part is anchored")
end)
method("BasePart", "ApplyImpulse", function(self, v)
	assert(typeof(v) == "Vector3")
	self:SetAttribute("MockImpulse", v)
end)
method("BasePart", "GetMass", function()
	return 10
end)

------------------------------------------------------------------------
-- Workspace
------------------------------------------------------------------------
method("Workspace", "GetServerTimeNow", function()
	return 1000000 + Mock.now
end)
method("Workspace", "BulkMoveTo", function(_, parts, cframes, mode)
	assert(#parts == #cframes, "BulkMoveTo: different list lengths")
	assert(mode == nil or typeof(mode) == "EnumItem")
	if Mock.skipMoves then
		return
	end
	for i, p in parts do
		p.CFrame = cframes[i]
	end
end)

local function rayPart(p, origin, dir)
	local cf, size = p.CFrame, p.Size
	local o = cf:PointToObjectSpace(origin)
	local d = cf:VectorToObjectSpace(dir)
	if p:IsA("Part") and p.Shape == roblox.Enum.PartType.Ball then
		local r = math.min(size.X, size.Y, size.Z) / 2
		local a, b, c = d:Dot(d), 2 * o:Dot(d), o:Dot(o) - r * r
		local disc = b * b - 4 * a * c
		if disc < 0 then
			return nil
		end
		local t = (-b - math.sqrt(disc)) / (2 * a)
		return if t >= 0 and t <= 1 then t else nil, V3.new(0, 1, 0)
	end
	local t0, t1 = 0, 1
	local normal = V3.new(0, 1, 0)
	for _, axis in { "X", "Y", "Z" } do
		local h = size[axis] / 2
		if math.abs(d[axis]) < 1e-9 then
			if math.abs(o[axis]) > h then
				return nil
			end
		else
			local ta, tb = (-h - o[axis]) / d[axis], (h - o[axis]) / d[axis]
			local s = -1
			if ta > tb then
				ta, tb = tb, ta
				s = 1
			end
			if ta > t0 then
				t0 = ta
				normal = cf:VectorToWorldSpace(V3.new(axis == "X" and s or 0, axis == "Y" and s or 0, axis == "Z" and s or 0))
			end
			t1 = math.min(t1, tb)
			if t0 > t1 then
				return nil
			end
		end
	end
	return if t0 > 0 then t0 else nil, normal
end
method("Workspace", "Raycast", function(self, origin, dir, params)
	assert(typeof(origin) == "Vector3" and typeof(dir) == "Vector3", "Raycast needs Vector3 origin and direction")
	local include = params and params.FilterType == roblox.Enum.RaycastFilterType.Include
	local list = {}
	if include then
		for _, r in params.FilterDescendantsInstances do
			if r:IsA("BasePart") then
				table.insert(list, r)
			end
			for _, d in r:GetDescendants() do
				table.insert(list, d)
			end
		end
	else
		list = self:GetDescendants()
	end
	local best, bestT, bestN = nil, math.huge, nil
	for _, p in list do
		if p:IsA("BasePart") and p.CanQuery then
			local skip = false
			if not include and params then
				for _, r in params.FilterDescendantsInstances do
					if p == r or p:IsDescendantOf(r) then
						skip = true
					end
				end
			end
			if not skip then
				local t, n = rayPart(p, origin, dir)
				if t and t < bestT then
					best, bestT, bestN = p, t, n
				end
			end
		end
	end
	if not best then
		return nil
	end
	return { Instance = best, Position = origin + dir * bestT, Distance = dir.Magnitude * bestT, Normal = bestN, Material = best.Material }
end)
method("Workspace", "GetPartBoundsInBox", function()
	return {}
end)

------------------------------------------------------------------------
-- Services
------------------------------------------------------------------------
local RunService = service("RunService")
method("RunService", "IsServer", function()
	return current.kind == "server"
end)
method("RunService", "IsClient", function()
	return current.kind == "client"
end)
method("RunService", "IsStudio", function()
	return Mock.studio == true
end)
method("RunService", "IsRunning", function()
	return true
end)
local renderSteps = {}
method("RunService", "BindToRenderStep", function(_, name, priority, fn)
	assert(type(priority) == "number", "BindToRenderStep: priority must be a number")
	renderSteps[name .. "@" .. current.name] = { fn = fn, ctx = current, priority = priority }
end)
method("RunService", "UnbindFromRenderStep", function(_, name)
	renderSteps[name .. "@" .. current.name] = nil
end)

method("Players", "GetPlayers", function(self)
	local out = {}
	for _, c in self:GetChildren() do
		if c:IsA("Player") then
			table.insert(out, c)
		end
	end
	return out
end)
method("Players", "GetPlayerByUserId", function(self, id)
	for _, p in self:GetPlayers() do
		if p.UserId == id then
			return p
		end
	end
	return nil
end)
method("Players", "GetPlayerFromCharacter", function(self, character)
	for _, c in self:GetChildren() do
		if c:IsA("Player") and c.Character == character then
			return c
		end
	end
	return nil
end)
method("Players", "GetNameFromUserIdAsync", function(_, id)
	task.wait(0.05)
	return "User" .. id
end)
method("Players", "GetUserThumbnailAsync", function()
	task.wait(0.05)
	return "rbxasset://textures/ui/GuiImagePlaceholder.png", true
end)

local characters = {}
local function buildCharacter(player)
	local m = rawNew("Model")
	m.Name = player.Name
	local spawn = nil
	for _, d in workspace:GetDescendants() do
		if d:IsA("SpawnLocation") and d.Enabled then
			spawn = d
		end
	end
	local at = (if spawn then spawn.CFrame.Position else V3.new(0, 0, 0)) + V3.new((player.UserId % 5) * 2 - 4, 3.5, 0)
	local function part(name, size, offset)
		local p = rawNew("Part")
		p.Name = name
		p.Size = size
		p.CFrame = CF.new(at + offset)
		p.Parent = m
		return p
	end
	local hrp = part("HumanoidRootPart", V3.new(2, 2, 1), V3.new(0, 0, 0))
	part("UpperTorso", V3.new(2, 2, 1), V3.new(0, 0, 0))
	part("Head", V3.new(1.2, 1.2, 1.2), V3.new(0, 1.6, 0))
	part("RightHand", V3.new(0.6, 0.6, 0.6), V3.new(1.4, -1, 0))
	part("LeftHand", V3.new(0.6, 0.6, 0.6), V3.new(-1.4, -1, 0))
	part("LeftFoot", V3.new(0.9, 0.3, 1), V3.new(-0.5, -2.85, 0))
	part("RightFoot", V3.new(0.9, 0.3, 1), V3.new(0.5, -2.85, 0))
	part("LeftUpperLeg", V3.new(0.95, 1.7, 0.95), V3.new(-0.5, -1.85, 0))
	part("RightUpperLeg", V3.new(0.95, 1.7, 0.95), V3.new(0.5, -1.85, 0))
	part("LeftUpperArm", V3.new(0.9, 1.6, 0.9), V3.new(-1.45, 0.15, 0))
	part("RightUpperArm", V3.new(0.9, 1.6, 0.9), V3.new(1.45, 0.15, 0))
	local ra = rawNew("Attachment")
	ra.Name = "RootAttachment"
	ra.Parent = hrp
	m.PrimaryPart = hrp
	local h = Mock.new("Humanoid")
	h.HipHeight = 2
	rawNew("Animator").Parent = h
	h.Parent = m
	return m, hrp, h
end
method("Player", "LoadCharacter", function(self)
	assert(current.kind == "server", "LoadCharacter is server only")
	if self.Character then
		self.Character:Destroy()
	end
	local m, hrp, h = buildCharacter(self)
	m.Parent = workspace
	self.Character = m
	characters[self] = { model = m, root = hrp, hum = h, vy = 0 }
	Mock.Fire(self, "CharacterAdded", m)
end)
method("Player", "LoadCharacterAsync", function(self)
	self:LoadCharacter()
end)
method("Player", "GetJoinData", function(self)
	return (Mock.joinData and Mock.joinData[self]) or {}
end)
method("Player", "IsFriendsWithAsync", function(_, id)
	task.wait(0.05)
	return Mock.friends == true or (type(Mock.friends) == "table" and Mock.friends[id] == true)
end)
method("Player", "IsFriendsWith", function(self, id)
	return self:IsFriendsWithAsync(id)
end)
method("Player", "Kick", function(self, reason)
	table.insert(Mock.output, "kick " .. self.Name .. " " .. tostring(reason))
end)
method("Player", "GetNetworkPing", function()
	return 0.05
end)
method("Player", "GetMouse", function()
	error("use UserInputService instead of GetMouse")
end)

method("Humanoid", "TakeDamage", function(self, n)
	self.Health = math.max(0, self.Health - n)
end)
method("Humanoid", "MoveTo", function(self, pos)
	self:SetAttribute("MockMoveTo", pos)
end)
method("Humanoid", "Move", function() end)
method("Animator", "LoadAnimation", function(_, animation)
	assert(animation:IsA("Animation") and string.match(animation.AnimationId, "^rbxassetid://%d+$"), "LoadAnimation needs an Animation")
	local track = { IsPlaying = false, Looped = false }
	function track:Play()
		self.IsPlaying = true
		self.count = (self.count or 0) + 1
		Mock.animations = (Mock.animations or 0) + 1
	end
	function track:Stop()
		self.IsPlaying = false
	end
	function track:AdjustSpeed(speed)
		assert(type(speed) == "number")
	end
	return track
end)
method("Humanoid", "ChangeState", function(_, s)
	assert(typeof(s) == "EnumItem")
end)
method("Humanoid", "GetState", function()
	return roblox.Enum.HumanoidStateType.Running
end)

local serializable = { ["nil"] = true, boolean = true, number = true, string = true, Instance = true, Vector3 = true, Vector2 = true, CFrame = true, Color3 = true, EnumItem = true, UDim2 = true, buffer = true }
local function pass(v, path: string)
	local t = typeof(v)
	if t == "table" then
		assert(getmetatable(v) == nil, "remote argument has a metatable at " .. path)
		local out, strings, numbers = {}, 0, 0
		for k, x in v do
			if type(k) == "string" then
				strings += 1
			elseif type(k) == "number" then
				numbers += 1
			else
				error("remote argument has a " .. typeof(k) .. " key at " .. path)
			end
			out[k] = pass(x, path .. "." .. tostring(k))
		end
		assert(strings == 0 or numbers == 0, "remote argument mixes string and number keys at " .. path)
		if numbers > 0 then
			assert(#v == numbers, "remote argument is an array with holes at " .. path)
		end
		return out
	end
	assert(serializable[t], "cannot send a " .. t .. " through a remote at " .. path)
	return v
end
local function passAll(name: string, ...)
	local args = table.pack(...)
	for i = 1, args.n do
		args[i] = pass(args[i], name .. "#" .. i)
	end
	return args
end
Mock.remoteLog = {}
local function logRemote(kind: string, name: string)
	local k = kind .. " " .. name
	Mock.remoteLog[k] = (Mock.remoteLog[k] or 0) + 1
end
method("RemoteEvent", "FireServer", function(self, ...)
	assert(current.kind == "client", "FireServer from the server")
	logRemote("c->s", self.Name)
	local args = passAll(self.Name, ...)
	local player = current.player
	local th = coroutine.create(function()
		signalOf(self, "OnServerEvent"):Fire(player, table.unpack(args, 1, args.n))
	end)
	schedule(Mock.now + 0.03, th, server)
end)
local function toClient(self, player, args)
	assert(typeof(player) == "Instance" and player:IsA("Player"), self.Name .. ":FireClient needs a player")
	schedule(
		Mock.now + 0.03,
		coroutine.create(function()
			signalOf(self, "OnClientEvent@" .. player.UserId):Fire(table.unpack(args, 1, args.n))
		end),
		server
	)
end
method("RemoteEvent", "FireClient", function(self, player, ...)
	assert(current.kind == "server", "FireClient from a client")
	logRemote("s->c", self.Name)
	toClient(self, player, passAll(self.Name, ...))
end)
method("RemoteEvent", "FireAllClients", function(self, ...)
	assert(current.kind == "server", "FireAllClients from a client")
	logRemote("s->all", self.Name)
	local args = passAll(self.Name, ...)
	for _, p in Players:GetPlayers() do
		toClient(self, p, args)
	end
end)
method("BindableEvent", "Fire", function(self, ...)
	signalOf(self, "Event"):Fire(...)
end)

-- Tweens
local tweens = {}
local function lerpValue(a, b, k: number)
	local t = typeof(a)
	if t == "number" then
		return a + (b - a) * k
	elseif t == "Vector3" or t == "CFrame" or t == "Color3" or t == "Vector2" or t == "UDim2" then
		return a:Lerp(b, k)
	end
	return if k >= 1 then b else a
end
method("TweenService", "Create", function(_, inst, info, props)
	assert(typeof(inst) == "Instance", "TweenService:Create needs an instance")
	assert(type(info) == "table" and info.Time, "TweenService:Create needs a TweenInfo")
	for k, v in props do
		local now = inst[k]
		assert(typeof(now) == typeof(v), string.format("tween %s.%s: %s -> %s", inst.ClassName, k, typeof(now), typeof(v)))
	end
	local tw = rawNew("Tween")
	local state = { inst = inst, info = info, props = props, tween = tw }
	store[tw] = { __state = state }
	return tw
end)
method("Tween", "Play", function(self)
	local s = store[self].__state
	s.from = {}
	for k in s.props do
		s.from[k] = s.inst[k]
	end
	s.t0 = Mock.now + (s.info.DelayTime or 0)
	tweens[self] = s
end)
method("Tween", "Cancel", function(self)
	tweens[self] = nil
end)
method("Tween", "Pause", function(self)
	tweens[self] = nil
end)
local function stepTweens()
	for tw, s in tweens do
		local length = math.max(s.info.Time, 1e-6)
		local k = (Mock.now - s.t0) / length
		if k >= 0 then
			local cycles = s.info.RepeatCount
			local reverses = s.info.Reverses
			local done = k >= 1 and cycles == 0 and not reverses
			local x = if done then 1 else k % 1
			if reverses then
				x = if math.floor(k) % 2 == 0 then k % 1 else 1 - k % 1
				done = cycles >= 0 and k >= 2 * (cycles + 1)
			elseif cycles > 0 and k >= cycles + 1 then
				done, x = true, 1
			end
			local ok = pcall(function()
				for name, target in s.props do
					s.inst[name] = if done and not reverses then target else lerpValue(s.from[name], target, x)
				end
			end)
			if done or not ok then
				tweens[tw] = nil
				Mock.Fire(tw, "Completed", roblox.Enum.PlaybackState.Completed)
			end
		end
	end
end
method("TweenService", "GetValue", function(_, a)
	return math.clamp(a, 0, 1)
end)

-- Data stores (memory)
Mock.data = {}
Mock.dataDelay = 0.1 -- seconds a data store needs for an answer
local function dataStore(name: string)
	Mock.data[name] = Mock.data[name] or {}
	local d = Mock.data[name]
	local function copy(v)
		if type(v) ~= "table" then
			return v
		end
		local out = {}
		for k, x in v do
			assert(type(k) == "string" or type(k) == "number", "data store: bad key type " .. typeof(k))
			assert(type(x) ~= "userdata" and type(x) ~= "function", "data store: cannot save a " .. typeof(x))
			out[k] = copy(x)
		end
		return out
	end
	local s = {}
	local function busy()
		task.wait(Mock.dataDelay)
		if Mock.dataDown then
			error("502: API Services rejected request")
		end
	end
	function s:GetAsync(k)
		assert(type(k) == "string")
		busy()
		return copy(d[k])
	end
	function s:SetAsync(k, v)
		assert(type(k) == "string")
		busy()
		d[k] = copy(v)
	end
	function s:UpdateAsync(k, fn)
		busy()
		local v = fn(copy(d[k]))
		if v ~= nil then
			d[k] = copy(v)
		end
		return v
	end
	function s:GetSortedAsync(_, count)
		busy()
		local list = {}
		for k, v in d do
			table.insert(list, { key = k, value = v })
		end
		table.sort(list, function(a, b)
			return a.value > b.value
		end)
		while #list > count do
			table.remove(list)
		end
		return {
			GetCurrentPage = function()
				return list
			end,
		}
	end
	return s
end
method("DataStoreService", "GetDataStore", function(_, name)
	return dataStore(name)
end)
method("DataStoreService", "GetOrderedDataStore", function(_, name)
	return dataStore("ordered:" .. name)
end)

-- Teleports, shop, misc
local function reserve()
	task.wait(0.4)
	Mock.reserved += 1
	return "code" .. Mock.reserved, "server" .. Mock.reserved
end
method("TeleportService", "ReserveServer", reserve)
method("TeleportService", "ReserveServerAsync", reserve)
local worlds = {}
roblox.implementProperty("TeleportOptions", "ReservedServerId", function(self)
	return worlds[self] or ""
end, function(self, id)
	assert(not Mock.oldRoblox, "ReservedServerId is not a valid member of TeleportOptions")
	assert(type(id) == "string" and not string.find(id, "[{}]"), "ReservedServerId: a plain id is needed")
	worlds[self] = id
end)
-- Mock.teleportTries: every call, Mock.teleports: the calls that worked.
-- world: the id of the new server, code: the access code of the old way, neither: a public server.
method("TeleportService", "TeleportAsync", function(_, placeId, list, options)
	assert(current.kind == "server", "TeleportAsync is server only")
	assert(type(placeId) == "number" and #list > 0)
	for _, p in list do
		assert(p:IsA("Player") and p.Parent == Players, "TeleportAsync: player is gone")
	end
	local try = { at = Mock.now, players = table.clone(list) }
	if options then
		local world, code = options.ReservedServerId, options.ReservedServerAccessCode
		assert(world == "" or code == "", "TeleportAsync: Incompatible Parameters")
		try.world = if world ~= "" then world else nil
		try.code = if code ~= "" then code else nil
		try.data = options:GetTeleportData()
	end
	table.insert(Mock.teleportTries, try)
	task.wait(0.2)
	if Mock.teleportFails and Mock.teleportFails > 0 then
		Mock.teleportFails -= 1
		error("TeleportAsync failed (test)")
	end
	table.insert(Mock.teleports, try)
end)
method("TeleportService", "SetTeleportGui", function(_, gui)
	assert(current.kind == "client" and gui:IsA("ScreenGui"))
end)
method("TeleportService", "GetLocalPlayerTeleportData", function()
	return Mock.localTeleportData
end)
method("TeleportService", "GetArrivingTeleportGui", function()
	return nil
end)
local teleportData = {}
method("TeleportOptions", "SetTeleportData", function(self, v)
	teleportData[self] = pass(v, "TeleportData")
end)
method("TeleportOptions", "GetTeleportData", function(self)
	return teleportData[self]
end)

Mock.passes = {} -- [passId] = true: everybody owns it
Mock.products = {}
method("MarketplaceService", "UserOwnsGamePassAsync", function(_, userId, passId)
	assert(type(userId) == "number" and type(passId) == "number")
	task.wait(0.05)
	return Mock.passes[passId] == true
end)
method("MarketplaceService", "PromptGamePassPurchase", function(_, player, passId)
	assert(player:IsA("Player") and type(passId) == "number")
	table.insert(Mock.output, "prompt pass " .. passId)
	local th = coroutine.create(function()
		signalOf(service("MarketplaceService"), "PromptGamePassPurchaseFinished"):Fire(player, passId, true)
	end)
	schedule(Mock.now + 0.5, th, server)
end)
method("MarketplaceService", "PromptProductPurchase", function(_, player, productId)
	assert(player:IsA("Player") and type(productId) == "number")
	table.insert(Mock.output, "prompt product " .. productId)
	Mock.purchases = (Mock.purchases or 0) + 1
	local id = "purchase" .. Mock.purchases
	local th = coroutine.create(function()
		local fn = Mock.receiptHandler
		assert(fn, "ProcessReceipt was never set")
		local result = fn({ PlayerId = player.UserId, ProductId = productId, PurchaseId = id, CurrencySpent = 1, PlaceIdWherePurchased = 1 })
		assert(typeof(result) == "EnumItem", "ProcessReceipt must return an EnumItem")
		table.insert(Mock.output, "receipt " .. productId .. " " .. result.Name)
	end)
	schedule(Mock.now + 0.5, th, server)
end)
roblox.implementProperty("MarketplaceService", "ProcessReceipt", function()
	return Mock.receiptHandler
end, function(_, fn)
	assert(current.kind == "server" and type(fn) == "function")
	Mock.receiptHandler = fn
end)
method("MarketplaceService", "GetProductInfoAsync", function(_, id)
	task.wait(0.05)
	return { PriceInRobux = 99, Name = "Item " .. id }
end)
method("MarketplaceService", "GetProductInfo", function(self, id, kind)
	return self:GetProductInfoAsync(id, kind)
end)

method("Debris", "AddItem", function(_, inst, seconds)
	assert(typeof(inst) == "Instance")
	task.delay(seconds or 10, function()
		inst:Destroy()
	end)
end)
method("CollectionService", "GetTagged", function(_, tag)
	local out = {}
	for _, d in game:GetDescendants() do
		if d:HasTag(tag) then
			table.insert(out, d)
		end
	end
	return out
end)
-- tags: destroyed instances are noticed every step, new ones every two seconds
local tagged = {}
local function watchTag(self, tag: string)
	if not tagged[tag] then
		tagged[tag] = {}
		for _, inst in self:GetTagged(tag) do
			tagged[tag][inst] = true
		end
	end
end
method("CollectionService", "GetInstanceAddedSignal", function(self, tag)
	watchTag(self, tag)
	return signalOf(self, "added:" .. tag)
end)
method("CollectionService", "GetInstanceRemovedSignal", function(self, tag)
	watchTag(self, tag)
	return signalOf(self, "removed:" .. tag)
end)
local lastTagScan = 0
local function stepTags()
	local tags = service("CollectionService")
	for tag, list in tagged do
		for inst in list do
			local alive, parent = pcall(function()
				return inst.Parent
			end)
			if not alive or not parent then
				list[inst] = nil
				signalOf(tags, "removed:" .. tag):Fire(inst)
			end
		end
	end
	if next(tagged) and Mock.now - lastTagScan >= 2 then
		lastTagScan = Mock.now
		for _, d in workspace:GetDescendants() do
			for _, tag in d:GetTags() do
				if tagged[tag] and not tagged[tag][d] then
					tagged[tag][d] = true
					signalOf(tags, "added:" .. tag):Fire(d)
				end
			end
		end
	end
end
Mock.stepTags = stepTags
Mock.sounds = {}
Mock.onSound = nil -- fn(sound): the film exporter writes down when what is heard
method("Sound", "Play", function(self)
	Mock.sounds[self.Name] = (Mock.sounds[self.Name] or 0) + 1
	if Mock.onSound then
		Mock.onSound(self)
	end
end)
method("Sound", "Stop", function() end)
method("Sound", "Pause", function() end)
method("Sound", "Resume", function() end)
-- LocalTransparencyModifier has no value until somebody sets it (Lune does not know the default)
function Mock.Hidden(part): number
	local ok, value = pcall(function()
		return part.LocalTransparencyModifier
	end)
	return if ok then value else 0
end
Mock.onEmit = nil -- fn(emitter, count): the film exporter draws the particles itself
method("ParticleEmitter", "Emit", function(self, n)
	assert(n == nil or type(n) == "number")
	if Mock.onEmit then
		Mock.onEmit(self, n or 16)
	end
end)
-- Roblox's own screen recorder
Mock.recorder = { supported = true, on = false, films = 0, saved = 0 }
method("CaptureService", "StartVideoCaptureAsync", function(_, ready, params)
	assert(type(ready) == "function" and (params == nil or type(params) == "table"))
	local rec, results = Mock.recorder, roblox.Enum.VideoCaptureStartedResult
	task.wait(0.2)
	if not rec.supported then
		return results.NoDeviceSupport
	elseif rec.on then
		return results.CapturingAlready
	end
	rec.on, rec.started, rec.ready = true, Mock.now, ready
	return results.Success
end)
method("CaptureService", "StopVideoCapture", function()
	local rec = Mock.recorder
	if rec.on then
		rec.on = false
		rec.films += 1
		rec.length = Mock.now - rec.started
		task.delay(0.5, rec.ready, roblox.Enum.VideoCaptureResult.Success, { ClassName = "VideoCapture", TimeLength = rec.length })
	end
end)
method("CaptureService", "PromptSaveCapturesToGallery", function(_, list, done)
	assert(#list == 1 and list[1].ClassName == "VideoCapture" and type(done) == "function")
	Mock.recorder.saved += 1
	task.delay(0.3, done, { [list[1]] = true })
end)
method("CaptureService", "PromptShareCapture", function(_, content, data, yes, no)
	assert(content.film and type(data) == "string" and type(yes) == "function" and type(no) == "function")
	Mock.recorder.shared = true
end)
method("ParticleEmitter", "Clear", function() end)
method("ContentProvider", "PreloadAsync", function(_, list)
	assert(type(list) == "table")
	task.wait(0.2)
end)
roblox.implementProperty("ContentProvider", "RequestQueueSize", function()
	return 0
end, function() end)
local guids = 0
method("HttpService", "GenerateGUID", function(_, braces: boolean?)
	guids += 1
	return if braces == false then "guid-" .. guids else "{guid-" .. guids .. "}"
end)
method("StarterGui", "SetCoreGuiEnabled", function(_, kind)
	assert(typeof(kind) == "EnumItem")
end)
method("StarterGui", "SetCore", function(_, name)
	assert(type(name) == "string")
end)
method("GuiService", "GetGuiInset", function()
	return V2.new(0, 58), V2.new(0, 0)
end)
method("GuiService", "IsTenFootInterface", function()
	return false
end)
method("ReplicatedFirst", "RemoveDefaultLoadingScreen", function() end)
method("DataModel", "IsLoaded", function()
	return true
end)
local closers = {}
method("DataModel", "BindToClose", function(_, fn)
	table.insert(closers, { fn = fn, ctx = current })
end)
-- The server closes: Roblox waits for the BindToClose functions (30 s at most) and then stops
-- everything. Returns how many seconds that took.
function Mock.Close(): number
	local t0, left = Mock.now, #closers
	for _, c in closers do
		Mock.As(c.ctx, function()
			c.fn()
			left -= 1
		end)
	end
	while left > 0 and Mock.now - t0 < 30 do
		Mock.Step(0.05)
	end
	return Mock.now - t0
end
events("DataModel", { "Loaded" })
method("UserInputService", "GetMouseLocation", function()
	return (current.mouse or V2.new(640, 360))
end)
method("UserInputService", "IsKeyDown", function(_, key)
	assert(typeof(key) == "EnumItem")
	return current.keys ~= nil and current.keys[key.Name] == true
end)
method("UserInputService", "IsMouseButtonPressed", function(_, b)
	assert(typeof(b) == "EnumItem")
	return current.keys ~= nil and current.keys[b.Name] == true
end)
method("UserInputService", "GetLastInputType", function()
	return if current.touch then roblox.Enum.UserInputType.Touch else roblox.Enum.UserInputType.MouseMovement
end)
method("UserInputService", "GetStringForKeyCode", function(_, k)
	return k.Name
end)
method("ContextActionService", "BindAction", function(_, name, fn, touch, ...)
	assert(type(name) == "string" and type(fn) == "function" and type(touch) == "boolean")
end)
method("ContextActionService", "UnbindAction", function() end)

-- Camera math
local function cameraBasis(cam)
	local size = cam.ViewportSize
	local half = math.tan(math.rad(cam.FieldOfView) / 2)
	return size, half, half * size.X / size.Y
end
method("Camera", "ViewportPointToRay", function(self, x, y, depth)
	local size, hy, hx = cameraBasis(self)
	local d = self.CFrame:VectorToWorldSpace(V3.new((x / size.X * 2 - 1) * hx, (1 - y / size.Y * 2) * hy, -1)).Unit
	return { Origin = self.CFrame.Position + d * (depth or 0), Direction = d, Unit = { Origin = self.CFrame.Position, Direction = d } }
end)
method("Camera", "ScreenPointToRay", function(self, x, y, depth)
	return self:ViewportPointToRay(x, y + 58, depth)
end)
method("Camera", "WorldToViewportPoint", function(self, p)
	local size, hy, hx = cameraBasis(self)
	local l = self.CFrame:PointToObjectSpace(p)
	local z = -l.Z
	local w = if math.abs(z) < 1e-4 then 1e-4 else math.abs(z)
	local x = (l.X / w / hx + 1) / 2 * size.X
	local y = (1 - l.Y / w / hy) / 2 * size.Y
	return V3.new(x, y, z), z > 0 and x >= 0 and x <= size.X and y >= 0 and y <= size.Y
end)
method("Camera", "WorldToScreenPoint", function(self, p)
	local v, on = self:WorldToViewportPoint(p)
	return v - V3.new(0, 58, 0), on
end)

------------------------------------------------------------------------
-- Instance.new with the run-time defaults Lune leaves out
------------------------------------------------------------------------
local sliders = {}
local function initInstance(inst)
	local class = inst.ClassName
	if class == "Humanoid" then
		inst.MoveDirection = V3.new(0, 0, 0)
		inst.FloorMaterial = roblox.Enum.Material.Concrete
		inst.Health = 100
		inst.MaxHealth = 100
		inst.RigType = roblox.Enum.HumanoidRigType.R15
	elseif class == "Camera" then
		inst.ViewportSize = V2.new(1280, 720)
	elseif class == "PrismaticConstraint" then
		inst.CurrentPosition = 0
		table.insert(sliders, inst)
	elseif inst:IsA("GuiObject") then
		inst.AbsoluteSize = V2.new(100, 30)
		inst.AbsolutePosition = V2.new(100, 100)
		if inst:IsA("TextLabel") or inst:IsA("TextButton") or inst:IsA("TextBox") then
			inst.TextBounds = V2.new(60, 16)
		end
	elseif class == "ScreenGui" then
		inst.AbsoluteSize = V2.new(1280, 720)
		inst.AbsolutePosition = V2.new(0, 0)
	elseif class == "UIListLayout" or class == "UIGridLayout" then
		inst.AbsoluteContentSize = V2.new(100, 100)
	elseif class == "Sound" then
		inst.IsPlaying = false
		inst.TimeLength = 1
		inst.IsLoaded = true
	end
	return inst
end
function Mock.new(class: string, parent)
	local inst = initInstance(rawNew(class))
	if parent then
		inst.Parent = parent
	end
	return inst
end

------------------------------------------------------------------------
-- Extra datatypes
------------------------------------------------------------------------
local Random = {}
Random.__index = Random
function Random.new(seed: number?)
	return setmetatable({ s = (math.floor(seed or 12345) * 7919 + 104729) % 2147483647 }, Random)
end
function Random:NextNumber(a: number?, b: number?)
	self.s = (self.s * 48271) % 2147483647
	local x = self.s / 2147483647
	return if a and b then a + (b - a) * x else x
end
function Random:NextInteger(a: number, b: number)
	return math.floor(self:NextNumber() * (b - a + 1)) + a
end
function Random:NextUnitVector()
	return V3.new(self:NextNumber() - 0.5, self:NextNumber() - 0.5, self:NextNumber() - 0.5).Unit
end

local TweenInfo = {}
function TweenInfo.new(t, style, dir, repeats, reverses, delay)
	assert(style == nil or string.find(tostring(style), "EasingStyle"), "TweenInfo: bad easing style")
	assert(dir == nil or string.find(tostring(dir), "EasingDirection"), "TweenInfo: bad easing direction")
	return { Time = t or 1, RepeatCount = repeats or 0, Reverses = reverses or false, DelayTime = delay or 0 }
end

local RaycastParams = {}
function RaycastParams.new()
	return { FilterDescendantsInstances = {}, FilterType = roblox.Enum.RaycastFilterType.Exclude, IgnoreWater = false }
end

local G = {}
Mock.G = G
for k, v in roblox do
	if type(k) == "string" and string.match(k, "^[A-Z]") then
		G[k] = v
	end
end
G.CFrame = CF
G.Instance = {
	new = Mock.new,
	fromExisting = function(i)
		return i:Clone()
	end,
}
G.game = game
G.workspace = workspace
G.task = task
G.typeof = typeof
G.Random = Random
G.TweenInfo = TweenInfo
G.RaycastParams = RaycastParams
G.Content = {
	fromObject = function(o)
		return { film = o }
	end,
}
G.OverlapParams = RaycastParams
G.os = {
	clock = function()
		return 5000 + Mock.now
	end,
	time = function()
		return 1800000000 + math.floor(Mock.now) + (Mock.timeShift or 0)
	end,
	date = os.date,
}
G.time = function()
	return Mock.now
end
G.tick = G.os.clock
local function line(...)
	local out = {}
	for i = 1, select("#", ...) do
		table.insert(out, tostring((select(i, ...))))
	end
	return table.concat(out, " ")
end
G.print = function(...)
	table.insert(Mock.output, line(...))
	if Mock.verbose then
		print(string.format("[%.1fs %s]", Mock.now, current.name), ...)
	end
end
G.warn = function(...)
	local text = line(...)
	table.insert(Mock.warnings, string.format("[%.1fs %s] %s", Mock.now, current.name, text))
	if Mock.verbose then
		print("WARN", text)
	end
end

------------------------------------------------------------------------
-- Scripts: load src/ into the tree the way Rojo does
------------------------------------------------------------------------
local sources = {}

-- Lune stores Position & co. apart from CFrame, so reads of them go through a helper:
-- `expr.Position` becomes `__get(expr, "Position")` when a script is compiled.
local DERIVED = { "Position", "WorldPosition", "WorldCFrame", "Orientation" }
local function transform(code: string, name: string): string
	local suffix = "." .. name
	local from = 1
	while true do
		local i = string.find(code, suffix, from, true)
		if not i then
			return code
		end
		local after = i + #suffix
		if string.match(code, "^[%w_]", after) or string.match(code, "^%s*[%+%-%*/]?=[^=]", after) then
			from = after
			continue
		end
		local j = i - 1
		while true do
			local c = string.sub(code, j, j)
			if c == ")" or c == "]" then
				local open = if c == ")" then "(" else "["
				local depth = 0
				repeat
					local d = string.sub(code, j, j)
					if d == c then
						depth += 1
					elseif d == open then
						depth -= 1
					end
					j -= 1
				until depth == 0
				if not string.match(string.sub(code, j, j), "[%w_%)%]]") then
					break
				end
			elseif string.match(c, "[%w_]") then
				while string.match(string.sub(code, j, j), "[%w_]") do
					j -= 1
				end
				local sep = string.sub(code, j, j)
				if sep == "." or sep == ":" then
					j -= 1
				else
					break
				end
			else
				break
			end
		end
		local expr = string.sub(code, j + 1, i - 1)
		if expr == "" then
			from = after
			continue
		end
		local new = "__get(" .. expr .. ',"' .. name .. '")'
		code = string.sub(code, 1, j) .. new .. string.sub(code, after)
		from = j + 1 + #new
	end
end
local function worldCFrame(o)
	if o:IsA("BasePart") then
		return o.CFrame
	elseif o:IsA("Attachment") then
		return worldCFrame(o.Parent) * o.CFrame
	end
	return CF.new()
end
G.__get = function(o, name: string)
	if typeof(o) == "Instance" and (o:IsA("BasePart") or o:IsA("Attachment")) then
		if name == "Position" then
			return o.CFrame.Position
		elseif name == "WorldPosition" then
			return worldCFrame(o).Position
		elseif name == "WorldCFrame" then
			return worldCFrame(o)
		elseif name == "Orientation" then
			local x, y, z = o.CFrame:ToOrientation()
			return V3.new(math.deg(x), math.deg(y), math.deg(z))
		end
	end
	return o[name]
end
local function compile(inst)
	local s = sources[inst]
	assert(s, "no source for " .. inst:GetFullName())
	if not s.ready then
		s.ready = true
		for _, name in DERIVED do
			s.code = transform(s.code, name)
		end
	end
	local env = table.clone(G)
	env.script = inst
	env.require = function(m)
		assert(typeof(m) == "Instance" and m:IsA("ModuleScript"), "require needs a ModuleScript, got " .. typeof(m))
		local ctx = current
		local entry = ctx.modules[m]
		if entry == nil then
			ctx.modules[m] = "loading"
			local fn = compile(m)
			local value = fn()
			assert(value ~= nil, m.Name .. " returned nothing")
			entry = { value = value }
			ctx.modules[m] = entry
		end
		assert(entry ~= "loading", "circular require of " .. m.Name)
		return entry.value
	end
	return luau.load(s.code, { debugName = s.path, environment = env })
end

function Mock.AddFolder(path: string, parent, name: string)
	local folder = rawNew("Folder")
	folder.Name = name
	for _, file in fs.readDir(root .. "/" .. path) do
		local full = path .. "/" .. file
		if fs.isDir(root .. "/" .. full) then
			Mock.AddFolder(full, folder, file)
			continue
		end
		local base, class
		if string.find(file, "%.server%.luau$") then
			base, class = string.gsub(file, "%.server%.luau$", ""), "Script"
		elseif string.find(file, "%.client%.luau$") then
			base, class = string.gsub(file, "%.client%.luau$", ""), "LocalScript"
		elseif string.find(file, "%.luau$") then
			base, class = string.gsub(file, "%.luau$", ""), "ModuleScript"
		end
		if class then
			local s = rawNew(class)
			s.Name = base
			s.Parent = folder
			sources[s] = { code = fs.readFile(root .. "/" .. full), path = full }
		end
	end
	folder.Parent = parent
	return folder
end

function Mock.Run(scriptInstance, ctx)
	resume(coroutine.create(compile(scriptInstance)), ctx or server)
end
-- A throwaway script made from a string (for tests).
function Mock.TestScript(code: string)
	local s = rawNew("Script")
	s.Name = "TestScript"
	sources[s] = { code = code, path = "test" }
	return s
end
-- Reads a shared module as the server sees it (for tests).
function Mock.RequireShared(name: string)
	local s = Mock.TestScript('return require(game:GetService("ReplicatedStorage").Shared.' .. name .. ")")
	local prev = current
	switch(server)
	local value = compile(s)()
	switch(prev)
	return value
end
function Mock.As(ctx, fn, ...)
	resume(coroutine.create(fn), ctx, ...)
end

-- opts: world (reserved server), studio
function Mock.Setup(opts)
	opts = opts or {}
	Mock.studio = opts.studio
	game.PlaceId = 99568551777247
	game.JobId = "job"
	game.CreatorType = roblox.Enum.CreatorType.User
	game.CreatorId = opts.owner or 777
	game.PrivateServerId = if opts.world then "private" else ""
	game.PrivateServerOwnerId = 0
	local storage = service("ReplicatedStorage")
	Mock.shared = Mock.AddFolder("src/shared", storage, "Shared")
	local remotes = rawNew("Folder")
	remotes.Name = "Remotes"
	remotes.Parent = storage
	Mock.serverFolder = Mock.AddFolder("src/server", service("ServerScriptService"), "Server")
	Mock.clientFolder = Mock.AddFolder("src/client", service("StarterPlayer"), "Client")
	if fs.isDir(root .. "/src/first") then
		Mock.firstFolder = Mock.AddFolder("src/first", service("ReplicatedFirst"), "First")
	end
	local ground = rawNew("Part")
	ground.Name = "Ground"
	ground.Anchored = true
	ground.Size = V3.new(2000, 4, 2000)
	ground.CFrame = CF.new(0, -2, 0)
	ground.Parent = workspace
	local spawn = rawNew("SpawnLocation")
	spawn.Name = "SpawnLocation"
	spawn.Anchored = true
	spawn.CFrame = CF.new(0, 0.5, 58)
	spawn.Parent = workspace
	for _, n in { "Lighting", "SoundService", "StarterGui", "StarterPlayer", "TweenService" } do
		service(n)
	end
	Players.CharacterAutoLoads = true
	Players.MaxPlayers = 12
end

local nextId = 1000
function Mock.AddPlayer(name: string, opts)
	opts = opts or {}
	nextId += 1
	local p = rawNew("Player")
	p.Name = name
	p.DisplayName = opts.display or name
	p.UserId = opts.id or nextId
	local gui = rawNew("PlayerGui")
	gui.Name = "PlayerGui"
	gui.Parent = p
	local scripts = rawNew("Folder")
	scripts.Name = "PlayerScripts"
	scripts.Parent = p
	Mock.joinData = Mock.joinData or {}
	Mock.joinData[p] = opts.joinData
	local cam = Mock.new("Camera")
	cam.Name = "Camera"
	cam.Parent = workspace
	workspace.CurrentCamera = cam
	local ctx = { kind = "client", name = name, player = p, modules = {}, camera = cam, keys = {}, touch = opts.touch }
	Mock.clients[p] = ctx
	p.Parent = Players
	Mock.Fire(Players, "PlayerAdded", p)
	if Players.CharacterAutoLoads and not p.Character then
		Mock.As(server, function()
			if not p.Character then
				p:LoadCharacter()
			end
		end)
	end
	return p, ctx
end
-- late: the event comes when the player is gone already (Workspace.SignalBehavior = Deferred)
function Mock.RemovePlayer(p, late: boolean?)
	if not late then
		Mock.Fire(Players, "PlayerRemoving", p)
	end
	if p.Character then
		p.Character:Destroy()
	end
	characters[p] = nil
	Mock.clients[p] = nil
	p.Parent = nil
	if late then
		Mock.Fire(Players, "PlayerRemoving", p)
	end
end
function Mock.StartClient(ctx)
	if Mock.firstFolder then
		for _, s in Mock.firstFolder:GetChildren() do
			if s:IsA("LocalScript") then
				Mock.Run(s, ctx)
			end
		end
	end
	for _, s in Mock.clientFolder:GetChildren() do
		if s:IsA("LocalScript") then
			Mock.Run(s, ctx)
		end
	end
end

------------------------------------------------------------------------
-- Input for a client
------------------------------------------------------------------------
local function inputObject(typeName: string, key: string?, pos)
	return {
		UserInputType = roblox.Enum.UserInputType[typeName],
		KeyCode = if key then roblox.Enum.KeyCode[key] else roblox.Enum.KeyCode.Unknown,
		UserInputState = roblox.Enum.UserInputState.Begin,
		Position = pos or V3.new(640, 360, 0),
		Delta = V3.new(0, 0, 0),
	}
end
local UIS = service("UserInputService")
function Mock.Key(ctx, key: string, down: boolean)
	ctx.keys[key] = down
	signalOf(UIS, (if down then "InputBegan@" else "InputEnded@") .. ctx.player.UserId):Fire(inputObject("Keyboard", key), false)
end
function Mock.MouseButton(ctx, down: boolean, processed: boolean?)
	ctx.keys.MouseButton1 = down
	local m = ctx.mouse or V2.new(640, 360)
	signalOf(UIS, (if down then "InputBegan@" else "InputEnded@") .. ctx.player.UserId):Fire(inputObject("MouseButton1", nil, V3.new(m.X, m.Y, 0)), processed == true)
end
-- A finger on a button: the same input object from the touch to the release, as in Roblox.
function Mock.Finger(ctx, button)
	local input = inputObject("Touch")
	local finger, slid = {}, false
	local function everywhere(event: string)
		signalOf(UIS, event .. "@" .. ctx.player.UserId):Fire(input, true)
	end
	function finger.Down()
		Mock.Fire(button, "InputBegan", input)
		everywhere("InputBegan")
	end
	-- off the button, still on the screen
	function finger.Slide()
		slid = true
		input.UserInputState = roblox.Enum.UserInputState.Change
		Mock.Fire(button, "InputEnded", input)
	end
	function finger.Up()
		input.UserInputState = roblox.Enum.UserInputState.End
		if not slid then
			Mock.Fire(button, "InputEnded", input)
		end
		everywhere("InputEnded")
	end
	return finger
end
function Mock.Click(button)
	assert(button:IsA("GuiButton"), "Click needs a button")
	local input = inputObject("MouseButton1")
	Mock.Fire(button, "MouseButton1Down", 0, 0)
	Mock.Fire(button, "InputBegan", input)
	Mock.Fire(button, "MouseButton1Up", 0, 0)
	Mock.Fire(button, "InputEnded", input)
	Mock.Fire(button, "MouseButton1Click")
	Mock.Fire(button, "Activated", input, 1)
end

------------------------------------------------------------------------
-- Virtual physics: lifts slide, characters walk to where the test sends them
------------------------------------------------------------------------
-- Mock.stuckLifts: the servo pushes, but the platform does not move
local lastHeight = {}
local function stepSliders(dt: number)
	for i = #sliders, 1, -1 do
		local s = sliders[i]
		local platform = s.Parent
		if not platform or not platform:IsDescendantOf(workspace) then
			if platform == nil or platform.Parent == nil then
				table.remove(sliders, i)
			end
			continue
		end
		if s.Enabled and not platform.Anchored and not Mock.stuckLifts then
			local cur, target = s.CurrentPosition, math.clamp(s.TargetPosition, s.LowerLimit, s.UpperLimit)
			local d = math.clamp(target - cur, -s.Speed * dt, s.Speed * dt)
			if math.abs(d) > 1e-3 then
				s.CurrentPosition = cur + d
				platform.CFrame += V3.new(0, d, 0)
			end
		end
		-- moved by the servo or by a script: the welded parts and the riders come along
		local at, half = platform.CFrame.Position, platform.Size / 2
		local d = at.Y - (lastHeight[s] or at.Y)
		lastHeight[s] = at.Y
		if d == 0 then
			continue
		end
		local shift = V3.new(0, d, 0)
		for _, c in characters do
			local rel = c.root.CFrame.Position - at + shift
			if math.abs(rel.X) <= half.X and math.abs(rel.Z) <= half.Z and rel.Y > 0 and rel.Y < 7 then
				c.model:PivotTo(c.root.CFrame + shift)
			end
		end
		for _, w in platform.Parent:GetDescendants() do
			if w:IsA("WeldConstraint") and w.Part0 == platform then
				w.Part1.CFrame += shift
			end
		end
	end
end
Mock.characters = characters
local function stepCharacters(dt: number)
	for player, c in characters do
		if not c.model.Parent then
			characters[player] = nil
			continue
		end
		if c.hum.Health <= 0 then
			if not c.died then
				c.died = Mock.now
				Mock.Fire(c.hum, "Died")
			elseif Mock.now - c.died > Players.RespawnTime then
				Mock.As(server, function()
					player:LoadCharacter()
				end)
			end
			continue
		end
		local goal = c.goal
		c.hum.MoveDirection = V3.new(0, 0, 0)
		if goal then
			local flat = V3.new(goal.X - c.root.CFrame.Position.X, 0, goal.Z - c.root.CFrame.Position.Z)
			local step = c.hum.WalkSpeed * dt
			if flat.Magnitude > 0.5 and step > 0 then
				local dir = flat.Unit
				c.hum.MoveDirection = dir
				local move = dir * math.min(step, flat.Magnitude)
				local look = CF.lookAt(c.root.CFrame.Position + move, c.root.CFrame.Position + move + dir)
				c.model:PivotTo(look)
			end
		end
	end
end
-- Walks a player's character towards a point (nil = stop).
function Mock.WalkTo(player, pos)
	local c = characters[player]
	if c then
		c.goal = pos
	end
end
function Mock.Put(player, pos)
	local c = characters[player]
	if c then
		c.model:PivotTo(CF.new(pos))
	end
end

------------------------------------------------------------------------
-- The clock
------------------------------------------------------------------------
function Mock.Step(dt: number)
	Mock.now += dt
	-- threads whose time has come, in order
	local guard = 0
	while true do
		local bestIndex, best = nil, nil
		for i, q in queue do
			if q.at <= Mock.now + 1e-9 and (not best or q.at < best.at or (q.at == best.at and q.seq < best.seq)) then
				bestIndex, best = i, q
			end
		end
		if not best then
			break
		end
		table.remove(queue, bestIndex)
		if coroutine.status(best.thread) == "suspended" then
			resume(best.thread, best.ctx, table.unpack(best.args, 1, best.args.n))
		end
		guard += 1
		if guard > 20000 then
			error("too many threads in one step: a loop without a wait?")
		end
	end
	stepSliders(dt)
	stepCharacters(dt)
	stepTweens()
	pollWatched()
	Mock.stepTags()
	for _, name in { "PreRender", "RenderStepped" } do
		signalOf(RunService, name):Fire(dt)
	end
	local list = {}
	for _, r in renderSteps do
		table.insert(list, r)
	end
	table.sort(list, function(a, b)
		return a.priority < b.priority
	end)
	for _, r in list do
		resume(coroutine.create(r.fn), r.ctx, dt)
	end
	signalOf(RunService, "Stepped"):Fire(Mock.now, dt)
	signalOf(RunService, "PreSimulation"):Fire(dt)
	signalOf(RunService, "Heartbeat"):Fire(dt)
	signalOf(RunService, "PostSimulation"):Fire(dt)
end
-- Runs until fn() is true or the virtual time is over. Returns true if fn() became true.
function Mock.Until(fn, seconds: number, dt: number?, each)
	local stop = Mock.now + seconds
	while Mock.now < stop do
		Mock.Step(dt or 0.1)
		if each then
			each()
		end
		if fn and fn() then
			return true
		end
	end
	return false
end
function Mock.Wait(seconds: number, dt: number?, each)
	Mock.Until(nil, seconds, dt, each)
end

function Mock.Attr(name: string)
	return service("ReplicatedStorage"):GetAttribute(name)
end

function Mock.Summary(): boolean
	for i, w in Mock.warnings do
		if i <= 12 then
			print("WARN " .. w)
		end
	end
	if #Mock.errors > 0 then
		print(string.format("%d DIFFERENT ERRORS (%d total)", #Mock.errors, Mock.errorCount))
		return false
	end
	return true
end

return Mock
