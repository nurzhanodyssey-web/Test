#!/bin/bash
# Сведение: голос + песня (громко на рулетке и в финале, приглушена под текстом) + SFX
cd "$(dirname "$0")"
D=74.8
ffmpeg -y -i video_raw.mp4 -i voice_fast.mp3 -i sfx/song.mp3 -i ../ivan/sfx/spin.mp3 -i ../ivan/sfx/impact.mp3 \
 -i sfx/crowd.mp3 -i sfx/flash.mp3 -i sfx/alarm.mp3 -i sfx/run.mp3 -i sfx/studs.mp3 -filter_complex "
[1:a]volume=1.0,adelay=0|0[v];
[2:a]volume='if(lt(t,4.0),0.38,if(lt(t,6.9),0.6,if(lt(t,7.9),0.6-0.48*(t-6.9),if(lt(t,71.0),0.12,if(lt(t,72.0),0.12+0.78*(t-71.0),0.9)))))':eval=frame,afade=t=out:st=73.6:d=1.2[m];
[3:a]volume=0.45[sp];
[4:a]volume=0.9,adelay=4080|4080[im];
[5:a]volume=0.5,afade=t=in:d=0.3,afade=t=out:st=3.5:d=1.5,adelay=15900|15900[cr];
[6:a]volume=0.8,adelay=42600|42600[fl];
[7:a]volume=0.55,afade=t=out:st=2.2:d=0.8,adelay=53100|53100[al];
[8:a]volume=0.5,afade=t=out:st=4:d=1,adelay=59300|59300[ru];
[9:a]volume=0.75,afade=t=in:d=0.8,adelay=62400|62400[st];
[v][m][sp][im][cr][fl][al][ru][st]amix=inputs=9:normalize=0:duration=longest,alimiter=limit=0.95,apad[a]" \
 -map 0:v -map "[a]" -c:v libx264 -crf 21 -maxrate 8M -bufsize 16M -pix_fmt yuv420p -r 60 -c:a aac -b:a 192k -t $D kylian.mp4
