-- Bakes the head and shoulders of the giant into src/first/FaceData.luau: the loading screen shows them
-- before the rest of the game has arrived. Run after changes of GiantDef: lune run tools/bake_face
local fs = require("@lune/fs")
local Loader = require("./test/loader")
local Rig = Loader.Shared("Rig")
local Giant = Loader.Shared("GiantDef")

local FROM_Y = 84 -- lower parts are hidden behind the text
local SHAPE = { Block = 0, Cylinder = 1, Oval = 2, Ball = 3, Wedge = 4 }
local function n(x: number): string
	local s = string.gsub(string.gsub(string.format("%.2f", x), "0+$", ""), "%.$", "")
	return if s == "-0" then "0" else s
end
local function hex(c): string
	return "0x" .. c:ToHex()
end
local bones = Rig.Solve(Giant, Giant.Poses.Stand)
local out = {
	"-- Baked by tools/bake_face.luau, do not edit. { shape, neon, clean colour, dirty colour, size (3), CFrame (12) }",
	"return {",
}
local count = 0
for _, spec in Giant.parts do
	local cf = bones[spec.bone] * spec.cf
	local tone = Giant.Tones[spec.tone]
	if cf.Position.Y > FROM_Y and spec.kind ~= "socket" and string.sub(spec.bone, 1, 4) ~= "Hand" and tone and (spec.transparency or 0) < 0.5 then
		local row = { tostring(SHAPE[spec.shape or "Block"]), if spec.kind == "eye" then "1" else "0", hex(tone.clean), if spec.kind == "fixed" then "0x2a2520" else hex(tone.dusty) }
		for _, x in { spec.size.X, spec.size.Y, spec.size.Z, cf:GetComponents() } do
			table.insert(row, n(x))
		end
		table.insert(out, "\t{ " .. table.concat(row, ", ") .. " },")
		count += 1
	end
end
table.insert(out, "}")
fs.writeFile("src/first/FaceData.luau", table.concat(out, "\n") .. "\n")
print(count .. " parts")
