#!/bin/bash
# the television picture of shot s1: scene "s1h" -> grey, soft, with scan lines -> renders5/tv/0001.png ...
cd "$(dirname "$0")/.." && export VID=5
N=$(python3 -c "import json; print(next(s['n'] for s in json.load(open('project5/timeline.json')) if s['id'] == 's1'))")
PCT=34 python3 v3/r3.py s1h --n "$N" || exit 1
mkdir -p renders5/tv && rm -f renders5/tv/[0-9]*.png
ffmpeg -y -loglevel error -i renders5/b/s1h.mp4 -vf "crop=ih*1.433:ih,scale=860:600,format=gray,eq=contrast=1.15:brightness=0.04,noise=alls=9:allf=t,geq=lum='lum(X,Y)*(0.86+0.14*mod(floor(Y/2),2))',vignette=0.5,format=rgb24" renders5/tv/%04d.png
ls renders5/tv | wc -l
