#!/bin/bash
O=/mnt/project-files/videos/2026-12-week3/intros
mk(){ [ -s $O/$1.mp4 ] || bash /home/claude/work/make_intro.sh /tmp/$1.mp4 "$2" "$3" && cp /tmp/$1.mp4 $O/$1.mp4 && echo "made $1"; }
mk intro_ch7 "CHAPTER 7" "Are These Really the Same People?"
mk intro_ch13 "CHAPTER 13" "When the First Rung Gets Narrower"
mk intro_ch17 "CHAPTER 17" "Household Distress Can Spread Outward"
mk intro_ch11 "CHAPTER 11" "More Work Can Be a Response"
mk intro_ch10 "CHAPTER 10" "The Life That Keeps Getting Postponed"
mk intro_ch15 "CHAPTER 15" "Do Gains at the Top Reach the Table?"
mk intro_ch19 "CHAPTER 19" "While a Life Keeps Shrinking"
echo INTROS_DONE
