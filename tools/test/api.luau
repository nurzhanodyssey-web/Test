-- Does Roblox still have everything that the game uses? Downloads the list of classes, functions and
-- enums of the version that players have today and compares src/ with it. The fake Roblox (mock.luau)
-- has an older list and does not know which properties a script may not touch.
--   lune run tools/test/api
local fs = require("@lune/fs")
local net = require("@lune/net")
local process = require("@lune/process")
local serde = require("@lune/serde")

local function download(url: string)
	local answer = net.request(url)
	assert(answer.ok, url .. " answered " .. answer.statusCode)
	return serde.decode("json", answer.body)
end
local version = download("https://clientsettingscdn.roblox.com/v2/client-version/WindowsStudio64")
local dump = download("https://setup.rbxcdn.com/" .. version.clientVersionUpload .. "-API-Dump.json")
print("Roblox " .. version.version)

local classes, enums, functions = {}, {}, {}
local function tagsOf(entry)
	local tags = {}
	for _, tag in entry.Tags or {} do
		if type(tag) == "string" then
			tags[tag] = true
		end
	end
	return tags
end
for _, class in dump.Classes do
	local members = {}
	for _, m in class.Members do
		members[m.Name] = m
		if m.MemberType == "Function" then
			functions[m.Name] = functions[m.Name] or tagsOf(m).Deprecated == nil
		end
	end
	classes[class.Name] = { super = class.Superclass, members = members, tags = tagsOf(class) }
end
for _, enum in dump.Enums do
	enums[enum.Name] = {}
	for _, item in enum.Items do
		enums[enum.Name][item.Name] = true
	end
end
local function member(class: string, name: string)
	while classes[class] do
		if classes[class].members[name] then
			return classes[class].members[name]
		end
		class = classes[class].super
	end
	return nil
end

-- functions of values (CFrame, Vector3, events...), they are not in the list
local VALUES = {}
for name in string.gmatch("Connect Once Wait Disconnect Lerp Dot Cross Inverse ToObjectSpace ToWorldSpace PointToObjectSpace PointToWorldSpace VectorToWorldSpace VectorToObjectSpace NextNumber NextInteger Min Max", "%a+") do
	VALUES[name] = true
end

local problems, old, checked = {}, {}, 0
local function report(list, text: string, file: string)
	list[text] = list[text] or {}
	list[text][file] = true
end
local function check(good, text: string, file: string)
	checked += 1
	if not good then
		report(problems, text, file)
	end
end

local function scan(file: string, code: string)
	code = string.gsub(code, "%-%-[^\n]*", "")
	for enum, item in string.gmatch(code, "Enum%.(%w+)%.(%w+)") do
		check(enums[enum] and (enums[enum][item] or item == "GetEnumItems"), "Enum." .. enum .. "." .. item, file)
	end
	for name in string.gmatch(code, 'GetService%("(%w+)"%)') do
		check(classes[name] and classes[name].tags.Service, "service " .. name, file)
	end
	-- the control script that Roblox gives to every player is not in the list
	local own = { GetControls = true, GetMoveVector = true }
	for name in string.gmatch(code, "function [%w%.]+:(%w+)%(") do
		own[name] = true
	end
	for name in string.gmatch(code, ":(%u%w+)%(") do
		if not VALUES[name] and not own[name] then
			check(functions[name] ~= nil, "function " .. name, file)
			if functions[name] == false then
				report(old, name, file)
			end
		end
	end
	-- local x = Instance.new("Class") ... x.Property = value
	local variables = {}
	for line in string.gmatch(code, "[^\n]+") do
		local other = string.match(line, "^%s*local (%w+) = ")
		if other then
			variables[other] = nil -- the same name for something else
		end
		local variable, class = string.match(line, '(%w+) = Instance%.new%("(%w+)"')
		if variable then
			check(classes[class] and not classes[class].tags.NotCreatable, "class " .. class, file)
			variables[variable] = class
		end
		local target, property = string.match(line, "^%s*(%w+)%.(%u%w+) = ")
		if target and variables[target] then
			local m = member(variables[target], property)
			local tags = m and tagsOf(m) or {}
			local free = m and m.MemberType == "Property" and m.Security.Write == "None" and not tags.ReadOnly and not tags.NotScriptable
			check(free, variables[target] .. "." .. property .. (if m then " (a script may not change it)" else ""), file)
		end
	end
end
local function walk(dir: string)
	for _, name in fs.readDir(dir) do
		local path = dir .. "/" .. name
		if fs.isDir(path) then
			walk(path)
		elseif string.find(name, "%.luau$") then
			scan(name, fs.readFile(path))
		end
	end
end
walk("src")

local function show(title: string, list): number
	local names = {}
	for text in list do
		table.insert(names, text)
	end
	table.sort(names)
	for _, text in names do
		local where = {}
		for file in list[text] do
			table.insert(where, file)
		end
		table.sort(where)
		print("  " .. title .. ": " .. text .. "  [" .. table.concat(where, ", ") .. "]")
	end
	return #names
end
show("old name, still works", old)
local bad = show("MISSING", problems)
print(string.format("%s  (%d uses checked)", if bad == 0 then "ALL OK" else "FAILED", checked))
process.exit(if bad == 0 then 0 else 1)
