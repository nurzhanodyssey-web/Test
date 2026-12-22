--!nonstrict
-- Shapes of the cleaning tools: the server welds them to the hand, the client draws them in the hotbar.
local V = Vector3.new
local M = Enum.Material
local rgb = Color3.fromRGB
local AXIS_Z = CFrame.Angles(0, math.rad(90), 0) -- cylinder along Z

local DARK = rgb(44, 48, 58)
local SILVER = rgb(196, 204, 214)

-- Each entry: { shape, size, cframe (relative to the grip, front = -Z), color, material }
local ToolModels = {
	Sponge = {
		tip = -0.9,
		{ "Block", V(1.7, 0.9, 1.2), CFrame.new(0, 0, -0.3), rgb(255, 224, 76), M.Fabric },
		{ "Block", V(1.7, 0.35, 1.2), CFrame.new(0, -0.55, -0.3), rgb(88, 190, 96), M.Fabric },
		{ "Ball", V(0.5, 0.5, 0.5), CFrame.new(0.5, 0.6, -0.5), rgb(240, 250, 255), M.Glass, 0.3 },
	},
	Brush = {
		tip = -1.9,
		{ "Block", V(0.4, 0.4, 2.2), CFrame.new(0, 0, 0), rgb(176, 112, 62), M.Wood },
		{ "Block", V(1.4, 0.4, 0.9), CFrame.new(0, 0, -1.4), rgb(176, 112, 62), M.Wood },
		{ "Block", V(1.3, 0.5, 0.8), CFrame.new(0, -0.42, -1.4), rgb(240, 236, 224), M.Fabric },
	},
	Mop = {
		tip = -3.2,
		{ "Cylinder", V(4.4, 0.32, 0.32), CFrame.new(0, 0, -0.6) * AXIS_Z, rgb(210, 214, 222), M.Metal },
		{ "Block", V(1.8, 0.4, 0.9), CFrame.new(0, 0, -2.9), rgb(60, 130, 220), M.SmoothPlastic },
		{ "Block", V(1.7, 0.6, 0.7), CFrame.new(0, -0.45, -2.95), rgb(110, 180, 255), M.Fabric },
	},
	Hose = {
		tip = -1.7,
		{ "Cylinder", V(1.4, 0.7, 0.7), CFrame.new(0, 0, -0.4) * AXIS_Z, rgb(56, 176, 96), M.SmoothPlastic },
		{ "Cylinder", V(0.8, 0.5, 0.5), CFrame.new(0, 0, -1.4) * AXIS_Z, SILVER, M.Metal },
		{ "Cylinder", V(0.3, 0.9, 0.9), CFrame.new(0, 0, 0.35) * AXIS_Z, rgb(30, 110, 60), M.SmoothPlastic },
		{ "Block", V(0.35, 0.9, 0.5), CFrame.new(0, -0.6, 0), DARK, M.SmoothPlastic },
	},
	Washer = {
		tip = -2.7,
		{ "Block", V(0.8, 1, 1.9), CFrame.new(0, 0, 0), rgb(255, 148, 36), M.SmoothPlastic },
		{ "Cylinder", V(2, 0.36, 0.36), CFrame.new(0, 0.15, -1.7) * AXIS_Z, DARK, M.Metal },
		{ "Cylinder", V(0.4, 0.6, 0.6), CFrame.new(0, 0.15, -2.6) * AXIS_Z, SILVER, M.Metal },
		{ "Block", V(0.4, 1, 0.6), CFrame.new(0, -0.8, 0.4), DARK, M.SmoothPlastic },
		{ "Cylinder", V(1.4, 0.9, 0.9), CFrame.new(0, 0.7, 0.4), rgb(90, 170, 255), M.Glass, 0.35 },
	},
	Steam = {
		tip = -2.3,
		{ "Cylinder", V(1.8, 1.3, 1.3), CFrame.new(0, 0.2, 0.4) * AXIS_Z, SILVER, M.DiamondPlate },
		{ "Cylinder", V(1.2, 0.6, 0.6), CFrame.new(0, 0, -1) * AXIS_Z, rgb(200, 90, 40), M.Metal },
		{ "Cylinder", V(0.7, 1, 1), CFrame.new(0, 0, -1.9) * AXIS_Z, DARK, M.Metal },
		{ "Ball", V(0.6, 0.6, 0.6), CFrame.new(0.5, 0.9, 0.4), rgb(255, 80, 60), M.Neon },
	},
	Laser = {
		tip = -2.7,
		{ "Block", V(0.7, 0.9, 2.4), CFrame.new(0, 0, -0.2), rgb(38, 40, 56), M.Metal },
		{ "Block", V(0.76, 0.18, 2.2), CFrame.new(0, 0.25, -0.2), rgb(255, 60, 120), M.Neon },
		{ "Cylinder", V(1.1, 0.42, 0.42), CFrame.new(0, 0, -1.9) * AXIS_Z, SILVER, M.Metal },
		{ "Ball", V(0.6, 0.6, 0.6), CFrame.new(0, 0, -2.6), rgb(255, 60, 120), M.Neon },
		{ "Block", V(0.35, 0.9, 0.5), CFrame.new(0, -0.7, 0.4), DARK, M.SmoothPlastic },
	},
	Nano = {
		tip = -1.4,
		{ "Ball", V(1.3, 1.3, 1.3), CFrame.new(0, 0, -0.6), rgb(190, 120, 255), M.Neon },
		{ "Cylinder", V(0.25, 2, 2), CFrame.new(0, 0, -0.6) * AXIS_Z, rgb(110, 60, 200), M.Metal },
		{ "Cylinder", V(0.25, 1.8, 1.8), CFrame.new(0, 0, -0.6), rgb(230, 200, 255), M.Neon, 0.4 },
		{ "Block", V(0.8, 0.8, 0.9), CFrame.new(0, 0, 0.4), DARK, M.Metal },
	},
}

return ToolModels
