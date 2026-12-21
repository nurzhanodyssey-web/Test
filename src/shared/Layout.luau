--!nonstrict
-- Pure-data description of the world map: the giant robot, the dirt on it and the lifts around it.
-- No Roblox APIs here on purpose: the same code runs outside Roblox to export a 3D preview of the map.

export type Block = {
	kind: string, -- "robot" (gets dirt) | "trim" (detail, no dirt) | "eye" | "core" | "antenna" | "dirt"
	pos: { number }, -- center {x, y, z}
	size: { number }, -- {x, y, z}
	rx: number?, -- rotation, degrees
	ry: number?,
	rz: number?,
	shape: string?, -- "Block" (default) | "Cylinder" (axis = X) | "Ball"
	color: { number }, -- {r, g, b} 0..255
	material: string,
}

-- A lift: a platform that rides up and down a tower next to the robot.
export type Lift = {
	id: string,
	base: { number }, -- platform center at the bottom
	size: { number }, -- platform size
	outward: { number }, -- unit vector from the robot towards the tower (x, z)
	height: number, -- how far up it can go
}

local Layout = {}

-- deterministic random so every server (and the preview) builds the same map
local seed = 1337
local function rand(): number
	seed = (seed * 1103515245 + 12345) % 2147483648
	return seed / 2147483648
end

local METAL = { 190, 195, 205 }
local DARK = { 70, 75, 90 }
local ACCENT = { 255, 170, 40 }
local JOINT = { 50, 52, 60 }
local GLASS = { 25, 30, 40 }

Layout.HeadTop = 104

-- Armour: {center, size, color, material}. These get covered in dirt.
local robotDefs = {
	-- feet
	{ { -9, 2, 2 }, { 12, 4, 16 }, DARK, "DiamondPlate" },
	{ { 9, 2, 2 }, { 12, 4, 16 }, DARK, "DiamondPlate" },
	-- shins and thighs
	{ { -9, 13, 0 }, { 8, 16, 8 }, METAL, "Metal" },
	{ { 9, 13, 0 }, { 8, 16, 8 }, METAL, "Metal" },
	{ { -9, 32, 0 }, { 10, 16, 10 }, METAL, "Metal" },
	{ { 9, 32, 0 }, { 10, 16, 10 }, METAL, "Metal" },
	-- shin guards
	{ { -9, 14, 4.6 }, { 6, 10, 1.2 }, ACCENT, "Metal" },
	{ { 9, 14, 4.6 }, { 6, 10, 1.2 }, ACCENT, "Metal" },
	-- pelvis and belt
	{ { 0, 44, 0 }, { 28, 8, 14 }, DARK, "Metal" },
	-- torso, chest plates, back pack
	{ { 0, 65, 0 }, { 34, 34, 18 }, METAL, "Metal" },
	{ { -9, 72, 9.6 }, { 13, 12, 1.2 }, ACCENT, "Metal" },
	{ { 9, 72, 9.6 }, { 13, 12, 1.2 }, ACCENT, "Metal" },
	{ { 0, 55, 9.6 }, { 20, 8, 1.2 }, DARK, "DiamondPlate" },
	{ { 0, 66, -12 }, { 18, 20, 6 }, DARK, "DiamondPlate" },
	-- upper arms, forearms, hands
	{ { -23, 66, 0 }, { 8, 14, 8 }, METAL, "Metal" },
	{ { 23, 66, 0 }, { 8, 14, 8 }, METAL, "Metal" },
	{ { -23, 49, 0 }, { 9, 14, 9 }, METAL, "Metal" },
	{ { 23, 49, 0 }, { 9, 14, 9 }, METAL, "Metal" },
	{ { -23, 38, 0 }, { 10, 7, 10 }, DARK, "Metal" },
	{ { 23, 38, 0 }, { 10, 7, 10 }, DARK, "Metal" },
	-- head and jaw
	{ { 0, 95, 0 }, { 24, 18, 20 }, METAL, "Metal" },
	{ { 0, 88, 6 }, { 16, 4, 8 }, DARK, "Metal" },
}

-- Details: joints, pipes, vents. No dirt, they give the robot volume.
local function trim(blocks)
	local function add(pos, size, color, material, shape, rx, ry, rz)
		table.insert(blocks, {
			kind = "trim",
			pos = pos,
			size = size,
			color = color,
			material = material or "Metal",
			shape = shape,
			rx = rx,
			ry = ry,
			rz = rz,
		})
	end
	for _, s in { -1, 1 } do
		-- ankle, knee and hip joints
		add({ 9 * s, 5, 0 }, { 7, 7, 7 }, JOINT, "Metal", "Ball")
		add({ 9 * s, 23, 0 }, { 11, 11, 11 }, JOINT, "Metal", "Ball")
		add({ 9 * s, 40.5, 0 }, { 10, 10, 10 }, JOINT, "Metal", "Ball")
		-- toes
		for i = -1, 1 do
			add({ 9 * s + i * 3.6, 1.5, 11 }, { 3, 3, 3 }, JOINT, "Metal", "Ball")
		end
		-- shoulders: big round pads
		add({ 23 * s, 78, 0 }, { 15, 15, 15 }, ACCENT, "Metal", "Ball")
		-- elbows and wrists
		add({ 23 * s, 58, 0 }, { 9, 9, 9 }, JOINT, "Metal", "Ball")
		add({ 23 * s, 42.5, 0 }, { 7, 7, 7 }, JOINT, "Metal", "Ball")
		-- fingers
		for i = -1, 1 do
			add({ 23 * s + i * 3, 32.5, 2 }, { 2.2, 5, 2.2 }, JOINT, "Metal")
		end
		add({ 23 * s - 4.5 * s, 34, 3 }, { 2.2, 4, 2.2 }, JOINT, "Metal")
		-- exhaust pipes on the back pack
		add({ 6 * s, 76, -14 }, { 10, 4, 4 }, JOINT, "Metal", "Cylinder", 0, 0, 90)
		add({ 6 * s, 81.5, -14 }, { 1, 3.6, 3.6 }, { 255, 120, 40 }, "Neon", "Cylinder", 0, 0, 90)
		-- hoses from the pack to the shoulders
		add({ 12 * s, 79, -9 }, { 14, 2, 2 }, JOINT, "Metal", "Cylinder", 0, 30 * s, 0)
		-- ears
		add({ 12.8 * s, 96, 0 }, { 2, 8, 8 }, ACCENT, "Metal", "Cylinder")
		-- vents on the jaw
		add({ 4 * s, 88, 10.2 }, { 5, 1, 0.6 }, GLASS, "Metal")
	end
	-- visor behind the eyes
	add({ 0, 97, 10.3 }, { 20, 5, 0.8 }, GLASS, "Glass")
	-- neck
	add({ 0, 84, 0 }, { 8, 9, 9 }, JOINT, "Metal", "Cylinder", 0, 0, 90)
	-- belt buckle
	add({ 0, 44, 7.4 }, { 7, 5, 1 }, ACCENT, "Metal")
