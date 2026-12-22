#!/bin/bash
# сборка: пост-обработка 8 кусками (4 процесса) + звук -> ceau.mp4
cd "$(dirname "$0")"; mkdir -p parts; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
T=$(python3 -c "from meta import *;print(round(END*FPS))"); N=${N:-12}
python3 -c "
T,N=$T,$N
for i in range(N): print(T*i//N,T*(i+1)//N,'parts/p%02d.mp4'%i)" | xargs -P4 -L1 python3 post.py || exit 1
for i in $(seq 0 $((N-1))); do printf "file 'p%02d.mp4'\n" $i; done > parts/list.txt
python3 mix.py
ffmpeg -y -v error -f concat -safe 0 -i parts/list.txt -i mix.wav -af "volume=2.2dB,alimiter=limit=0.94:level=false,apad" -t 82.3 -c:v libx264 -preset medium -crf 22 -maxrate 6500k -bufsize 13M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart ceau.mp4 && ls -la ceau.mp4
