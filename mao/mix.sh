#!/bin/bash
# Сведение серии «Мао»: голос + рулетка (spin/impact) + кастрюли/гонги + стая + шаги + финальное «чирик»
cd "$(dirname "$0")"
D=79.0
ffmpeg -y -i video_raw.mp4 -i voice_fast.mp3 -i ../ivan/sfx/spin.mp3 -i ../ivan/sfx/impact.mp3 \
 -stream_loop 2 -i sfx/bang.mp3 -stream_loop 1 -i sfx/bang.mp3 -i sfx/flock.mp3 -i sfx/flock.mp3 -i sfx/steps.mp3 -i sfx/chirp.mp3 -filter_complex "
[1:a]volume=1.0[v];
[2:a]volume=0.5[sp];
[3:a]volume=0.9,adelay=4080|4080[im];
[4:a]atrim=0:11.2,volume=0.3,afade=t=in:d=0.6,afade=t=out:st=10.2:d=1.0,adelay=18760|18760[b1];
[5:a]atrim=0:3.6,volume=0.32,afade=t=in:d=0.4,afade=t=out:st=2.8:d=0.8,adelay=37840|37840[b2];
[6:a]volume=0.45,afade=t=out:st=3:d=1,adelay=25760|25760[f1];
[7:a]volume=0.4,afade=t=out:st=2.5:d=1,adelay=34930|34930[f2];
[8:a]volume=0.8,adelay=69400|69400[stp];
[9:a]volume=1.3,adelay=75130|75130[ch];
[v][sp][im][b1][b2][f1][f2][stp][ch]amix=inputs=9:normalize=0:duration=longest,alimiter=limit=0.95,apad[a]" \
 -map 0:v -map "[a]" -c:v libx264 -crf 21 -maxrate 8M -bufsize 16M -pix_fmt yuv420p -r 60 -c:a aac -b:a 192k -t $D mao.mp4