end

local function inside(p: { number }, b: Block, eps: number): boolean
	for i = 1, 3 do
		if math.abs(p[i] - b.pos[i]) >= b.size[i] / 2 - eps then
			return false
		end
	end
	return true
end

function Layout.Build(): { Block }
	seed = 1337
	local blocks: { Block } = {}
	local robot: { Block } = {}

	for _, d in robotDefs do
		local b: Block = { kind = "robot", pos = d[1], size = d[2], color = d[3], material = d[4] }
		table.insert(robot, b)
		table.insert(blocks, b)
	end
	trim(blocks)

	-- eyes, chest core and antenna: dark while dirty, they light up when the robot is clean
	table.insert(blocks, { kind = "eye", pos = { -6, 97, 10.8 }, size = { 5, 3, 0.8 }, color = { 40, 40, 50 }, material = "Neon" })
	table.insert(blocks, { kind = "eye", pos = { 6, 97, 10.8 }, size = { 5, 3, 0.8 }, color = { 40, 40, 50 }, material = "Neon" })
	table.insert(blocks, {
		kind = "core",
		pos = { 0, 66, 10.6 },
		size = { 2, 7, 7 },
		rz = 0,
		ry = 90,
		shape = "Cylinder",
		color = { 40, 40, 50 },
		material = "Neon",
	})
	table.insert(blocks, { kind = "antenna", pos = { 0, 108, 0 }, size = { 1.5, 8, 1.5 }, color = DARK, material = "Metal" })
	table.insert(blocks, { kind = "antenna", pos = { 0, 113.5, 0 }, size = { 3, 3, 3 }, color = { 255, 60, 60 }, material = "Neon", shape = "Ball" })

	-- Dirt: cover every visible face of the armour (except the bottom) with a grid of patches
	local CELL = 6
	local THICK = 0.4
	for _, b in robot do
		for axis = 1, 3 do
			for _, sign in { -1, 1 } do
				if not (axis == 2 and sign == -1) then
					local ta = axis % 3 + 1
					local tb = (axis + 1) % 3 + 1
					local la, lb = b.size[ta], b.size[tb]
					local na = math.max(1, math.floor(la / CELL + 0.5))
					local nb = math.max(1, math.floor(lb / CELL + 0.5))
					local ca, cb = la / na, lb / nb
					for i = 0, na - 1 do
						for j = 0, nb - 1 do
							local c = { 0, 0, 0 }
							c[axis] = b.pos[axis] + sign * (b.size[axis] / 2 + THICK / 2)
							c[ta] = b.pos[ta] - la / 2 + ca * (i + 0.5)
							c[tb] = b.pos[tb] - lb / 2 + cb * (j + 0.5)
							local probe = { c[1], c[2], c[3] }
							probe[axis] += sign * 0.6
							local hidden = c[2] < 0.5
							if not hidden then
								for _, other in robot do
									if other ~= b and inside(probe, other, -0.05) then
										hidden = true
										break
									end
								end
							end
							if not hidden then
								local size = { 0, 0, 0 }
								size[axis] = THICK
								size[ta] = ca + 0.3
								size[tb] = cb + 0.3
								local shade = 0.8 + rand() * 0.4
								local col = { math.floor(110 * shade), math.floor(78 * shade), math.floor(45 * shade) }
								if rand() < 0.15 then
									col = { math.floor(80 * shade), math.floor(95 * shade), math.floor(50 * shade) } -- greenish slime
								end
								table.insert(blocks, { kind = "dirt", pos = c, size = size, color = col, material = "Mud" })
							end
						end
					end
				end
			end
		end
	end

	return blocks
end

-- Four lifts, one on each side of the robot. The inner edge is open so you can reach the dirt.
function Layout.Lifts(): { Lift }
	local h = Layout.HeadTop
	return {
		{ id = "Front", base = { 0, 1, 18 }, size = { 30, 1, 8 }, outward = { 0, 1 }, height = h },
		{ id = "Back", base = { 0, 1, -21 }, size = { 22, 1, 8 }, outward = { 0, -1 }, height = h },
		{ id = "Left", base = { -36, 1, 0 }, size = { 8, 1, 22 }, outward = { -1, 0 }, height = h },
		{ id = "Right", base = { 36, 1, 0 }, size = { 8, 1, 22 }, outward = { 1, 0 }, height = h },
	}
end

return Layout
