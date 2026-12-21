#!/bin/bash
# Сведение серии «Робеспьер»: голос + рулетка + телеги + решётка + стук + ветер + всплеск + шаги + сердце + засов
cd "$(dirname "$0")"
D=85.9
ffmpeg -y -i video_raw.mp4 -i voice_fast.mp3 -i ../ivan/sfx/spin.mp3 -i ../ivan/sfx/impact.mp3 \
 -i ../ivan/sfx/hooves.mp3 -i ../stalin37/sfx/doors.mp3 -i ../caligula/sfx/knocks.mp3 -i sfx/wind.mp3 -i sfx/splash.mp3 \
 -i ../stalin37/sfx/steps.mp3 -stream_loop 2 -i ../peter/sfx/heart.mp3 -i ../stalin37/sfx/doors.mp3 -i ../ivan/sfx/hooves.mp3 -filter_complex "
[1:a]volume=1.0[v];
[2:a]volume=0.5[sp];
[3:a]volume=0.9,adelay=4080|4080[im];
[4:a]volume=0.45,afade=t=out:st=3.2:d=0.8,adelay=38170|38170[h1];
[5:a]volume=0.8,adelay=46970|46970[jl];
[6:a]volume=1.0,adelay=59450|59450[kn];
[7:a]volume=0.8,adelay=65200|65200[wd];
[8:a]volume=1.0,adelay=67100|67100[sl];
[9:a]volume=0.8,afade=t=out:st=4.5:d=1.2,adelay=69850|69850[st];
[10:a]atrim=0:9,volume=0.5,afade=t=in:d=1.5,afade=t=out:st=8.3:d=0.7,adelay=72300|72300[hb];
[11:a]volume=0.8,adelay=75470|75470[bl];
[12:a]volume=0.3,afade=t=in:d=0.8,afade=t=out:st=3.2:d=0.8,adelay=79240|79240[h2];
[v][sp][im][h1][jl][kn][wd][sl][st][hb][bl][h2]amix=inputs=12:normalize=0:duration=longest,alimiter=limit=0.95,apad[a]" \
 -map 0:v -map "[a]" -c:v libx264 -crf 21 -maxrate 8M -bufsize 16M -pix_fmt yuv420p -r 60 -c:a aac -b:a 192k -t $D robes.mp4
