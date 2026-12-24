#!/bin/bash
# Encodes raw/S01-E07-N.mp4. Usage: build/raw.sh <sound_dir> <v1:1|->
# sound_dir: fresh Epidemic downloads room.mp3 (08bdfe0c), slam.mp3 (ba59dd8f)
set -e; A=$1; V="fps=24,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p"
if [ "$2" != "-" ]; then
# v1: story 6 last frame -> contractor drops folder (clip A 0-5s) -> Arman behind laptop (clip B); room tone, folder slam at 1.05s
ffmpeg -v error -y -loop 1 -t 0.4 -i frames/E06-4-last.png -i raw/E07-1-ai-a.mp4 -i raw/E07-1-ai-b.mp4 -i $A/room.mp3 -i $A/slam.mp3 -filter_complex \
"[0:v]$V[p];[1:v]$V,trim=0:5,setpts=PTS-STARTPTS[a];[2:v]$V,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=0.5[b];[p][a]xfade=transition=fade:duration=0.4:offset=0[pa];[pa][b]xfade=transition=fade:duration=0.4:offset=4.6[v];\
[3:a]atrim=120:130,asetpts=PTS-STARTPTS[r];[4:a]atrim=1.15:2.4,asetpts=PTS-STARTPTS,volume=0.45,afade=t=out:st=1.0:d=0.25,adelay=1050|1050[k];[r][k]amix=inputs=2:normalize=0:duration=first,aformat=channel_layouts=stereo[s]" \
 -map "[v]" -map "[s]" -t 10 -c:v libx264 -crf 16 -c:a aac -b:a 192k raw/S01-E07-1.mp4
echo -n "v1 "; ffprobe -v error -show_entries format=duration -of csv=p=0 raw/S01-E07-1.mp4
fi
