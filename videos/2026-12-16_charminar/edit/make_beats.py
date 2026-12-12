"""Beat times (video seconds) from the voice word timings, with a breath after "take the whole city away" for the rewind.
Writes pipeline/why_engine/productions/charminar/media/beats.js. Voice-time anchors from words_en.json / chunks_te.json (Dec 12)."""
import json
V0 = 1.2
GAP = {'en': 1.0, 'te': 1.8}; CUT = {'en': 18.9, 'te': 16.45}   # voice-time point inside the pause after line 3
en=dict(b1=0,four=1.88,monument=8.14,b2=9.12,why=14.38,b3=16.28,take=17.54,away=18.36,b4=19.4,golconda=22.2,water=25.36,b5=26.38,trade=27.6,port=29.8,b6=31.06,newcity=33.04,river=34.32,b7=36.2,one=39.52,b8=40.5,sides=42.78,arches=44.36,b9=46.98,first=48.4,b10=49.74,streets=52.42,b11=54.78,fountain=55.76,mosque=57.4,shops=58.8,b12=60.66,centre=64.52,b13=65.4,planned=68.38,b14=70.6,today=71.46,end=75.9)
te=dict(b1=0,four=3.3,monument=10.03,b2=7.16,why=4.7,b3=12.52,take=14.9,away=15.9,b4=16.62,golconda=17.6,water=23.06,b5=24.5,trade=25.6,port=28.4,b6=30.06,newcity=35.2,river=33.0,b7=36.8,one=40.0,b8=42.1,sides=44.67,arches=45.78,b9=49.39,first=50.99,b10=53.23,streets=56.34,b11=59.74,fountain=61.57,mosque=62.86,shops=64.52,b12=66.84,centre=70.08,b13=71.87,planned=75.53,b14=78.67,today=79.2,end=84.64)
cldur = dict(en=2.85, te=3.87); out = {}
for L, ev in (('en', en), ('te', te)):
    e = {k: round(v + V0 + (GAP[L] if v > CUT[L] else 0), 3) for k, v in ev.items()}
    e['cl'] = round(e['end'] + .6, 3); e['D'] = round(e['cl'] + cldur[L] + 2.6, 2); e['gap'] = GAP[L]; e['cut'] = CUT[L]; out[L] = e
open('/home/claude/why-channel-studio/pipeline/why_engine/productions/charminar/media/beats.js', 'w').write('window.CM_BEATS=' + json.dumps(out) + ';\n')
print({L: out[L]['D'] for L in out})
