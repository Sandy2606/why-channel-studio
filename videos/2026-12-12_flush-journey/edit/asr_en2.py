import json, soundfile as sf, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=1)
out = {}
for i in range(1, 27):
    x, sr = sf.read(f'/home/claude/flush_prod/voice_en2/L{i:02d}.wav', dtype='float32'); x = x.mean(1) if x.ndim > 1 else x
    import scipy.signal as ss; x = ss.resample_poly(x, 16000, sr).astype(np.float32)
    segs, _ = m.transcribe(x, language='en', beam_size=1)
    out[i] = ' '.join(s.text.strip() for s in segs); print(i, out[i], flush=True)
json.dump(out, open('/home/claude/flush_prod/voice_en2/asr.json', 'w'), indent=0)
