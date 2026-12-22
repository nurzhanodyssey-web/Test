-- CFrame constructors for the tests. Lune's own CFrame.lookAt (0.10) turns the frame wrongly for
-- most directions, so the ones that look at a point are done here the way Roblox does them.
local roblox = require("@lune/roblox")
local V3 = roblox.Vector3

local CFrame = {}
for k, v in roblox.CFrame do
	CFrame[k] = v
end

function CFrame.lookAt(at, target, up)
	local back = at - target
	if back.Magnitude < 1e-6 then
		return roblox.CFrame.new(at)
	end
	back = back.Unit
	up = up or V3.new(0, 1, 0)
	local right = up:Cross(back)
	if right.Magnitude < 1e-4 then
		right = V3.new(1, 0, 0):Cross(back)
		if right.Magnitude < 1e-4 then
			right = V3.new(0, 0, 1):Cross(back)
		end
	end
	right = right.Unit
	return roblox.CFrame.fromMatrix(at, right, back:Cross(right), back)
end
function CFrame.lookAlong(at, direction, up)
	return CFrame.lookAt(at, at + direction, up)
end
function CFrame.new(a, b, ...)
	if typeof(b) == "Vector3" then
		return CFrame.lookAt(a, b)
	elseif a == nil then
		return roblox.CFrame.new()
	elseif b == nil then
		return roblox.CFrame.new(a)
	end
	return roblox.CFrame.new(a, b, ...)
end

return CFrame
