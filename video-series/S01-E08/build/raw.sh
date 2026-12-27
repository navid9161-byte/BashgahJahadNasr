#!/bin/bash
# Encodes raw/S01-E08-N.mp4. Usage: build/raw.sh <sound_dir> <v1 frames dir from build/e08_1.py|-> [v2 frames dir from build/e08_2.py|-] [v3 frames dir from build/e08_3.py|-] [v4 frames dir from build/e08_4.py]
# sound_dir: fresh Epidemic downloads room.mp3 (08bdfe0c), click.mp3 (78e23a2d), pencil.mp3 (43f24449)
set -e; A=$1; V="fps=24,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p"
if [ "$2" != "-" ]; then
# v1: pickup frames 0-1.2s -> Arman on the phone (clip A 0-4.4s, xfade 0.3 at 0.9) -> sketch + reach for laptop (clip B, xfade 0.3 at 5.0)
# room tone, tap 0.6s, pencil 5.1-7.9s
ffmpeg -v error -y -framerate 24 -i $2/%04d.png -i raw/E08-1-ai-a.mp4 -i raw/E08-1-ai-b.mp4 -i $A/room.mp3 -i $A/click.mp3 -i $A/pencil.mp3 -filter_complex \
"[0:v]setsar=1,format=yuv420p[p];[1:v]$V,trim=0:4.4,setpts=PTS-STARTPTS[a];[2:v]$V,setpts=PTS-STARTPTS[b];[p][a]xfade=transition=fade:duration=0.3:offset=0.9[pa];[pa][b]xfade=transition=fade:duration=0.3:offset=5.0[v];\
[3:a]atrim=160:170,asetpts=PTS-STARTPTS[r];[4:a]volume=0.5,adelay=600|600[k];[5:a]atrim=2:4.8,asetpts=PTS-STARTPTS,volume=0.6,afade=t=in:d=0.2,afade=t=out:st=2.4:d=0.4,adelay=5100|5100[w];\
[r][k][w]amix=inputs=3:normalize=0:duration=first,aformat=channel_layouts=stereo[s]" \
 -map "[v]" -map "[s]" -t 10 -c:v libx264 -crf 16 -c:a aac -b:a 192k raw/S01-E08-1.mp4
echo -n "v1 "; ffprobe -v error -show_entries format=duration -of csv=p=0 raw/S01-E08-1.mp4
fi
# v2: all frames from build/e08_2.py; room tone, letter attached (paper drop) 3.6s, send click 4.8s, approved chime 6.2s
# sound_dir also needs: drop.mp3 (cda39aae), chime.mp3 (aaa20ea0)
if [ -n "$3" ] && [ "$3" != "-" ]; then
ffmpeg -v error -y -framerate 24 -i $3/%04d.png -i $A/room.mp3 -i $A/drop.mp3 -i $A/click.mp3 -i $A/chime.mp3 -filter_complex \
"[0:v]setsar=1,format=yuv420p[v];[1:a]atrim=170:180,asetpts=PTS-STARTPTS[r];[2:a]volume=0.5,adelay=3550|3550[d];[3:a]volume=0.5,adelay=4800|4800[k];[4:a]volume=0.35,adelay=6200|6200[h];\
[r][d][k][h]amix=inputs=4:normalize=0:duration=first,aformat=channel_layouts=stereo[s]" \
 -map "[v]" -map "[s]" -t 10 -c:v libx264 -crf 16 -c:a aac -b:a 192k raw/S01-E08-2.mp4
echo -n "v2 "; ffprobe -v error -show_entries format=duration -of csv=p=0 raw/S01-E08-2.mp4
fi
# v3: frames 0-7s (build/e08_3.py) + Arman studies the schedule wall (clip 1.7-5.04s, xfade 0.3 at 6.7); room tone, chime 1.0s, click 4.1s
if [ -n "$4" ] && [ "$4" != "-" ]; then
ffmpeg -v error -y -framerate 24 -i $4/%04d.png -i raw/E08-3-ai.mp4 -i $A/room.mp3 -i $A/chime.mp3 -i $A/click.mp3 -filter_complex \
"[0:v]setsar=1,format=yuv420p[a];[1:v]$V,trim=1.7:5.04,setpts=PTS-STARTPTS[b];[a][b]xfade=transition=fade:duration=0.3:offset=6.7[v];\
[2:a]atrim=180:190,asetpts=PTS-STARTPTS[r];[3:a]volume=0.3,adelay=1000|1000[h];[4:a]volume=0.5,adelay=4100|4100[k];[r][h][k]amix=inputs=3:normalize=0:duration=first,aformat=channel_layouts=stereo[s]" \
 -map "[v]" -map "[s]" -t 10 -c:v libx264 -crf 16 -c:a aac -b:a 192k raw/S01-E08-3.mp4
echo -n "v3 "; ffprobe -v error -show_entries format=duration -of csv=p=0 raw/S01-E08-3.mp4
fi
# v4: frames 0-6s (build/e08_4.py) + Hossein sends the crew to stake out the wall (clip 0-4.3s, xfade 0.3 at 5.7);
# room tone 0-3.3 then site ambience, notification chime 3.65s, hammer from 8.9s, short distant siren 8.5s (hook to story 9)
if [ -n "$5" ]; then
ffmpeg -v error -y -framerate 24 -i $5/%04d.png -i raw/E08-4-ai.mp4 -i $A/room.mp3 -i $A/site.mp3 -i $A/chime.mp3 -i $A/hammer.mp3 -i $A/siren.mp3 -filter_complex \
"[0:v]setsar=1,format=yuv420p[a];[1:v]$V,trim=0:4.3,setpts=PTS-STARTPTS[b];[a][b]xfade=transition=fade:duration=0.3:offset=5.7[v];\
[2:a]atrim=190:200,asetpts=PTS-STARTPTS,afade=t=out:st=3.1:d=0.4[r];[3:a]atrim=10:20,asetpts=PTS-STARTPTS,volume=0.8,afade=t=in:st=3.1:d=0.5[st];\
[4:a]volume=0.35,adelay=3650|3650[h];[5:a]atrim=1.3:3,asetpts=PTS-STARTPTS,volume=0.6,adelay=8800|8800[k];[6:a]volume=0.22,afade=t=in:d=0.3,adelay=8500|8500[sr];\
[r][st][h][k][sr]amix=inputs=5:normalize=0:duration=first,aformat=channel_layouts=stereo[s]" \
 -map "[v]" -map "[s]" -t 10 -c:v libx264 -crf 16 -c:a aac -b:a 192k raw/S01-E08-4.mp4
echo -n "v4 "; ffprobe -v error -show_entries format=duration -of csv=p=0 raw/S01-E08-4.mp4
fi
