"""Beat times (video time = voice time + 0.15 s lead) for the microwave 3D page, from work/words.json."""
import json
W = json.load(open('/home/claude/el/work/words.json')); LEAD = .15
K = {
 'press': (1, 'presses', 'నొక్కాడు'), 'china': (1, 'China', 'చైనాలో'), 'speed': (1, '75', '75'), 'highway': (1, 'car', 'కారు'), 'yet': (1, 'Yet', 'అయినా'), 'cm': (1, 'centimetre', 'సెంటీమీటర్'), 'how': (1, 'How', 'అసలు'),
 'ride': (2, 'ride', 'వెళ్దాం'), 'request': (2, 'request', 'రిక్వెస్ట్'), 'computer': (2, 'computer', 'కంప్యూటర్‌కి'),
 'motor': (3, 'motor', 'మోటార్'), 'wheel': (3, 'wheel', 'చక్రాన్ని'), 'ropes': (3, 'ropes', 'తాళ్లని'), 'cw': (3, 'counterweight', 'బరువు'),
 'encoder': (4, 'encoder', 'ఎన్‌కోడర్'), 'turns': (4, 'turns', 'తిరిగిందో'), 'far': (4, 'far', 'దూరం'),
 'stretch': (5, 'stretch', 'సాగుతాయి'), 'drift': (5, 'drift', 'తప్పొచ్చు'), 'magnets': (5, 'magnets', 'మ్యాగ్నెట్లు'), 'correct': (5, 'correct', 'సరిచేయడానికి'),
 'floor4': (6, 'floor', 'నాలుగో'), 'down': (6, 'down', 'కిందకి'), 'up': (6, 'up', 'పైకి'), 'wait': (6, 'wait', 'ఆగాలి'),
 'near': (7, 'Near', 'ఏడో'), 'left': (7, 'left', 'దూరం'), 'slows': (7, 'slows', 'తగ్గిస్తుంది'),
 'brake': (8, 'brake', 'బ్రేక్'), 'level': (8, 'level', 'సమానంగా'),
 'passengers': (9, 'passengers', 'కొత్తవాళ్ల'), 'lifts': (9, 'lifts', 'లేచి'),
 'stood': (10, 'stood', 'నిలబడ్డాడు'), 'counting': (10, 'counting', 'లెక్కపెడుతూ'), 'button': (10, 'button', 'బటన్'), 'calc': (10, 'continuous', 'ఆగని'),
}
out = {}
for li, lang in enumerate(('en', 'te')):
    b = {}; L = W[lang]
    for k, (ln, en, te) in K.items():
        key = en if lang == 'en' else te; ws = L[ln - 1]['words']
        hit = [w for w in ws if w[0].startswith(key)] or [w for w in ws if key in w[0]]
        assert hit, (lang, k, key); b[k] = round(hit[0][1] + LEAD, 3)
    for i, l in enumerate(L): b[f'L{i+1}'] = round(l['s'] + LEAD, 3); b[f'L{i+1}e'] = round(l['e'] + LEAD, 3)
    out[lang] = b
open('/home/claude/why-channel-studio/pipeline/why_engine/productions/elevator/media/beats.js', 'w').write('window.MW_BEATS = ' + json.dumps(out) + ';\n')
for lang in out: print(lang, out[lang])
