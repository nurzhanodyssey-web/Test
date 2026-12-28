#!/bin/bash
# сборка: пост 12 кусками (4 процесса) + звук -> holmes.mp4 (1080x1920, 60 к/с)
cd "$(dirname "$0")"; mkdir -p parts; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
T=$(python3 -c "from meta import *;print(round(END*FPS))"); N=${N:-24}; E=$(python3 -c "from meta import *;print(END)")
python3 -c "
T,N=$T,$N
for i in range(N): print(T*i//N,T*(i+1)//N,'parts/p%02d.mp4'%i)" | while read a b p; do [ -f "$p.ok" ] || echo "$a $b $p"; done | xargs -r -P4 -L1 sh -c 'python3 post.py $0 $1 $2 && touch $2.ok' || exit 1
for i in $(seq 0 $((N-1))); do printf "file 'p%02d.mp4'\n" $i; done > parts/list.txt
python3 mix.py
ffmpeg -y -v error -f concat -safe 0 -i parts/list.txt -i mix.wav -af "volume=7.2dB,alimiter=limit=0.80:level=false,apad" -t $E -c:v libx264 -preset medium -crf 22 -maxrate 9000k -bufsize 18M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart holmes.mp4 && ls -la holmes.mp4
