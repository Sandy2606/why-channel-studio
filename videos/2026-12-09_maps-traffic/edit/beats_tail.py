"""Beats for tail.js (page t=0 = P1). The C5 footage (E1) is cut in by the edit between B and E2, so the page skips E1."""
import json, subprocess
VO = '/home/claude/maps/voice'; W = json.load(open(f'{VO}/words_v4.json'))
dur = lambda f: float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
w = lambda L, k, i: W[f'{L}_{k}'][i][1]
out = {}
for L in ('en', 'te'):
    d = {k: dur(f'{VO}/{L}_{k}.mp3') for k in ('P1', 'P2', 'B1', 'B2', 'E2')}
    b = {'P1': 0.0, 'P1d': d['P1'], 'P2': round(d['P1'] + .3, 3)}
    b['Ppast'] = round(b['P2'] + (w(L, 'P2', 5) if L == 'en' else w(L, 'P2', 3)), 3)        # "past" / "గతంలో"
    b['Pml'] = round(b['P2'] + (w(L, 'P2', 8) if L == 'en' else w(L, 'P2', 12)), 3)         # "Using" / "మెషీన్"
    b['Parr'] = round(b['P2'] + (w(L, 'P2', 20) if L == 'en' else w(L, 'P2', 19)), 3)       # "arrives" / "అంచనా"
    b['Pfast'] = round(b['P2'] + (w(L, 'P2', 21) if L == 'en' else w(L, 'P2', 21)), 3)      # "And suggests" / "త్వరగా"
    b['B1'] = round(b['P2'] + d['P2'] + .7, 3); b['B1d'] = d['B1']
    b['B2'] = round(b['B1'] + d['B1'] + .3, 3)
    b['B2w'] = w(L, 'B2', 6) if L == 'en' else w(L, 'B2', 7)                                # relative to B2: "But" / "కానీ"
    b['Bend'] = round(b['B2'] + d['B2'] + .7, 3)
    b['E2'] = round(b['Bend'] + .2, 3)
    b['E2know'] = w(L, 'E2', 12) if L == 'en' else w(L, 'E2', 6)                            # "you know how…" / "దాని వెనకాల"
    b['E2you'] = w(L, 'E2', 18) if L == 'en' else w(L, 'E2', 12)                            # "Your phone" / "మీ ఫోన్"
    b['E2help'] = w(L, 'E2', 24) if L == 'en' else w(L, 'E2', 16)                           # "It can help" / "మిగతా"
    b['E2d'] = d['E2']
    b['end'] = round(b['E2'] + d['E2'] + 4.8, 3)                                            # room for the closing line + CTA over the moving scene
    out[L] = b
json.dump(out, open('/home/claude/why-channel-studio/pipeline/why_engine/productions/maps/media/beats_tail.json', 'w'), indent=1)
print(json.dumps(out))
