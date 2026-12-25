#!/bin/bash
# Encodes raw/S01-E07-N.mp4. Usage: build/raw.sh <sound_dir> <v1:1|-> [v2 frames dir from build/e07_2.py|-] [v3 frames dir from build/e07_3.py|-] [v4 frames dir from build/e07_4.py]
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
# v2: laptop frames 0-6s (build/e07_2.py) + contractor lean-in clip 0.7-5.04s, 0.3s crossfade at 5.7; room tone, click 2.7s
# sound_dir also needs: click.mp3 (78e23a2d)
if [ -n "$3" ] && [ "$3" != "-" ]; then
ffmpeg -v error -y -framerate 24 -i $3/%04d.png -i raw/E07-2-ai.mp4 -i $A/room.mp3 -i $A/click.mp3 -filter_complex \
"[0:v]setsar=1,format=yuv420p[a];[1:v]$V,trim=0.7:5.04,setpts=PTS-STARTPTS[b];[a][b]xfade=transition=fade:duration=0.3:offset=5.7[v];\
[2:a]atrim=130:140,asetpts=PTS-STARTPTS[r];[3:a]volume=0.5,adelay=2700|2700[c];[r][c]amix=inputs=2:normalize=0:duration=first,aformat=channel_layouts=stereo[s]" \
 -map "[v]" -map "[s]" -t 10 -c:v libx264 -crf 16 -c:a aac -b:a 192k raw/S01-E07-2.mp4
echo -n "v2 "; ffprobe -v error -show_entries format=duration -of csv=p=0 raw/S01-E07-2.mp4
fi
# v3: laptop frames 0-6s (build/e07_3.py) + contractor hand-on-chest clip 0.7-5.04s, 0.3s crossfade at 5.7; room tone, success chime 4.1s
# sound_dir also needs: chime.mp3 (aaa20ea0)
if [ -n "$4" ] && [ "$4" != "-" ]; then
ffmpeg -v error -y -framerate 24 -i $4/%04d.png -i raw/E07-3-ai.mp4 -i $A/room.mp3 -i $A/chime.mp3 -filter_complex \
"[0:v]setsar=1,format=yuv420p[a];[1:v]$V,trim=0.7:5.04,setpts=PTS-STARTPTS[b];[a][b]xfade=transition=fade:duration=0.3:offset=5.7[v];\
[2:a]atrim=140:150,asetpts=PTS-STARTPTS[r];[3:a]volume=0.35,adelay=4100|4100[c];[r][c]amix=inputs=2:normalize=0:duration=first,aformat=channel_layouts=stereo[s]" \
 -map "[v]" -map "[s]" -t 10 -c:v libx264 -crf 16 -c:a aac -b:a 192k raw/S01-E07-3.mp4
echo -n "v3 "; ffprobe -v error -show_entries format=duration -of csv=p=0 raw/S01-E07-3.mp4
fi
# v4: frames a/ 0-6.9s (build/e07_4.py) -> Arman phone-lights clip 2.3-5.04s (xfade 0.3 at 6.6) -> incoming-call frames c/ (xfade 0.3 at 9.04)
# room tone, click 1.0s, chime 2.7s, phone vibration from 6.6s, ring 9.0s; sound_dir also needs vib.mp3 (921e61f3), ring.mp3 (21cd4e92)
if [ -n "$5" ]; then
ffmpeg -v error -y -framerate 24 -i $5/a/%04d.png -i raw/E07-4-ai.mp4 -framerate 24 -i $5/c/%04d.png -i $A/room.mp3 -i $A/click.mp3 -i $A/chime.mp3 -i $A/vib.mp3 -i $A/ring.mp3 -filter_complex \
"[0:v]setsar=1,format=yuv420p,trim=0:6.9[a];[1:v]$V,trim=2.3:5.04,setpts=PTS-STARTPTS[b];[2:v]setsar=1,format=yuv420p[c];[a][b]xfade=transition=fade:duration=0.3:offset=6.6[ab];[ab][c]xfade=transition=fade:duration=0.3:offset=9.04[v];\
[3:a]atrim=150:160,asetpts=PTS-STARTPTS[r];[4:a]volume=0.5,adelay=1000|1000[k];[5:a]volume=0.35,adelay=2700|2700[h];\
[6:a]atrim=0.2:3.0,asetpts=PTS-STARTPTS,volume=0.5,afade=t=out:st=2.4:d=0.4,adelay=6600|6600[w];[7:a]atrim=1.15,asetpts=PTS-STARTPTS,volume=0.4,adelay=9000|9000[g];\
[r][k][h][w][g]amix=inputs=5:normalize=0:duration=first,aformat=channel_layouts=stereo[s]" \
 -map "[v]" -map "[s]" -t 10 -c:v libx264 -crf 16 -c:a aac -b:a 192k raw/S01-E07-4.mp4
echo -n "v4 "; ffprobe -v error -show_entries format=duration -of csv=p=0 raw/S01-E07-4.mp4
fi
