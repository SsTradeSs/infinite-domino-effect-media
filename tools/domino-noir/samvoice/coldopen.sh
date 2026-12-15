#!/bin/bash
# usage: coldopen.sh CONTENT.mp4 HOOK_END_SECONDS OUTRO_VO.wav OUT.mp4
# Cold-open v2 recipe: hook (scene 1 + card) -> Ch.4 intro (0-3.5s at 2x, 3.5-5 at 1x) -> slideup into story
# -> still end card (slow zoom 4.7s) with closing line -> 0.35s fade back to frame 0 for the loop.
set -e
C=$1; HE=$2; VO=$3; OUT=$4; W=/home/claude/work; T=$(mktemp -d)
CARD=${CARD:-/home/user/sstradess/infinite-domino-effect-media/tools/domino-noir/hookloop/hook_h07.png}
CD=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $C)
# 1 hook with card, content +4dB
ffmpeg -v error -y -i $C -loop 1 -i $CARD -filter_complex "[0:v]trim=0:$HE,setpts=PTS-STARTPTS[a];[a][1:v]overlay=shortest=1,fps=30,format=yuv420p[v];[0:a]atrim=0:$HE,asetpts=PTS-STARTPTS,volume=4dB,aresample=48000,aformat=channel_layouts=mono[au]" -map "[v]" -map "[au]" -t $HE -c:v libx264 -crf 18 -c:a pcm_s16le $T/hook.mkv
# 2 intro sped
ffmpeg -v error -y -i ${INTRO:-$W/intro_ch4.mp4} -filter_complex "[0:v]trim=0:3.5,setpts=(PTS-STARTPTS)/2[a];[0:v]trim=3.5:5.0,setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1,fps=30,format=yuv420p[v];[0:a]atrim=0:3.5,asetpts=PTS-STARTPTS,atempo=2[x];[0:a]atrim=3.5:5.0,asetpts=PTS-STARTPTS[y];[x][y]concat=n=2:v=0:a=1,volume=-1dB,aformat=channel_layouts=mono[au]" -map "[v]" -map "[au]" -c:v libx264 -crf 18 -c:a pcm_s16le $T/intro.mkv
# 3 rest of story
ffmpeg -v error -y -ss $HE -i $C -filter_complex "[0:v]fps=30,format=yuv420p[v];[0:a]volume=4dB,aresample=48000,aformat=channel_layouts=mono[au]" -map "[v]" -map "[au]" -c:v libx264 -crf 18 -c:a pcm_s16le $T/story.mkv
ED=$(python3 -c "d=float('$(ffprobe -v error -show_entries format=duration -of csv=p=0 $VO)'); print(round(max(4.7, d+0.3+0.6),2))")
# 4 end card: last frame of outro card, slow zoom, closing line
ffmpeg -v error -y -sseof -0.1 -i ${OUTRO:-$W/outro.mp4} -frames:v 1 -update 1 $T/end.png
ffmpeg -v error -y -loop 1 -i $T/end.png -i $VO -filter_complex "[0:v]scale=2160:3840,zoompan=z='1+0.04*on/141':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=30,format=yuv420p[v];[1:a]adelay=300,apad,atrim=0:$ED,aresample=48000,aformat=channel_layouts=mono,volume=2dB[au]" -map "[v]" -map "[au]" -t $ED -c:v libx264 -crf 18 -c:a pcm_s16le $T/end.mkv
# 5 loop frame (frame 0 with card)
ffmpeg -v error -y -i $T/hook.mkv -frames:v 1 $T/f0.png
ID=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $T/intro.mkv)
SD=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $T/story.mkv)
O1=$(python3 -c "print($HE+$ID-0.3)")
O2=$(python3 -c "print($HE+$ID-0.3+$SD+$ED-0.35)")
ffmpeg -v error -y -i $T/hook.mkv -i $T/intro.mkv -i $T/story.mkv -i $T/end.mkv -loop 1 -t 0.5 -framerate 30 -i $T/f0.png -f lavfi -t 0.5 -i anullsrc=r=48000:cl=mono -filter_complex "\
[0:v][1:v]concat=n=2:v=1,settb=AVTB[hi];[2:v]settb=AVTB[s];[hi][s]xfade=transition=slideup:duration=0.3:offset=$O1[his];\
[3:v]settb=AVTB[en];[his][en]concat=n=2:v=1,settb=AVTB[e];[4:v]fps=30,format=yuv420p,settb=AVTB[f];[e][f]xfade=transition=fade:duration=0.35:offset=$O2[v];\
[0:a][1:a]concat=n=2:v=0:a=1[ha];[ha][2:a]acrossfade=d=0.3[hsa];[hsa][3:a]concat=n=2:v=0:a=1[ea];[ea][5:a]acrossfade=d=0.35[a]" \
 -map "[v]" -map "[a]" -c:v libx264 -crf 24 -preset medium -c:a aac -b:a 192k -movflags +faststart $OUT
ffmpeg -v error -y -i $OUT -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 192k -movflags +faststart $T/final.mp4 && mv $T/final.mp4 $OUT
rm -rf $T
ffprobe -v error -show_entries format=duration,size -of csv=p=0 $OUT
