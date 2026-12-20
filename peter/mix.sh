#!/bin/bash
# Сведение серии «Пётр I»: голос + рулетка (spin/impact) + щелчки ножниц + монеты + сердце + сапоги + щипцы
cd "$(dirname "$0")"
D=79.0
ffmpeg -y -i video_raw.mp4 -i voice_fast.mp3 -i ../ivan/sfx/spin.mp3 -i ../ivan/sfx/impact.mp3 \
 -i sfx/snip.mp3 -i sfx/snip.mp3 -i sfx/snip.mp3 -i sfx/coins.mp3 -stream_loop 2 -i sfx/heart.mp3 -i sfx/boots.mp3 -i sfx/snip.mp3 -filter_complex "
[1:a]volume=1.0[v];
[2:a]volume=0.5[sp];
[3:a]volume=0.9,adelay=4080|4080[im];
[4:a]atrim=1.15,asetpts=PTS-STARTPTS,volume=1.1,adelay=11850|11850[s1];
[5:a]atrim=1.15,asetpts=PTS-STARTPTS,volume=1.1,adelay=13920|13920[s2];
[6:a]atrim=1.15,asetpts=PTS-STARTPTS,volume=1.3,adelay=41230|41230[s3];
[7:a]volume=0.7,adelay=18700|18700[co];
[8:a]atrim=0:13.8,volume=0.55,afade=t=in:d=1.5,afade=t=out:st=13.2:d=0.6,adelay=65240|65240[hb];
[9:a]volume=0.9,adelay=67440|67440[bt];
[10:a]atrim=1.15,asetpts=PTS-STARTPTS,volume=0.8,adelay=76700|76700[s4];
[v][sp][im][s1][s2][s3][co][hb][bt][s4]amix=inputs=10:normalize=0:duration=longest,alimiter=limit=0.95,apad[a]" \
 -map 0:v -map "[a]" -c:v libx264 -crf 21 -maxrate 8M -bufsize 16M -pix_fmt yuv420p -r 60 -c:a aac -b:a 192k -t $D peter.mp4
