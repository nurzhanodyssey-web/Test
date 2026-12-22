--!nonstrict
-- Mouse, keyboard, gamepad and touch in one place, plus the running speed of the character.
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")

local Cam = require(script.Parent.Cam)
local UI = require(script.Parent.UIKit)

local Controls = {
	held = false, -- the clean button is down
	baseSpeed = 16,
	boost = 1, -- chase
	frozen = false,
}

local SPRINT = 1.35
local handlers = {}
local sprintKey = false
local touchHeld = false

-- Controls.On("Lift", function(direction) ... end) and so on:
-- Tool(index), Shop(), Lift(direction), Cycle(step), Key(name)
function Controls.On(name: string, fn)
	handlers[name] = fn
end
local function call(name: string, ...)
	if handlers[name] then
		handlers[name](...)
	end
end

-- for the on-screen CLEAN button
function Controls.Touch(down: boolean)
	touchHeld = down
end
function Controls.Scrubbing(): boolean
	return Controls.held or touchHeld
end

local NUMBERS = { One = 1, Two = 2, Three = 3, Four = 4, Five = 5, Six = 6, Seven = 7, Eight = 8 }
local LIFT = { E = 1, Q = -1, DPadUp = 1, DPadDown = -1 }

function Controls.Start()
	local keys = {}
	UserInputService.InputBegan:Connect(function(input: InputObject, processed: boolean)
		local key = input.KeyCode.Name
		if input.KeyCode == Enum.KeyCode.LeftShift or input.KeyCode == Enum.KeyCode.ButtonL3 then
			sprintKey = true
			return
		end
		if processed then
			return
		end
		if input.UserInputType == Enum.UserInputType.MouseButton1 or input.KeyCode == Enum.KeyCode.ButtonR2 then
			Controls.held = true
		elseif NUMBERS[key] then
			call("Tool", NUMBERS[key])
		elseif LIFT[key] then
			keys[key] = true
			call("Lift", LIFT[key])
		elseif key == "B" or key == "ButtonY" then
			call("Shop")
		elseif key == "ButtonL1" then
			call("Cycle", -1)
		elseif key == "ButtonR1" then
			call("Cycle", 1)
		else
			call("Key", key)
		end
	end)
	UserInputService.InputEnded:Connect(function(input: InputObject)
		local key = input.KeyCode.Name
		if input.UserInputType == Enum.UserInputType.MouseButton1 or input.KeyCode == Enum.KeyCode.ButtonR2 then
			Controls.held = false
		elseif input.KeyCode == Enum.KeyCode.LeftShift or input.KeyCode == Enum.KeyCode.ButtonL3 then
			sprintKey = false
		elseif keys[key] then
			keys[key] = nil
			local other = 0
			for k in keys do
				other = LIFT[k]
			end
			call("Lift", other)
		end
	end)
	UserInputService.WindowFocusReleased:Connect(function()
		Controls.held = false
		sprintKey = false
	end)

	RunService.Heartbeat:Connect(function()
		local character = Players.LocalPlayer.Character
		local hum = character and character:FindFirstChildOfClass("Humanoid")
		if not hum then
			return
		end
		local moving = hum.MoveDirection.Magnitude > 0.1
		local sprint = sprintKey or UI.Touch
		local k = if Controls.boost > 1 then Controls.boost elseif sprint then SPRINT else 1
		local speed = if Controls.frozen then 0 else Controls.baseSpeed * k
		if math.abs(hum.WalkSpeed - speed) > 0.01 then
			hum.WalkSpeed = speed
		end
		Cam.Wide(if moving and k > 1 and not Controls.frozen then (if Controls.boost > 1 then 12 else 6) else 0)
	end)
end

return Controls
