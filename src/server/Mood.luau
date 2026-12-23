--!nonstrict
-- Light, haze and colour grading for the lobby and the worlds.
local Lighting = game:GetService("Lighting")

local Mood = {}

local rgb = Color3.fromRGB

local PRESETS = {
	-- a grey evening in the fog: the giant is only a shadow at the end of the street
	Lobby = {
		light = {
			ClockTime = 17.4,
			Brightness = 0.9,
			ExposureCompensation = 0,
			Ambient = rgb(50, 56, 55),
			OutdoorAmbient = rgb(82, 92, 89),
			EnvironmentDiffuseScale = 0.5,
			EnvironmentSpecularScale = 0.5,
			FogEnd = 100000,
		},
		atmosphere = { Density = 0.47, Offset = 0, Haze = 2.6, Glare = 0, Color = rgb(112, 124, 118), Decay = rgb(58, 68, 66) },
		bloom = { Intensity = 0.5, Size = 24, Threshold = 1.3 },
		color = { Brightness = -0.02, Contrast = 0.12, Saturation = -0.12, TintColor = rgb(244, 248, 240) },
		rays = { Intensity = 0, Spread = 0.6 },
	},
	-- a pale, dusty day: gloomy, but the plates must read well while they are cleaned
	World = {
		light = {
			ClockTime = 16.2,
			Brightness = 1.9,
			ExposureCompensation = 0.08,
			Ambient = rgb(76, 78, 76),
			OutdoorAmbient = rgb(120, 122, 116),
			EnvironmentDiffuseScale = 0.7,
			EnvironmentSpecularScale = 0.9,
			FogEnd = 100000,
		},
		atmosphere = { Density = 0.36, Offset = 0, Haze = 2, Glare = 0.1, Color = rgb(178, 174, 158), Decay = rgb(94, 94, 86) },
		bloom = { Intensity = 0.5, Size = 24, Threshold = 1.5 },
		color = { Brightness = 0, Contrast = 0.13, Saturation = -0.06, TintColor = rgb(252, 250, 242) },
		rays = { Intensity = 0.03, Spread = 0.6 },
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
