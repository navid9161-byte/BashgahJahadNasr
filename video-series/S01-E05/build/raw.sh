#!/bin/bash
# Encodes raw/S01-E05-1.mp4 (-2 with 3rd arg, -3 with 4th, -4 with 5th). Usage: build/raw.sh <sound_dir> <phone1_dir|-> [frames2_dir|-] [frames3_dir|-] [frames4_dir]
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
if [ -n "$3" ] && [ "$3" != "-" ]; then
ffmpeg -v error -y -framerate 24 -i $3/%04d.png -i raw/E05-2-ai.mp4 -i $A/room.mp3 -i $A/ring.mp3 -filter_complex \
"[0:v]setsar=1,format=yuv420p[a];[1:v]$V,trim=0:5,setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1:a=0[v];[2:a]atrim=20:30,asetpts=PTS-STARTPTS[r];[3:a]atrim=0:1.4,asetpts=PTS-STARTPTS,volume=0.35,afade=t=out:st=1.2:d=0.2,adelay=8600|8600[g];[r][g]amix=inputs=2:normalize=0:duration=first,aformat=channel_layouts=stereo[s]" \
 -map "[v]" -map "[s]" -t 10 -c:v libx264 -crf 16 -c:a aac -b:a 192k raw/S01-E05-2.mp4
echo -n "v2 "; ffprobe -v error -show_entries format=duration -of csv=p=0 raw/S01-E05-2.mp4
fi
# v3: Hossein on the phone 3.0s + laptop three-way match frames 3.6s (build/e05_3.py, 4th arg) + truck clip 2.2-5.0s with 0.6s hold
# sound_dir also needs: site.mp3 (938d3f9b), room.mp3 (08bdfe0c), idle.mp3 (0752d086); the chequebook hook moved to v4
if [ -n "$4" ] && [ "$4" != "-" ]; then
ffmpeg -v error -y -i raw/E05-3-ai-a.mp4 -framerate 24 -i $4/%04d.png -i raw/E05-3-ai-b.mp4 -i $A/site.mp3 -i $A/room.mp3 -i $A/idle.mp3 -f lavfi -t 0.06 -i "anoisesrc=c=white:a=0.5" -filter_complex \
"[0:v]$V,trim=0:3,setpts=PTS-STARTPTS[a];[1:v]setsar=1,format=yuv420p[b];[2:v]$V,trim=2.2:5,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=0.6[c];[a][b][c]concat=n=3:v=1:a=0[v];\
[3:a]atrim=3:13,asetpts=PTS-STARTPTS,volume='if(lt(t,3),0.35,if(lt(t,6.6),0,0.25))':eval=frame[s1];[4:a]atrim=20:30,asetpts=PTS-STARTPTS,volume='if(between(t,3,6.6),1,0)':eval=frame[r];\
[5:a]atrim=10:20,asetpts=PTS-STARTPTS,volume='if(lt(t,6.6),0,0.2)':eval=frame[i];[6:a]highpass=f=2500,afade=t=out:d=0.06,volume=0.25,adelay=5300|5300[k];\
[s1][r][i][k]amix=inputs=4:normalize=0:duration=first,aformat=channel_layouts=stereo[aud]" \
 -map "[v]" -map "[aud]" -t 10 -c:v libx264 -crf 16 -c:a aac -b:a 192k raw/S01-E05-3.mp4
echo -n "v3 "; ffprobe -v error -show_entries format=duration -of csv=p=0 raw/S01-E05-3.mp4
fi
# v4: restocked shed clip 3.5s + frames from build/e05_4.py (5th arg: phone 2.5s, laptop 2.4s, finance desk 1.6s)
# sound_dir also needs: site.mp3 (938d3f9b), room.mp3 (08bdfe0c), cheque.mp3 (a8bd1e00)
if [ -n "$5" ]; then
ffmpeg -v error -y -i raw/E05-4-ai.mp4 -framerate 24 -i $5/%04d.png -i $A/site.mp3 -i $A/room.mp3 -i $A/cheque.mp3 -f lavfi -t 0.06 -i "anoisesrc=c=white:a=0.5" -filter_complex \
"[0:v]$V,trim=0:3.5,setpts=PTS-STARTPTS[a];[1:v]setsar=1,format=yuv420p[b];[a][b]concat=n=2:v=1:a=0[v];\
[2:a]atrim=3:13,asetpts=PTS-STARTPTS,volume='if(lt(t,3.5),0.35,if(lt(t,6),0.15,0))':eval=frame[s1];[3:a]atrim=20:30,asetpts=PTS-STARTPTS,volume='if(lt(t,6),0,1)':eval=frame[r];\
[4:a]volume=0.6,adelay=8700|8700[q];[5:a]highpass=f=2500,afade=t=out:d=0.06,volume=0.25,adelay=3950|3950[k];\
[s1][r][q][k]amix=inputs=4:normalize=0:duration=first,aformat=channel_layouts=stereo[aud]" \
 -map "[v]" -map "[aud]" -t 10 -c:v libx264 -crf 16 -c:a aac -b:a 192k raw/S01-E05-4.mp4
echo -n "v4 "; ffprobe -v error -show_entries format=duration -of csv=p=0 raw/S01-E05-4.mp4
fi
