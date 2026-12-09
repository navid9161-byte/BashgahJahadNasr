"""Assemble one 10-second episode video: upscale, overlays (clock, subtitles, headline, bar) and sound.

Usage: python3 assemble.py <story_dir> <spec.json>
spec.json: list of videos, each:
  {"name": "S01-E01-1", "raw": "raw/S01-E01-1.mp4", "music_at": 40,
   "clock": [["clock-0730-corner.png", 0, 10]],
   "layers": [["E01-1-sub1.png", 3, 6], ...]}        # overlay PNG, start s, end s (fade 0.25 s); optional 4th item "out" = start visible, fade out over the span
Output: <story_dir>/out/<name>.mp4 and <story_dir>/out/<story>-full.mp4 (all videos joined).
Music: audio/theme.mp3 looped, starting at music_at seconds (keeps the theme continuous across videos).
"""
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
OV = os.path.join(ROOT, 'overlays')
THEME = os.path.join(ROOT, 'audio', 'theme.mp3')


def build(story, v):
    raw = os.path.join(story, v['raw'])
    out = os.path.join(story, 'out', v['name'] + '.mp4')
    inputs = ['-i', raw, '-stream_loop', '-1', '-i', THEME]
    layers = [(c, s, e, False) for c, s, e in v.get('clock', [])] + [(l[0], l[1], l[2], l[3] if len(l) > 3 else True) for l in v.get('layers', [])]
    for path, _, _, _ in layers:
        inputs += ['-loop', '1', '-t', '10', '-i', os.path.join(OV, path)]
    f = ['[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,setsar=1,format=yuv420p,trim=0:10,setpts=PTS-STARTPTS[v0]']
    cur = 'v0'
    for i, (path, s, e, fade) in enumerate(layers):
        idx = i + 2
        if fade == 'out':   # starts fully visible (e.g. flash on a cut), fades out
            f.append(f'[{idx}:v]format=rgba,fade=t=out:st={s}:d={e - s}:alpha=1[l{i}]')
        elif fade:
            f.append(f'[{idx}:v]format=rgba,fade=t=in:st={s}:d=0.25:alpha=1,fade=t=out:st={max(s, e - 0.25)}:d=0.25:alpha=1[l{i}]')
        else:
            f.append(f'[{idx}:v]format=rgba[l{i}]')
        f.append(f"[{cur}][l{i}]overlay=0:0:enable='between(t,{s},{e})'[v{i + 1}]")
        cur = f'v{i + 1}'
    m = v.get('music_at', 0) % 40
    amb = v.get('ambient', 0.85)
    f.append(f'[0:a]atrim=0:10,asetpts=PTS-STARTPTS,volume={amb}[amb]')
    f.append(f'[1:a]atrim={m}:{m + 10},asetpts=PTS-STARTPTS,volume={v.get("music", 0.45)}[mus]')
    fade_out = v.get('fade_out', 0.3)
    f.append(f'[amb][mus]amix=inputs=2:normalize=0,afade=t=out:st={10 - fade_out}:d={fade_out},loudnorm=I=-15:TP=-1.5[a]')
    cmd = ['ffmpeg', '-v', 'error', '-y'] + inputs + ['-filter_complex', ';'.join(f), '-map', f'[{cur}]', '-map', '[a]',
                                                      '-t', '10', '-c:v', 'libx264', '-crf', '19', '-preset', 'medium',
                                                      '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out]
    subprocess.run(cmd, check=True)
    return out


def main():
    story, spec = sys.argv[1], json.load(open(sys.argv[2], encoding='utf-8'))
    os.makedirs(os.path.join(story, 'out'), exist_ok=True)
    outs = [build(story, v) for v in spec]
    n = len(outs)
    ins = sum([['-i', o] for o in outs], [])
    chain = ''.join(f'[{i}:v]setsar=1[s{i}];' for i in range(n)) + ''.join(f'[s{i}][{i}:a]' for i in range(n)) + f'concat=n={n}:v=1:a=1[v][a]'
    full = os.path.join(story, 'out', os.path.basename(os.path.normpath(story)) + '-full.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', chain, '-map', '[v]', '-map', '[a]',
                    '-c:v', 'libx264', '-crf', '19', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', full], check=True)
    print('\n'.join(outs + [full]))


if __name__ == '__main__':
    main()
