"""WF-02 preview: a section of the film with its final mix and captions (no CTA card).
python3 preview.py <work_dir> <lang> <video_section.mp4> <a> <b> <out.mp4>
The section video was rendered with RANGE=a:b. Audio = the full mix (mix.py) cut to a..b; captions = the same ASS style as finalize.py, shifted by -a."""
import json, os, subprocess, sys
REPO = '/home/claude/why-channel-studio'; R = REPO + '/pipeline/why_engine/render'
sys.path.insert(0, R); sys.path.insert(0, REPO + '/pipeline/style_v2')
import finalize
WD, L, V, a, b, OUT = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5]), sys.argv[6]
full = f'{WD}/mix_{L}_yt.wav'
if not os.path.exists(full):
    subprocess.run([sys.executable, R + '/mix.py', f'{WD}/cues_{L}.json', f'{WD}/bed_{L}_yt.wav', full, '--voice', f'{WD}/voice_{L}_yt.wav', '--sfx', REPO + '/sfx'], check=True)
caps = [dict(w, s=round(w['s'] - a, 3), e=round(w['e'] - a, 3)) for w in json.load(open(f'{WD}/caps_{L}.json')) if w['e'] > a and w['s'] < b]
ass = OUT.replace('.mp4', '.ass'); finalize.write_ass(ass, caps, L, 'yt', 999, 2.0)
fonts = '/home/claude/cm_fonts'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', V, '-ss', str(a), '-t', str(b - a), '-i', full, '-vf', f"ass={ass}:fontsdir={fonts}",
                '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT], check=True)
print('wrote', OUT)
