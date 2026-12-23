#!/bin/bash
# Encodes raw/S01-E06-N.mp4. Usage: build/raw.sh <sound_dir> <frames1_dir|-> [frames2_dir|-] [frames3_dir|-] [frames4_dir]
# sound_dir: fresh Epidemic downloads room.mp3 (08bdfe0c)
set -e; A=$1; V="fps=24,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p"
if [ "$2" != "-" ]; then
# v1: frames 0-4.8s (build/e06_1.py) + Niloofar desk clip 5.04s held to 10s; office room tone
ffmpeg -v error -y -framerate 24 -i $2/%04d.png -i raw/E06-1-ai.mp4 -i $A/room.mp3 -filter_complex \
"[0:v]setsar=1,format=yuv420p[a];[1:v]$V,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=0.3[b];[a][b]concat=n=2:v=1:a=0[v];[2:a]atrim=40:50,asetpts=PTS-STARTPTS,aformat=channel_layouts=stereo[s]" \
 -map "[v]" -map "[s]" -t 10 -c:v libx264 -crf 16 -c:a aac -b:a 192k raw/S01-E06-1.mp4
echo -n "v1 "; ffprobe -v error -show_entries format=duration -of csv=p=0 raw/S01-E06-1.mp4
fi
# v2: monitor frames 0-6.6s (build/e06_2.py, 3rd arg) + Niloofar close-up clip 1.6-5.0s, 0.3s crossfade; office room tone
if [ -n "$3" ] && [ "$3" != "-" ]; then
ffmpeg -v error -y -framerate 24 -i $3/%04d.png -i raw/E06-2-ai.mp4 -i $A/room.mp3 -filter_complex \
"[0:v]setsar=1,format=yuv420p[a];[1:v]$V,trim=1.3:5.04,setpts=PTS-STARTPTS[b];[a][b]xfade=transition=fade:duration=0.3:offset=6.3[v];[2:a]atrim=60:70,asetpts=PTS-STARTPTS,aformat=channel_layouts=stereo[s]" \
 -map "[v]" -map "[s]" -t 10 -c:v libx264 -crf 16 -c:a aac -b:a 192k raw/S01-E06-2.mp4
echo -n "v2 "; ffprobe -v error -show_entries format=duration -of csv=p=0 raw/S01-E06-2.mp4
fi
# v3: all frames from build/e06_3.py (4th arg); room tone, file drop 1.45s, click 6.1s, success chime 7.5s
# sound_dir also needs: drop.mp3 (cda39aae), click.mp3 (78e23a2d), chime.mp3 (aaa20ea0)
if [ -n "$4" ] && [ "$4" != "-" ]; then
ffmpeg -v error -y -framerate 24 -i $4/%04d.png -i $A/room.mp3 -i $A/drop.mp3 -i $A/click.mp3 -i $A/chime.mp3 -filter_complex \
"[0:v]setsar=1,format=yuv420p[v];[1:a]atrim=80:90,asetpts=PTS-STARTPTS[r];[2:a]volume=0.3,adelay=1450|1450[d];[3:a]volume=0.3,adelay=6100|6100[c];[4:a]volume=0.9,adelay=7500|7500[h];\
[r][d][c][h]amix=inputs=4:normalize=0:duration=first,aformat=channel_layouts=stereo[s]" \
 -map "[v]" -map "[s]" -t 10 -c:v libx264 -crf 16 -c:a aac -b:a 192k raw/S01-E06-3.mp4
echo -n "v3 "; ffprobe -v error -show_entries format=duration -of csv=p=0 raw/S01-E06-3.mp4
fi
# v4: v3 last frame -> sticky-note clip 0-2.6s (the later part where she drops the note into the tea is not used) -> calendar
# monitor frames 4.08s (build/e06_4.py, 5th arg) -> lean-back clip 3.9-5.04s slowed 2.5x + hold; room tone, soft knock at 8.6s
# sound_dir also needs: knock.mp3 (a85a7bd8)
if [ -n "$5" ]; then
ffmpeg -v error -y -loop 1 -t 0.5 -i frames/E06-3-last.png -i raw/E06-4-ai.mp4 -framerate 24 -i $5/%04d.png -i $A/room.mp3 -i $A/knock.mp3 -filter_complex \
"[0:v]$V[p];[1:v]$V,split[x][y];[x]trim=0:2.6,setpts=PTS-STARTPTS[a];[y]trim=3.9:5.04,setpts=2.5*(PTS-STARTPTS),minterpolate=fps=24:mi_mode=blend,tpad=stop_mode=clone:stop_duration=1.2[c];[2:v]setsar=1,format=yuv420p[b];\
[p][a]xfade=transition=fade:duration=0.5:offset=0[pa];[pa][b]xfade=transition=fade:duration=0.3:offset=2.3[pab];[pab][c]xfade=transition=fade:duration=0.3:offset=6.08[v];\
[3:a]atrim=100:110,asetpts=PTS-STARTPTS[r];[4:a]atrim=1.82:3.5,asetpts=PTS-STARTPTS,volume=0.6,afade=t=out:st=1.4:d=0.28,adelay=8600|8600[k];[r][k]amix=inputs=2:normalize=0:duration=first,aformat=channel_layouts=stereo[s]" \
 -map "[v]" -map "[s]" -t 10 -c:v libx264 -crf 16 -c:a aac -b:a 192k raw/S01-E06-4.mp4
echo -n "v4 "; ffprobe -v error -show_entries format=duration -of csv=p=0 raw/S01-E06-4.mp4
fi
