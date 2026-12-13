#!/bin/bash
# usage: make_intro.sh OUT.mp4 "CHAPTER N" "Title"
set -e; cd /home/claude/work
rm -rf fr4; python3 render4.py fr4 "$2" "$3" >/dev/null 2>&1; python3 audio4.py >/dev/null 2>&1
ffmpeg -v error -y -i ai-closeup-raw.mp4 -framerate 60 -i fr4/f%04d.png -i music4.wav -filter_complex "[0:v]setpts=PTS/2.9,scale=1080:1920,fps=60,trim=0:1.3,setpts=PTS-STARTPTS[a];[1:v]fps=60,format=yuv420p[b];[a]format=yuv420p[a2];[a2][b]concat=n=2:v=1[c];[c]tmix=frames=2,fps=30,noise=alls=6:allf=t,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -crf 20 -preset medium -c:a aac -b:a 192k -shortest "$1"
