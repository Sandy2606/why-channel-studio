"""Render the world shots of the plan in resumable 45-frame chunks with 2 workers (stops after a time budget).
python3 rshots.py <work_dir> <budget_seconds> [langs]"""
import json, os, subprocess, sys, time, glob
WD, BUDGET = sys.argv[1], float(sys.argv[2]); LANGS = sys.argv[3].split(',') if len(sys.argv) > 3 else ['en', 'te']
BIN = '/home/claude/why-channel-studio/videos/2026-12-21_hampi/world/hampi'
OUT = f'{WD}/shots'; os.makedirs(OUT, exist_ok=True)
CH = 45; t_start = time.time()
jobs = []
for L in LANGS:
    for s in json.load(open(f'{WD}/plan_{L}.json'))['shots']:
        if s['kind'] != 'world': continue
        for c0 in range(0, s['frames'], CH):
            n = min(CH, s['frames'] - c0); p = f"{OUT}/{L}_{s['name']}_{c0:05d}.mp4"
            if not os.path.exists(p): jobs.append((p, s['name'], c0, n, s['args']))
print(len(jobs), 'chunks to do', flush=True)
def start(j):
    p, name, c0, n, args = j
    cmd = f"{BIN} {name} 1080 1920 {c0} {n} 30 " + ' '.join(f'{k}={v}' for k, v in args.items())
    enc = f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -framerate 30 -i - -c:v libx264 -preset veryfast -crf 15 -pix_fmt yuv420p {p}.part.mp4 && mv {p}.part.mp4 {p}"
    return subprocess.Popen(f"{cmd} | {enc}", shell=True)
running = []
while jobs or running:
    while jobs and len(running) < 2 and time.time() - t_start < BUDGET:
        running.append(start(jobs.pop(0)))
    running = [r for r in running if r.poll() is None]
    if not running and (not jobs or time.time() - t_start >= BUDGET): break
    time.sleep(1)
left = sum(1 for L in LANGS for s in json.load(open(f'{WD}/plan_{L}.json'))['shots'] if s['kind'] == 'world'
           for c0 in range(0, s['frames'], CH) if not os.path.exists(f"{OUT}/{L}_{s['name']}_{c0:05d}.mp4"))
print('remaining chunks', left, 'elapsed', round(time.time() - t_start), flush=True)
