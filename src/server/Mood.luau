--!nonstrict
-- Light, haze and colour grading for the lobby and the worlds.
local Lighting = game:GetService("Lighting")

local Mood = {}

local rgb = Color3.fromRGB

local PRESETS = {
	-- neon dusk over the abandoned city
	Lobby = {
		light = {
			ClockTime = 18.15,
			Brightness = 1.6,
			ExposureCompensation = 0.35,
			Ambient = rgb(74, 66, 96),
			OutdoorAmbient = rgb(118, 100, 142),
			EnvironmentDiffuseScale = 0.7,
			EnvironmentSpecularScale = 0.8,
			FogEnd = 100000,
		},
		atmosphere = { Density = 0.36, Offset = 0.1, Haze = 2.2, Glare = 0.3, Color = rgb(214, 176, 196), Decay = rgb(96, 70, 128) },
		bloom = { Intensity = 0.85, Size = 28, Threshold = 1.25 },
		color = { Brightness = 0.02, Contrast = 0.12, Saturation = 0.16, TintColor = rgb(255, 242, 250) },
		rays = { Intensity = 0.05, Spread = 0.7 },
	},
	-- warm dusty afternoon: the giant must read well while you clean it
	World = {
		light = {
			ClockTime = 15.6,
			Brightness = 2.4,
			ExposureCompensation = 0.12,
			Ambient = rgb(96, 92, 100),
			OutdoorAmbient = rgb(142, 134, 134),
			EnvironmentDiffuseScale = 0.8,
			EnvironmentSpecularScale = 1,
			FogEnd = 100000,
		},
		atmosphere = { Density = 0.31, Offset = 0.05, Haze = 1.6, Glare = 0.25, Color = rgb(222, 204, 180), Decay = rgb(124, 104, 92) },
		bloom = { Intensity = 0.6, Size = 24, Threshold = 1.5 },
		color = { Brightness = 0.01, Contrast = 0.1, Saturation = 0.12, TintColor = rgb(255, 249, 240) },
		rays = { Intensity = 0.06, Spread = 0.6 },
	},
}

local function effect(className: string, name: string, props)
	local e = Lighting:FindFirstChild(name)
	if not e then
		e = Instance.new(className)
		e.Name = name
	end
	for k, v in props do
		e[k] = v
	end
	e.Parent = Lighting
	return e
end

function Mood.Apply(name: string)
	local p = PRESETS[name]
	for k, v in p.light do
		Lighting[k] = v
	end
	effect("Atmosphere", "Atmosphere", p.atmosphere)
	effect("BloomEffect", "Bloom", p.bloom)
	effect("ColorCorrectionEffect", "Grade", p.color)
	effect("SunRaysEffect", "SunRays", p.rays)
end

return Mood
