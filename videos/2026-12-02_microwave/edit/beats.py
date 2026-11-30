"""Beat times (video time = voice time + 0.15 s lead) for the microwave 3D page, from work/words.json."""
import json
W = json.load(open('work/words.json')); LEAD = .15
K = {  # name: (line, en word, te word)
 'look': (2, 'look', 'లోపలికి'), 'behind': (2, 'Behind', 'గోడ'), 'magnetron': (2, 'magnetron', 'మ్యాగ్నెట్రాన్'), 'electricity': (2, 'electricity', 'కరెంట్'),
 'waves': (2, 'invisible', 'కనిపించని'), 'microwaves': (2, 'microwaves', 'మైక్రోవేవ్స్'),
 'channel': (3, 'metal', 'లోహపు'), 'box': (3, 'box', 'లోపలికి'), 'bounce': (3, 'bounce', 'గోడలకి'), 'food': (3, 'pass', 'ఫుడ్'),
 'zoom': (4, 'Zoom', 'ఒక్క'), 'grain': (4, 'grain', 'మెతుకుని'), 'water': (4, 'water', 'నీటి'), 'positive': (4, 'positive', 'పాజిటివ్'), 'negative': (4, 'negative', 'నెగటివ్'),
 'field': (5, 'electric', 'ఎలక్ట్రిక్'), 'swings': (5, 'swings', 'అటూ'), 'billion': (5, '2.45', '245'), 'trying': (5, 'trying', 'తిరగడానికి'), 'passing': (5, 'passing', 'శక్తిని'),
 'random': (6, 'random', 'వేగంగా'), 'temperature': (6, 'temperature', 'వేడెక్కుతుంది'), 'heat': (6, 'invisible', 'కనిపించని'),
 'even': (7, 'even', 'ఒకేలా'), 'outer': (7, 'Outer', 'బయటి'), 'centre': (7, 'centre', 'మధ్య'), 'burns': (7, 'bite', 'నాలుక'), 'cold': (7, 'next', 'పక్క'),
 'overlap': (8, 'overlap', 'కలిసి'), 'stronger': (8, 'stronger', 'బలంగా'), 'weaker': (8, 'weaker', 'బలహీనంగా'), 'plate': (8, 'plate', 'ప్లేట్'), 'carrying': (8, 'carrying', 'ఫుడ్‌ని'),
 'door': (9, 'door', 'డోర్'), 'wave12': (9, 'These', 'తరంగాల'), 'cm': (9, '12', '12'), 'holes': (9, 'holes', 'రంధ్రాలు'), 'block': (9, 'block', 'లోపలే'), 'light': (9, 'light', 'వెలుతురు'),
 'oven': (10, 'normal', 'మామూలు'), 'straight': (10, 'microwave', 'మైక్రోవేవ్'), 'itself': (10, 'biryani', 'బిర్యానీయే'),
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
open('/home/claude/why-channel-studio/pipeline/why_engine/productions/microwave/media/beats.js', 'w').write('window.MW_BEATS = ' + json.dumps(out) + ';\n')
for lang in out: print(lang, out[lang])
