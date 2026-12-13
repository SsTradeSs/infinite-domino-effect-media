#!/bin/bash
# Builds the Dec 14-16 cold-open videos in Sam's voice once each one's narration exists.
cd /home/user/vc; B=/mnt/project-files/videos/2026-12-batch1; O=/mnt/project-files/videos/2026-12-sam-voice; mkdir -p $O
declare -A IN=([m08_42_a_day]=intro_ch2 [m09_kitchen_argument]=intro_ch5 [m10_launch_every_bill]=intro_ch1 [m11_tia_first_payment]=intro_ch12 [m12_same_100_help]=intro_ch16 [m13_same_house_rate]=intro-v4-ch14 [m14_five_years]=intro_ch18 [m15_how_long]=intro_ch8)
declare -A EC=([m08_42_a_day]=outro [m09_kitchen_argument]=outro [m10_launch_every_bill]=outro_today [m11_tia_first_payment]=outro_today [m12_same_100_help]=outro_today [m13_same_house_rate]=outro_now [m14_five_years]=outro_now [m15_how_long]=outro_now)
for k in m08_42_a_day m09_kitchen_argument m10_launch_every_bill m11_tia_first_payment m12_same_100_help m13_same_house_rate m14_five_years m15_how_long; do
  until [ -s batch_vo/$k/end.wav ] && [ -s /home/claude/work/${EC[$k]}.mp4 ]; do sleep 10; done
  [ -s $O/$k.mp4 ] && continue
  [ -s content_$k.mp4 ] || python3 render_with_voice.py $k /home/user/vc/batch_vo/$k /home/user/vc/content_$k.mp4 2>&1 | grep -E "starts|done|Error" || { echo "FAIL render $k"; continue; }
  HE=$(cbenv/bin/python hook_end.py batch_vo/$k/vo0.wav 2>/dev/null | tail -1); HE=$(python3 -c "print(round(0.08+$HE,2))")
  INTRO=$B/${IN[$k]}.mp4 OUTRO=/home/claude/work/${EC[$k]}.mp4 CARD=/home/user/vc/hooks/$k.png bash coldopen.sh content_$k.mp4 $HE batch_vo/$k/end.wav $O/$k.mp4 | tail -1 | sed "s/^/BUILT $k HE=$HE /" || echo "FAIL build $k"
done
echo ALLDONE
