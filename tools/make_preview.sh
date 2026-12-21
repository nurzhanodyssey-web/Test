#!/usr/bin/env bash
# Regenerates preview/index.html (3D map preview) from src/shared/Layout.luau.
# Needs the Luau CLI on PATH or in $LUAU.
set -euo pipefail
cd "$(dirname "$0")/.."
LUAU="${LUAU:-luau}"
"$LUAU" tools/export_layout.luau > preview/layout.json
python3 - <<'PY'
import json
d = json.load(open("preview/layout.json"))
html = open("preview/template.html", encoding="utf-8").read()
open("preview/index.html", "w", encoding="utf-8").write(html.replace("/*LAYOUT*/", json.dumps(d, separators=(",", ":"))))
PY
echo "preview/index.html updated"
