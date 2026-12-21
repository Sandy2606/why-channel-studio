"""Varanasi Short: start/end of every script line in the raw joined takes (voice/vo_en.mp3, voice/vo_te.mp3).
EN: faster-whisper small.en word times (voice/words_en.json), script words matched with difflib.
TE half 1: ElevenLabs' own word times for that take (voice/words_te_part1_el.json), exact.
TE half 2: te_med phrase chunks (voice/chunks_te.json), characters matched and times spread inside each phrase (approximate).
Writes voice/line_times.csv and prints the section table."""
import json, re, difflib, csv, os
V = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = json.load(open(f"{V}/voice/tts_prompts.json"))["prompts"]
TAG = re.compile(r"\[[^\]]*\]\s*")
def lines(L): return [TAG.sub("", l) for k in ("part1", "part2") for l in P[L][k].split("\n")]
EN, TE = lines("en"), lines("te")
TE1 = 68.127347  # duration of TE half 1 = offset of half 2 in the joined file


def norm(t): return re.sub(r"[^\w']", "", t.lower().replace("\u200c", ""))


def word_align(script_lines, heard):  # heard: [(token, start, end)]
    sw = [(norm(w), i) for i, l in enumerate(script_lines) for w in l.split() if norm(w)]
    hw = [(norm(w), s, e) for w, s, e in heard if norm(w)]
    sm = difflib.SequenceMatcher(None, [w for w, _ in sw], [w for w, _, _ in hw], autojunk=False)
    t = {}
    for b in sm.get_matching_blocks():
        for j in range(b.size):
            li = sw[b.a + j][1]; s, e = hw[b.b + j][1:]
            a0, a1 = t.get(li, (s, e)); t[li] = (min(a0, s), max(a1, e))
    return t


def char_align(script_lines, chunks, t0=0.0):  # chunks: [(start, end, text)]
    cs, ct = [], []
    for s, e, txt in chunks:
        x = re.sub(r"\W", "", txt.replace("\u200c", ""))
        for k, ch in enumerate(x): cs.append(ch); ct.append(s + (e - s) * (k + .5) / max(1, len(x)))
    ss, sl = [], []
    for i, l in enumerate(script_lines):
        x = re.sub(r"\W", "", l.replace("\u200c", "")); ss += list(x); sl += [i] * len(x)
    sm = difflib.SequenceMatcher(None, ss, cs, autojunk=False); t = {}
    for b in sm.get_matching_blocks():
        for j in range(b.size):
            li = sl[b.a + j]; tt = ct[b.b + j]
            if tt < t0: continue
            a0, a1 = t.get(li, (tt, tt)); t[li] = (min(a0, tt), max(a1, tt))
    return t


en = word_align(EN, [tuple(x) for x in json.load(open(f"{V}/voice/words_en.json"))])
el = [(w["text"], w["start"], w["end"]) for w in json.load(open(f"{V}/voice/words_te_part1_el.json")) if w["type"] == "word" and not w["text"].startswith("[")]
te1 = word_align(TE[:16], el)
ch = [tuple(x) for x in json.load(open(f"{V}/voice/chunks_te.json"))]
te2 = {k + 16: v for k, v in char_align(TE[16:], [c for c in ch if c[1] > TE1 - .3], TE1 - .3).items()}
te = {**te1, **te2}
with open(f"{V}/voice/line_times.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["line", "te_start", "te_end", "te_source", "en_start", "en_end"])
    for i in range(31):
        a, b = te.get(i, (None, None)); c, d = en.get(i, (None, None))
        w.writerow([i + 1, f"{a:.2f}" if a is not None else "", f"{b:.2f}" if b is not None else "", "elevenlabs" if i < 16 else "te_med (approx)", f"{c:.2f}" if c is not None else "", f"{d:.2f}" if d is not None else ""])
SECT = [("Opening hook", 1, 1), ("Rajamouli's IMAX conversation", 2, 4), ("King introduction (line 5 is the phone bridge)", 5, 7),
        ("Sword signal question", 8, 8), ("Army reveal (lands after line 8; lines 9-10 react)", 9, 10), ("Director's monitor / set", 11, 13),
        ("Aspect ratio explanation", 14, 20), ("Sinners and Dune examples", 21, 22), ("Hyderabad event", 23, 26),
        ("Final theatre climax", 27, 29), ("CTA and loop", 30, 31)]
fm = lambda x: f"{int(x // 60)}:{x % 60:04.1f}"
for n, a, b in SECT:
    print(f"{n} | {a}-{b} | TE {fm(te[a-1][0])}-{fm(te[b-1][1])} | EN {fm(en[a-1][0])}-{fm(en[b-1][1])}")
print("missing TE", [i + 1 for i in range(31) if i not in te], "missing EN", [i + 1 for i in range(31) if i not in en])
