#!/bin/bash
# Builds the Dec 17-20 cold-open videos in Sam's voice once each one's narration exists.
cd /home/user/vc; I=/mnt/project-files/videos/2026-12-week3/intros; B=/mnt/project-files/videos/2026-12-batch1; O=/mnt/project-files/videos/2026-12-week3; mkdir -p $O
declare -A IN=([n01_emergency_500]=$I/intro_ch7 [n02_first_rung]=$I/intro_ch13 [n03_groceries_card]=$I/intro_ch7 [n04_million_families]=$I/intro_ch17 [n05_raise_paycut]=$I/intro_ch11 [n06_home_goal]=$I/intro_ch10 [n07_three_million]=$I/intro_ch7 [n08_tax_cut]=$I/intro_ch15 [n09_medical_debt]=$B/intro_ch18 [n10_three_month_fund]=$I/intro_ch7 [n11_loan_behind]=$B/intro_ch12 [n12_not_on_statement]=$I/intro_ch19)
for k in n01_emergency_500 n02_first_rung n03_groceries_card n04_million_families n05_raise_paycut n06_home_goal n07_three_million n08_tax_cut n09_medical_debt n10_three_month_fund n11_loan_behind n12_not_on_statement; do
  until [ -s week_vo/$k/end.wav ] && [ -s ${IN[$k]}.mp4 ]; do sleep 15; done
  [ -s $O/$k.mp4 ] && continue
  [ -s content_$k.mp4 ] || python3 render_with_voice.py $k /home/user/vc/week_vo/$k /home/user/vc/content_$k.mp4 2>&1 | grep -E "starts|done|Error" || { echo "FAIL render $k"; continue; }
  HE=$(cbenv/bin/python hook_end.py week_vo/$k/vo0.wav 2>/dev/null | tail -1); HE=$(python3 -c "print(round(0.08+$HE,2))")
  INTRO=${IN[$k]}.mp4 OUTRO=/home/claude/work/outro_now.mp4 CARD=/home/user/vc/hooks/$k.png bash coldopen.sh content_$k.mp4 $HE week_vo/$k/end.wav $O/$k.mp4 | tail -1 | sed "s/^/BUILT $k HE=$HE /" || echo "FAIL build $k"
done
echo ALLDONE
