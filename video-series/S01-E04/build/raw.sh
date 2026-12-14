#!/bin/bash
# Encodes raw/S01-E04-{1,3,4}.mp4. Usage: build/raw.sh <sound_dir> <frames3_dir> <phone4_dir>
# sound_dir: fresh Epidemic downloads site.mp3 (938d3f9b), room.mp3 (08bdfe0c), truck.mp3 (d3130c81), idle.mp3 (0752d086)
set -e; A=$1; F3=$2; P4=$3; V="fps=24,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p"
# v1: Arman still 0.6s + clip A 5s + clip B 4.4s; quiet site ambience
ffmpeg -v error -y -loop 1 -t 0.6 -framerate 24 -i frames/E04-1-arman.png -i raw/E04-1-ai-a.mp4 -t 4.4 -i raw/E04-1-ai-b.mp4 -i $A/site.mp3 -filter_complex \
"[0:v]$V[a];[1:v]$V[b];[2:v]$V[c];[a][b][c]concat=n=3:v=1:a=0[v];[3:a]atrim=3:12.4,asetpts=PTS-STARTPTS,volume=0.35,adelay=600|600,aformat=channel_layouts=stereo,apad[s]" \
 -map "[v]" -map "[s]" -t 10 -c:v libx264 -crf 16 -c:a aac -b:a 192k raw/S01-E04-1.mp4
# v3: laptop/still frames; office room tone + truck from 9.3s
ffmpeg -v error -y -framerate 24 -i $F3/%04d.png -i $A/room.mp3 -i $A/truck.mp3 -filter_complex \
"[1:a]atrim=20:30,asetpts=PTS-STARTPTS[r];[2:a]atrim=6:6.7,asetpts=PTS-STARTPTS,volume=0.5,afade=t=in:d=0.5,adelay=9300|9300[t];[r][t]amix=inputs=2:normalize=0:duration=first,aformat=channel_layouts=stereo[a]" \
 -map 0:v -map "[a]" -t 10 -c:v libx264 -crf 16 -pix_fmt yuv420p -c:a aac -b:a 192k raw/S01-E04-3.mp4
# v4: truck clip 4.5s + phone frames; idle truck ambience, tap click at 5.8s
ffmpeg -v error -y -t 4.5 -i raw/E04-4-ai.mp4 -framerate 24 -i $P4/%04d.png -i $A/idle.mp3 -f lavfi -t 0.06 -i "anoisesrc=c=white:a=0.5" -filter_complex \
"[0:v]$V[a];[1:v]setsar=1,format=yuv420p[b];[a][b]concat=n=2:v=1:a=0[v];[2:a]atrim=10:20,asetpts=PTS-STARTPTS,volume='if(lt(t,4.5),0.25,0.15)':eval=frame[i];[3:a]highpass=f=2500,afade=t=out:d=0.06,volume=0.25,adelay=5800|5800[c];[i][c]amix=inputs=2:normalize=0:duration=first,aformat=channel_layouts=stereo[aud]" \
 -map "[v]" -map "[aud]" -t 10 -c:v libx264 -crf 16 -c:a aac -b:a 192k raw/S01-E04-4.mp4
for n in 1 3 4; do echo -n "v$n "; ffprobe -v error -show_entries format=duration -of csv=p=0 raw/S01-E04-$n.mp4; ffmpeg -i raw/S01-E04-$n.mp4 -af volumedetect -f null - 2>&1 | grep mean_vol; done
