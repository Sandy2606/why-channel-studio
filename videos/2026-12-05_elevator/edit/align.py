"""Word timings for the locked narration via faster-whisper (local, free). Writes /home/claude/el/work/words_{lang}.json: per line, [word, start, end] in voice-track time."""
import json, sys, subprocess
from faster_whisper import WhisperModel
m = WhisperModel('small', device='cpu', compute_type='int8')
for lang in ('en',):
    marks = json.load(open(f'/home/claude/el/work/marks_{lang}.json')); out = []
    for name, s, e in marks:
        wav = f'/tmp/{name}.wav'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(s), '-to', str(e), '-i', f'/home/claude/el/work/voice_{lang}.wav', '-ac', '1', '-ar', '16000', wav], check=True)
        import soundfile as sf; a,_r=sf.read(wav,dtype='float32'); segs, _ = m.transcribe(a, language=lang, word_timestamps=True, beam_size=1)
        ws = [[w.word.strip(), round(s + w.start, 3), round(s + w.end, 3)] for sg in segs for w in sg.words]
        out.append({'line': name, 's': s, 'e': e, 'words': ws})
        print(name, ' '.join(f'{w[0]}@{w[1]-s:.2f}' for w in ws)[:400])
    json.dump(out, open(f'/home/claude/el/work/words_{lang}.json', 'w'), ensure_ascii=False, indent=0)
