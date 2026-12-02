"""v3 beats (video time = voice time + 0.15 s lead) → productions/upi/media/beats.js"""
import json
W = json.load(open('/home/claude/upi/work/words3.json')); LEAD = .15
K = {'scan': ('1a', 'scans', 'స్కాన్'), 'pin': ('1a', 'PIN', 'PIN'), 'simple': ('1b', 'Simple', 'చాలా'), 'come': ('1b', 'Come', 'రండి'), 'timer': ('1b', 'timer', 'టైమర్'),
 'encrypted': ('2', 'encrypted', 'ఎన్‌క్రిప్ట్'), 'request': ('2', 'request', 'రిక్వెస్ట్'),
 'appbank': ('3', "app's", 'యాప్'), 'switch': ('3', 'switch', 'స్విచ్‌కి'), 'npci': ('3', 'NPCI', 'NPCI'), 'where': ('4a', 'But', 'కానీ'),
 'qr': ('4', 'QR', 'QR'), 'upiid': ('4', 'UPI', 'UPI'), 'sellerbank': ('4', "seller's", 'చాయ్‌వాలా'),
 'asks': ('5', 'asks', 'అడుగుతుంది'), 'pinok': ('5', 'PIN', 'PIN'), 'money': ('5', 'money', 'డబ్బులున్నాయా'), 'takes': ('5', 'takes', 'తీసేస్తుంది'),
 'adds': ('6', 'adds', 'వేస్తుంది'), 'report': ('7', 'report', 'రిపోర్ట్'), 'done': ('7', 'tick', 'టిక్'), 'stall': ('7', 'stall', 'స్టాల్‌లో'),
 'paid': ('8', 'paid', 'పంపాడు'), 'money2': ('8', 'money', 'అందాయి'), 'wait': ('8', 'wait', 'నిమిషం'), 'unfinished': ('8', 'unfinished', 'మిగిలే'),
 'different': ('8t', 'different', 'వేర్వేరు'), 'notyet': ('8t', "haven't", 'కట్టలేదు'), 
 'n15': ('9', 'fifteen', 'పదిహేను'), 'n10': ('9', 'ten', 'పది'), 'nboth': ('9', 'They', 'రెండూ'), 'ndiff': ('9', 'difference', 'తేడా'), 'n5': ('9', 'five', 'ఐదు'), 'hundreds': ('9', 'hundreds', 'వందల'),
 'several': ('9o', 'Several', 'రోజుకి'), 'addup': ('9o', 'adds', 'కలిపి'), 'total': ('9o', 'total', 'మొత్తం'), 'rbi': ('9o', 'Reserve', 'రిజర్వ్'),
 'every': ('10', 'Every', 'రోజూ'), 'seconds': ('10', 'seconds', 'సెకన్లలోనే'), 'next': ('10', 'So', 'సో'), 'tick': ('10', 'tick', 'టిక్')}
out = {}
for lang in ('en', 'te'):
    b = {}; Ls = {l['line']: l for l in W[lang]}
    for k, (ln, en, te) in K.items():
        key = en if lang == 'en' else te; ws = Ls[ln]['words']
        hit = [w for w in ws if w[0].strip('.,…?!') == key] or [w for w in ws if w[0].startswith(key)] or [w for w in ws if key in w[0]]
        assert hit, (lang, k, key); b[k] = round(hit[0][1] + LEAD, 3)
    for nm, l in Ls.items(): b['S' + nm] = round(l['s'] + LEAD, 3); b['E' + nm] = round(l['e'] + LEAD, 3)
    # journey compatibility names
    b['owes'] = round(b['E8t'] - .2, 3)   # v4: the IOU lands as line 8's tail ends (the repeated sentence was trimmed)
    b.update(L2=b['S2'], L4e=b['E4'], L6=b['S6'], L7e=b['E7'], L8=b['wait'] + .2, L9=b['S9'], L9e=b['E9o'], L10=b['S10'], L10e=b['E10'], box1=b['Sbox1'], box2=b['Sbox2'])
    out[lang] = b
open('/home/claude/why-channel-studio/pipeline/why_engine/productions/upi/media/beats.js', 'w').write('window.MW_BEATS = ' + json.dumps(out) + ';\n')
for lang in out: print(lang, {k: out[lang][k] for k in ('timer', 'L2', 'box2', 'wait', 'L8', 'owes', 'n15', 'n10', 'n5', 'hundreds', 'several', 'rbi', 'L9e', 'next', 'L10e')})
