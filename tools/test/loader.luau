-- Loads the game's shared ModuleScripts in Lune (https://lune-org.github.io) with Roblox datatypes,
-- so pure-logic code (rig math, dirt layout, balance) can be tested offline.
-- Run from the repository root: lune run tools/test/<test>
local fs = require("@lune/fs")
local luau = require("@lune/luau")
local process = require("@lune/process")
local roblox = require("@lune/roblox")
local CFrame = require("./cframe")

local Loader = {}

local root = string.gsub(process.cwd, "[/\\]$", "")
local cache = {}

local function load(dir: string, name: string)
	local key = dir .. "/" .. name
	if cache[key] ~= nil then
		return cache[key]
	end
	local path = root .. "/" .. dir .. "/" .. name .. ".luau"
	local source = fs.readFile(path)
	local parent = setmetatable({}, {
		__index = function(_, child)
			return { __module = child, __dir = dir }
		end,
	})
	local env = {
		script = { Name = name, Parent = parent },
		require = function(m)
			if type(m) == "table" and m.__module then
				return load(m.__dir, m.__module)
			end
			error("tests can only require sibling modules, got " .. tostring(m))
		end,
		CFrame = CFrame,
		Vector3 = roblox.Vector3,
		Vector2 = roblox.Vector2,
		Color3 = roblox.Color3,
		Enum = roblox.Enum,
		Instance = roblox.Instance,
		UDim = roblox.UDim,
		UDim2 = roblox.UDim2,
		NumberRange = roblox.NumberRange,
		NumberSequence = roblox.NumberSequence,
		ColorSequence = roblox.ColorSequence,
		workspace = {
			BulkMoveTo = function() end,
		},
	}
	local fn = luau.load(source, { debugName = name, environment = env })
	local result = fn()
	cache[key] = result
	return result
end

function Loader.Shared(name: string)
	return load("src/shared", name)
end

return Loader
