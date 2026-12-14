"""QC for the native benchmark: decode, streams, black/freeze, loudness, and audio-event sync.
Usage: python3 qc.py <name> <file.mp4> [events.json-like list of seconds]  -> prints one JSON line."""
import json, subprocess, sys, re
import numpy as np

def run(cmd): return subprocess.run(cmd, capture_output=True, text=True)

def qc(name, f, events=None):
    r = {"name": name, "file": f}
    pr = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", f]).stdout)
    v = [s for s in pr["streams"] if s["codec_type"] == "video"][0]
    a = [s for s in pr["streams"] if s["codec_type"] == "audio"]
    r.update(width=v["width"], height=v["height"], fps=v["r_frame_rate"], codec=v["codec_name"], pix_fmt=v.get("pix_fmt"),
             duration=round(float(pr["format"]["duration"]), 3), audio=bool(a))
    dec = run(["ffmpeg", "-v", "error", "-xerror", "-i", f, "-f", "null", "-"])
    r["decode_clean"] = dec.returncode == 0 and not dec.stderr.strip()
    bl = run(["ffmpeg", "-i", f, "-vf", "blackdetect=d=0.2:pix_th=0.06,freezedetect=n=0.001:d=1.5", "-an", "-f", "null", "-"]).stderr
    r["black_segments"] = len(re.findall(r"black_start", bl)); r["freeze_segments"] = len(re.findall(r"freeze_start", bl))
    if a:
        lo = run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-map", "0:a:0", "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
        m = re.findall(r"I:\s+(-?[\d.]+) LUFS", lo); p = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", lo)
        r["lufs_i"] = float(m[-1]) if m else None; r["true_peak_dbtp"] = float(p[-1]) if p else None
        if events:
            x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:a:0", "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True).stdout, dtype=np.float32)
            hop = 96  # 2 ms
            env = np.sqrt(np.convolve(x * x, np.ones(hop) / hop, "same")[::hop] + 1e-12)
            db = 20 * np.log10(env)
            base = np.r_[db[:15], [np.median(db[max(0, i - 20):i - 2]) for i in range(15, len(db))]]
            rise = db - base
            on = np.where((rise[1:] > 9) & (rise[:-1] <= 9))[0] * hop / 48000
            errs = []
            for e in events:
                if len(on) == 0: errs.append(None); continue
                k = np.argmin(np.abs(on - e)); errs.append(round(float(on[k] - e) * 1000, 1))
            ok = [abs(e) <= 34 for e in errs if e is not None]
            r["sync_events"] = len(events); r["sync_within_1_frame"] = int(sum(ok)); r["sync_errors_ms"] = errs
    return r

if __name__ == "__main__":
    ev = json.loads(sys.argv[3]) if len(sys.argv) > 3 else None
    print(json.dumps(qc(sys.argv[1], sys.argv[2], ev)))
