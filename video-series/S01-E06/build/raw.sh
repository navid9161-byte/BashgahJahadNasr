#!/bin/bash
# Encodes raw/S01-E06-N.mp4. Usage: build/raw.sh <sound_dir> <frames1_dir|->
# sound_dir: fresh Epidemic downloads room.mp3 (08bdfe0c)
set -e; A=$1; V="fps=24,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p"
if [ "$2" != "-" ]; then
# v1: frames 0-4.8s (build/e06_1.py) + Niloofar desk clip 5.04s held to 10s; office room tone
ffmpeg -v error -y -framerate 24 -i $2/%04d.png -i raw/E06-1-ai.mp4 -i $A/room.mp3 -filter_complex \
"[0:v]setsar=1,format=yuv420p[a];[1:v]$V,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=0.3[b];[a][b]concat=n=2:v=1:a=0[v];[2:a]atrim=40:50,asetpts=PTS-STARTPTS,aformat=channel_layouts=stereo[s]" \
 -map "[v]" -map "[s]" -t 10 -c:v libx264 -crf 16 -c:a aac -b:a 192k raw/S01-E06-1.mp4
echo -n "v1 "; ffprobe -v error -show_entries format=duration -of csv=p=0 raw/S01-E06-1.mp4
fi
