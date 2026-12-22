-- Small web server for tools/view/index.html: open http://localhost:8123/?scene=world
-- POST /save?name=x.png stores a screenshot in build/view/.
local fs = require("@lune/fs")
local net = require("@lune/net")
local process = require("@lune/process")

local port = tonumber(process.args[1]) or 8123
local root = process.args[2] or "" -- path of the project folder, with a slash at the end
local TYPES = { html = "text/html; charset=utf-8", json = "application/json", js = "text/javascript", png = "image/png", jpg = "image/jpeg", mp4 = "video/mp4" }

-- Roblox's own textures (rbxasset://textures/...) come from the installed player, if there is one
local textures = nil
local versions = string.gsub(process.env.LOCALAPPDATA or "", "\\", "/") .. "/Roblox/Versions"
if fs.isDir(versions) then
	for _, v in fs.readDir(versions) do
		if fs.isDir(versions .. "/" .. v .. "/content/textures") then
			textures = versions .. "/" .. v .. "/content/textures/"
		end
	end
end
net.serve(port, function(request)
	local path = request.path
	if request.method == "POST" and path == "/save" then
		local name = string.gsub(request.query.name or "shot.png", "[^%w%._%-]", "")
		fs.writeFile(root .. "build/view/" .. name, request.body)
		return "saved " .. name
	end
	if path == "/tex" then
		local file = request.query.file or ""
		if textures and string.match(file, "^[%w%._%-/]+%.png$") and not string.find(file, "..", 1, true) and fs.isFile(textures .. file) then
			return { status = 200, headers = { ["Content-Type"] = "image/png" }, body = fs.readFile(textures .. file) }
		end
		return { status = 404, body = "no texture" }
	end
	if path == "/" then
		path = "/index.html"
	end
	local clean = string.gsub(string.sub(path, 2), "[^%w%._%-]", "")
	for _, dir in { "tools/view/", "build/view/" } do
		if fs.isFile(root .. dir .. clean) then
			local ext = string.match(clean, "%.(%w+)$") or "html"
			return { status = 200, headers = { ["Content-Type"] = TYPES[ext] or "text/plain", ["Cache-Control"] = "no-store" }, body = fs.readFile(root .. dir .. clean) }
		end
	end
	return { status = 404, body = "not found: " .. clean }
end)
print("http://localhost:" .. port)
