--!nonstrict
-- Small life of the map, animated on the client by tags: blinking lamps, spinning gears,
-- floating things, the train and the flying cars. Far away things sleep.
local CollectionService = game:GetService("CollectionService")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Ambient = {}

local REACH = { Blink = 260, Flicker = 200, Bob = 160, SpinZ = 150 }
local lists = { Blink = {}, Flicker = {}, Bob = {}, SpinZ = {}, Train = {}, Flyer = {} }

local function pivotOf(inst: Instance): CFrame
	return if inst:IsA("Model") then inst:GetPivot() else (inst :: BasePart).CFrame
end

local function add(tag: string, inst: Instance)
	local item = { inst = inst, home = pivotOf(inst), awake = true }
	local p = item.home.Position
	item.phase = (p.X + p.Z) * 0.07
	if inst:IsA("BasePart") then
		item.base = inst.Transparency
		item.next = os.clock() + math.random() * 6
	end
	if tag == "SpinZ" or tag == "Train" or tag == "Flyer" or tag == "Bob" then
		item.parts, item.offsets = {}, {}
		local inverse = item.home:Inverse()
		for _, d in if inst:IsA("BasePart") then { inst } else inst:GetDescendants() do
			if d:IsA("BasePart") then
				table.insert(item.parts, d)
				table.insert(item.offsets, inverse * d.CFrame)
			end
		end
	end
	table.insert(lists[tag], item)
end

function Ambient.Start()
	for tag in lists do
		for _, inst in CollectionService:GetTagged(tag) do
			add(tag, inst)
		end
		CollectionService:GetInstanceAddedSignal(tag):Connect(function(inst)
			task.defer(add, tag, inst)
		end)
		CollectionService:GetInstanceRemovedSignal(tag):Connect(function(inst)
			for i, item in lists[tag] do
				if item.inst == inst then
					table.remove(lists[tag], i)
					break
				end
			end
		end)
	end

	local lastCheck = 0
	RunService.Heartbeat:Connect(function()
		local camera = Workspace.CurrentCamera
		if not camera then
			return
		end
		local t = os.clock()
		if t - lastCheck > 0.5 then
			lastCheck = t
			local eye = camera.CFrame.Position
			for tag, reach in REACH do
				for _, item in lists[tag] do
					item.awake = (item.home.Position - eye).Magnitude < reach
				end
			end
		end
		for _, item in lists.Blink do
			if item.awake then
				local k = math.max(0, math.sin(t * 4 - item.phase * 3))
				item.inst.Transparency = item.base + (0.85 - item.base) * (1 - k)
			end
		end
		for _, item in lists.Flicker do
			if item.awake then
				if item.off and t > item.off then
					item.off = nil
					item.inst.Transparency = item.base
					item.next = t + (if math.random() < 0.4 then 0.08 else 2 + math.random() * 9)
				elseif not item.off and t > item.next then
					item.off = t + 0.04 + math.random() * 0.1
					item.inst.Transparency = 0.8
				end
			end
		end
		local parts, frames = {}, {}
		local function move(item, cf: CFrame)
			for i, p in item.parts do
				table.insert(parts, p)
				table.insert(frames, cf * item.offsets[i])
			end
		end
		for _, item in lists.Bob do
			if item.awake then
				local p = item.home.Position
				move(item, CFrame.new(p + Vector3.new(0, math.sin(t * 2 + item.phase) * 0.35, 0)) * CFrame.Angles(0, t * 0.8, 0) * (item.home - p))
			end
		end
		for _, item in lists.SpinZ do
			if item.awake then
				move(item, item.home * CFrame.Angles(math.rad(t * (item.inst:GetAttribute("Speed") or 30)), 0, 0))
			end
		end
		for _, item in lists.Train do
			local range, seconds = item.inst:GetAttribute("Range") or 200, item.inst:GetAttribute("Seconds") or 16
			local k = (t % (seconds + 7)) / seconds
			move(item, item.home + Vector3.new(if k > 1 then 0 else (k * 2 - 1) * range, if k > 1 then -400 else 0, 0))
		end
		for _, item in lists.Flyer do
			local inst = item.inst
			local a = (t / (inst:GetAttribute("Seconds") or 30) + (inst:GetAttribute("Phase") or 0)) * math.pi * 2
			local r = inst:GetAttribute("Radius") or 100
			local turn = if (inst:GetAttribute("Seconds") or 30) > 0 then math.pi else 0
			move(item, CFrame.new(math.cos(a) * r, (inst:GetAttribute("Height") or 60) + math.sin(t + item.phase) * 1.5, math.sin(a) * r) * CFrame.Angles(0, -a + turn, 0))
		end
		if #parts > 0 then
			Workspace:BulkMoveTo(parts, frames, Enum.BulkMoveMode.FireCFrameChanged)
		end
	end)
end

return Ambient
