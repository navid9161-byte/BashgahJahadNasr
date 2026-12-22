#!/bin/bash
# Encodes raw/S01-E05-1.mp4 (and -2 with 3rd arg). Usage: build/raw.sh <sound_dir> <phone1_dir> [frames2_dir]
# sound_dir: fresh Epidemic download site.mp3 (938d3f9b); phone1_dir: output z/ of build/e05_1.py
set -e; A=$1; P1=$2; V="fps=24,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p"
if [ "$P1" != "-" ]; then   # pass "-" to skip v1
# v1: warehouse AI clip 5s, 0.4s crossfade into phone stocktake frames; quiet site ambience
ffmpeg -v error -y -i raw/E05-1-ai.mp4 -framerate 24 -i $P1/%04d.png -i $A/site.mp3 -filter_complex \
"[0:v]$V,trim=0:5,setpts=PTS-STARTPTS[a];[1:v]setsar=1,format=yuv420p,tpad=stop_mode=clone:stop_duration=1[b];[a][b]xfade=transition=fade:duration=0.4:offset=4.6[v];[2:a]atrim=3:13,asetpts=PTS-STARTPTS,volume='if(lt(t,5),0.35,0.2)':eval=frame,aformat=channel_layouts=stereo[s]" \
 -map "[v]" -map "[s]" -t 10 -c:v libx264 -crf 16 -c:a aac -b:a 192k raw/S01-E05-1.mp4
echo -n "v1 "; ffprobe -v error -show_entries format=duration -of csv=p=0 raw/S01-E05-1.mp4
fi
# v2: frames 0-5s from build/e05_2.py (<frames2_dir>, 3rd arg) + Arman call clip 5s; office room tone, ringback in ear from 8.6s
# sound_dir also needs: room.mp3 (08bdfe0c), ring.mp3 (1c662511)
if [ -n "$3" ]; then
ffmpeg -v error -y -framerate 24 -i $3/%04d.png -i raw/E05-2-ai.mp4 -i $A/room.mp3 -i $A/ring.mp3 -filter_complex \
"[0:v]setsar=1,format=yuv420p[a];[1:v]$V,trim=0:5,setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1:a=0[v];[2:a]atrim=20:30,asetpts=PTS-STARTPTS[r];[3:a]atrim=0:1.4,asetpts=PTS-STARTPTS,volume=0.35,afade=t=out:st=1.2:d=0.2,adelay=8600|8600[g];[r][g]amix=inputs=2:normalize=0:duration=first,aformat=channel_layouts=stereo[s]" \
 -map "[v]" -map "[s]" -t 10 -c:v libx264 -crf 16 -c:a aac -b:a 192k raw/S01-E05-2.mp4
echo -n "v2 "; ffprobe -v error -show_entries format=duration -of csv=p=0 raw/S01-E05-2.mp4
fi
