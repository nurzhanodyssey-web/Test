#!/bin/bash
# safety copies of the rendered frames (they are not in git themselves): footage6/<scene>.mkv holds the frames listed in footage6/<scene>.json, in that order
#   v6/keep.sh            -> all finished scenes that have no copy yet
#   v6/keep.sh back d1    -> frames back from the copy
cd "$(dirname "$0")/.." || exit 1
mkdir -p footage6
if [ "$1" = back ]; then
  s=$2; mkdir -p "renders6/g/$s" "renders6/tmp_$s"
  ffmpeg -v error -i "footage6/$s.mkv" "renders6/tmp_$s/%05d.png" || exit 1
  python3 - "$s" <<'P'
import json, os, sys
s = sys.argv[1]
p = json.load(open(f"footage6/{s}.json"))
for i, f in enumerate(p["frames"]):
    os.replace(f"renders6/tmp_{s}/{i + 1:05d}.png", f"renders6/g/{s}/{f:04d}.png")
json.dump(p["plan"], open(f"renders6/g/{s}/plan.json", "w"))
os.rmdir(f"renders6/tmp_{s}")
P
  exit
fi
for k in renders6/log/*.done; do
  s=$(basename "$k" .done); s=${s%%.*}
  [ -e "footage6/$s.mkv" ] && [ "footage6/$s.mkv" -nt "$k" ] && continue
  python3 - "$s" <<'P' || continue
import json, os, sys
s = sys.argv[1]
d = f"renders6/g/{s}"
p = json.load(open(f"{d}/plan.json"))
h = sorted(int(f[:4]) for f in os.listdir(d) if f[:4].isdigit() and f.endswith(".png") and os.path.getsize(f"{d}/{f}") > 1000)
lack = [f for f in p["first"] if f not in h]
if lack:
    print(s, "not complete:", len(lack), "frames missing", lack[:8])
    sys.exit(1)
json.dump(dict(frames=h, plan=p), open(f"footage6/{s}.json", "w"))
open(f"footage6/{s}.txt", "w").write("".join(f"file '{os.path.abspath(d)}/{f:04d}.png'\nduration 0.033333\n" for f in h))
P
  nice -n 12 ffmpeg -y -v error -r 30 -f concat -safe 0 -i "footage6/$s.txt" -fps_mode passthrough -c:v libx265 -preset fast -crf 13 -pix_fmt yuv444p10le -x265-params log-level=error:pools=2 "footage6/$s.tmp.mkv" \
    && mv "footage6/$s.tmp.mkv" "footage6/$s.mkv" && rm "footage6/$s.txt" && echo "$s $(du -k "footage6/$s.mkv" | cut -f1) KB $(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 "footage6/$s.mkv") frames"
done
