"""Telugu (HYD) timeline: lines placed from measured speech bounds; scenes anchored to lines."""
import json
TRIM = json.load(open('/home/claude/flush_prod/voice/trim.json'))
LEAD = 0.95
GAP_TE = {1: .30, 2: .45, 3: .50, 4: .55, 5: .30, 6: .55, 7: .35, 8: .60, 9: .40, 10: .55, 11: .30, 12: .55, 13: .85, 14: .70, 15: .55, 16: .55, 17: .45, 18: .50, 19: .55}

def build(lang='te'):
    t = LEAD; lines = {}
    for i in range(1, 20):
        s0, e0, L = TRIM[f'{lang}{i:02d}']
        a, b = max(0, s0 - .03), min(L, e0 + .08)
        lines[i] = {'file': f'/home/claude/flush_prod/voice/{lang}/{lang}{i:02d}.mp3', 'clip_in': a, 'clip_out': b,
                    'start': round(t, 3), 'end': round(t + (b - a), 3)}
        t += (b - a) + GAP_TE[i]
    cl = round(t, 3)
    return lines, cl

if __name__ == '__main__':
    L, cl = build('te')
    for i, v in L.items(): print(i, v['start'], v['end'])
    print('closing at', cl)
