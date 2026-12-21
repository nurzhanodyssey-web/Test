-- Run with the Luau CLI: luau tools/export_layout.luau > preview/layout.json
local Layout = require("../src/shared/Layout")
local blocks = Layout.Build()
local counts = {}
local out = {}
local function arr(t) return "[" .. table.concat(t, ",") .. "]" end
for _, b in blocks do
	counts[b.kind] = (counts[b.kind] or 0) + 1
	table.insert(out, string.format('{"k":"%s","p":%s,"s":%s,"r":%s,"c":%s}', b.kind, arr(b.pos), arr(b.size), tostring(b.ry or 0), arr(b.color)))
end
print("[" .. table.concat(out, ",\n") .. "]")
