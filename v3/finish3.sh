#!/bin/bash
# VID=5 v3/finish3.sh <seconds>: every clip, the final join, 1080p and 720p files for the upload; one log line per step
cd "$(dirname "$0")/.."; R=renders$VID; O=$R/out; mkdir -p $O; set -o pipefail
say() { echo "$(date +%T) $*"; }
nice -n 8 python3 v3/assemble3.py --all 3 > $R/log_all.txt 2>&1 && say "clips ok" || { say "clips FAILED"; exit 1; }
nice -n 8 python3 v3/assemble3.py --final > $R/log_final.txt 2>&1 && say "final ok" || { say "final FAILED"; exit 1; }
[ "$1" = nojoin ] && exit 0
enc() { # name height kbit
  local v="scale=-2:$2:flags=lanczos" x="-c:v libx264 -preset slow -profile:v high -pix_fmt yuv420p -g 48 -b:v $3k -maxrate $(($3 * 2))k -bufsize $(($3 * 3))k"
  nice -n 8 ffmpeg -y -loglevel error -i $R/final.mp4 -an -vf "$v" $x -pass 1 -passlogfile $R/pass_$2 -f mp4 /dev/null &&
  nice -n 8 ffmpeg -y -loglevel error -i $R/final.mp4 -map 0:v -map 0:a -vf "$v" $x -pass 2 -passlogfile $R/pass_$2 -c:a copy -movflags +faststart $O/$1 && say "$1 ok $(du -m $O/$1 | cut -f1) MB" || say "$1 FAILED"
}
enc video${VID}_1080p.mp4 1080 5200 &
enc video${VID}_720p.mp4 720 1800 &
wait
say "finish done"
