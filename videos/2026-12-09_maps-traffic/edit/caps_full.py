"""Caption words for the full Maps Short from plan_<L>.json (voice placements) + word timings. python3 caps_full.py <lang>
Lines without word timings (R, V2) get words spread over the take by length."""
import sys, json, subprocess
L = sys.argv[1]; FU, VO = '/home/claude/maps/full', '/home/claude/maps/voice'
plan = json.load(open(f'{FU}/plan_{L}.json')); W = json.load(open(f'{VO}/words_v4.json'))
TXT = {'en': {'R': 'Oh, shit! Fifteen minutes of traffic?', 'V2': 'There it is! Look at all these cars.'},
       'te': {'R': 'అబ్బా! ఇంకో పదిహేను నిమిషాల ట్రాఫిక్కా?', 'V2': 'అదిగో! అక్కడ ఎన్ని కార్లు ఉన్నాయో చూడండి.'}}[L]
dur = lambda p: float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
caps = []
for gi, (k, at) in enumerate(plan['vox']):
    ws = W.get(f'{L}_{k}')
    if not ws:
        words = TXT[k].split(); d = dur(f'{VO}/{L}_{k}.mp3') - .15; tot = sum(len(w) + 2 for w in words); s = .05; ws = []
        for w in words: dd = d * (len(w) + 2) / tot; ws.append((w, s, s + dd)); s += dd
    for w, a, b in ws: caps.append({'w': w, 's': round(at + a, 3), 'e': round(at + b, 3), 'g': gi})
json.dump(caps, open(f'{FU}/caps_{L}.json', 'w'), ensure_ascii=False)
print('caps', L, len(caps))
