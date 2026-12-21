--!nonstrict
-- Pure-data description of the map: the giant robot, the dirt patches on it and the obby around it.
-- No Roblox APIs here on purpose: the same code runs outside Roblox to export a 3D preview of the map.

export type Block = {
	kind: string, -- "robot" | "eye" | "antenna" | "dirt" | "obby" | "checkpoint" | "bridge"
	pos: { number }, -- center {x, y, z}
	size: { number }, -- {x, y, z}
	ry: number?, -- rotation around Y, degrees
	color: { number }, -- {r, g, b} 0..255
	material: string,
	stage: number?, -- checkpoint number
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

-- Robot parts: {name, center, size, color, material}
local robotDefs = {
	{ "FootL", { -9, 2, 2 }, { 12, 4, 16 }, DARK, "DiamondPlate" },
	{ "FootR", { 9, 2, 2 }, { 12, 4, 16 }, DARK, "DiamondPlate" },
	{ "LegL", { -9, 22, 0 }, { 9, 36, 9 }, METAL, "Metal" },
	{ "LegR", { 9, 22, 0 }, { 9, 36, 9 }, METAL, "Metal" },
	{ "Pelvis", { 0, 44, 0 }, { 28, 8, 14 }, DARK, "Metal" },
	{ "Torso", { 0, 65, 0 }, { 34, 34, 18 }, METAL, "Metal" },
	{ "ChestPanel", { 0, 68, 9.5 }, { 16, 10, 1 }, ACCENT, "Metal" },
	{ "Jetpack", { 0, 66, -12 }, { 18, 20, 6 }, DARK, "DiamondPlate" },
	{ "ShoulderL", { -22, 77, 0 }, { 10, 10, 12 }, ACCENT, "Metal" },
	{ "ShoulderR", { 22, 77, 0 }, { 10, 10, 12 }, ACCENT, "Metal" },
	{ "ArmL", { -22, 58, 0 }, { 8, 28, 8 }, METAL, "Metal" },
	{ "ArmR", { 22, 58, 0 }, { 8, 28, 8 }, METAL, "Metal" },
	{ "HandL", { -22, 40, 0 }, { 10, 8, 10 }, DARK, "Metal" },
	{ "HandR", { 22, 40, 0 }, { 10, 8, 10 }, DARK, "Metal" },
	{ "Neck", { 0, 84, 0 }, { 8, 4, 8 }, DARK, "Metal" },
	{ "Head", { 0, 95, 0 }, { 24, 18, 20 }, METAL, "Metal" },
}

local HEAD_TOP = 104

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
		local b: Block = { kind = "robot", pos = d[2], size = d[3], color = d[4], material = d[5] }
		table.insert(robot, b)
		table.insert(blocks, b)
	end

	-- eyes and antenna (not covered by dirt, they light up when the robot is clean)
	table.insert(blocks, { kind = "eye", pos = { -6, 97, 10.3 }, size = { 5, 3, 0.8 }, color = { 40, 40, 50 }, material = "Neon" })
	table.insert(blocks, { kind = "eye", pos = { 6, 97, 10.3 }, size = { 5, 3, 0.8 }, color = { 40, 40, 50 }, material = "Neon" })
	table.insert(blocks, { kind = "antenna", pos = { 0, 108, 0 }, size = { 1.5, 8, 1.5 }, color = DARK, material = "Metal" })
	table.insert(blocks, { kind = "antenna", pos = { 0, 113.5, 0 }, size = { 3, 3, 3 }, color = { 255, 60, 60 }, material = "Neon" })

	-- Dirt: cover every visible face (except the bottom) with a grid of patches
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

	-- Obby: a spiral of platforms around the robot up to its head
	local R = 34
	local y = 3
	local angle = 0
	local step = 0
	local stage = 1
	local function blockedAt(x: number, yy: number, z: number): boolean
		for _, b in robot do
			if
				math.abs(x - b.pos[1]) < b.size[1] / 2 + 1.5
				and math.abs(z - b.pos[3]) < b.size[3] / 2 + 1.5
				and math.abs(yy - b.pos[2]) < b.size[2] / 2 + 3
			then
				return true
			end
		end
		return false
	end
	local function radial(r: number, a: number, yy: number): { number }
		return { r * math.sin(math.rad(a)), yy, r * math.cos(math.rad(a)) }
	end

	while y < HEAD_TOP do
		step += 1
		if step % 8 == 0 then
			stage += 1
			table.insert(blocks, {
				kind = "checkpoint",
				pos = radial(R, angle, y),
				size = { 10, 1, 10 },
				ry = angle,
				color = { 60, 220, 110 },
				material = "SmoothPlastic",
				stage = stage,
			})
			-- balcony towards the robot so you can reach the dirt
			local r = R - 5
			while r > 4 and not blockedAt(radial(r, angle, y)[1], y, radial(r, angle, y)[3]) do
				r -= 1
			end
			local len = (R - 5) - r
			if len > 2 then
				table.insert(blocks, {
					kind = "bridge",
					pos = radial(r + len / 2, angle, y),
					size = { 4, 1, len },
					ry = angle,
					color = { 120, 200, 255 },
					material = "SmoothPlastic",
				})
			end
		else
			local small = step % 5 == 3
			local s = if small then 4 else 7
			local hue = (step * 37) % 360
			local col = if hue < 120 then { 255, 120, 170 } elseif hue < 240 then { 255, 210, 80 } else { 140, 140, 255 }
			table.insert(blocks, {
				kind = "obby",
				pos = radial(R, angle, y),
				size = { s, 1, s },
				ry = angle,
				color = col,
				material = "SmoothPlastic",
			})
		end
		angle += 14
		y += 3
	end

	-- final bridge from the spiral onto the robot's head
	local topY = HEAD_TOP - 0.5
	table.insert(blocks, {
		kind = "checkpoint",
		pos = radial(R, angle, topY),
		size = { 10, 1, 10 },
		ry = angle,
		color = { 60, 220, 110 },
		material = "SmoothPlastic",
		stage = stage + 1,
	})
	local inner = 10
	local len = (R - 5) - inner
	table.insert(blocks, {
		kind = "bridge",
		pos = radial(inner + len / 2, angle, topY),
		size = { 4, 1, len },
		ry = angle,
		color = { 120, 200, 255 },
		material = "SmoothPlastic",
	})

	return blocks
end

return Layout
