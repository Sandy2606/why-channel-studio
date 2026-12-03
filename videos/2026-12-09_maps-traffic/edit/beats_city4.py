"""Beats for city4 (page t=0 = Reveal Lens on F) from the voice durations + ElevenLabs word timings. Writes productions/maps/media/beats_maps.json"""
import json, subprocess
VO = '/home/claude/maps/voice'
W = json.load(open(f'{VO}/words_v4.json'))
dur = lambda f: float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
def word(L, k, i): return W[f'{L}_{k}'][i][1]
out = {}
for L in ('en', 'te'):
    d = {k: dur(f'{VO}/{L}_{k}.mp3') for k in ('F', 'D', 'V2', 'A', 'S1', 'S2', 'S3', 'S4')}
    b = {'F': 0.0}
    b['D'] = round(d['F'] + .35, 3)
    b['V2'] = round(b['D'] + d['D'] + .6, 3)
    b['A'] = round(b['V2'] + d['V2'] + .4, 3)
    b['Aph'] = round(b['A'] + (word(L, 'A', 11) if L == 'en' else word(L, 'A', 7)), 3)          # "Their" / "వాటిలో"
    b['S1'] = round(b['A'] + d['A'] + .4, 3)
    b['S2'] = round(b['S1'] + d['S1'] + .35, 3)
    b['S3'] = round(b['S2'] + d['S2'] + .35, 3)
    b['S3u'] = round(b['S3'] + (word(L, 'S3', 4) if L == 'en' else word(L, 'S3', 3)), 3)       # "Usually" / "మామూలుగా"
    b['S3n'] = round(b['S3'] + (word(L, 'S3', 10) if L == 'en' else word(L, 'S3', 9)), 3)      # "Right now?" / "ఇప్పుడు?"
    b['S4'] = round(b['S3'] + d['S3'] + .5, 3)
    b['S4r'] = round(b['S4'] + (word(L, 'S4', 6) if L == 'en' else word(L, 'S4', 6)), 3)       # "Reports" / "యాక్సిడెంట్లు"
    b['end'] = round(b['S4'] + d['S4'] + 1.4, 3)
    out[L] = b
json.dump(out, open('/home/claude/why-channel-studio/pipeline/why_engine/productions/maps/media/beats_maps.json', 'w'), indent=1)
print(json.dumps(out, indent=1))
