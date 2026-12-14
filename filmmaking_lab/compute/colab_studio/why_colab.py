"""WHY? Colab Render Studio — helper module for WHY_Colab_Render_Studio.ipynb.

Lab tool, not part of the production pipeline. Every compute-heavy function refuses to run unless the
caller passes approved=True (the notebook's "I approve" checkbox). GPU checks never fall back to CPU or
software rendering: a check that cannot prove hardware acceleration reports FAIL or SKIPPED.

Works on Google Colab and on any Linux machine (for local testing, outputs go to a local folder).
"""
from __future__ import annotations

import csv
import datetime as _dt
import glob
import hashlib
import json
import os
import platform
import re
import shutil
import subprocess as sp
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

STUDIO_URL = "https://github.com/Sandy2606/why-channel-studio.git"
LAB = "filmmaking_lab"
LIB = f"{LAB}/animation_library/cpp-3d-styles/src"
SCENES = {
    # name: (folder, source file, binary)
    "miniature_city": ("miniature_city", "city.cpp", "city"),
    "river_valley": ("river_valley", "river.cpp", "river"),
}
# Claude cloud workspace, 2 cores, 1080x1920, 2 workers, 192 frames, encode included (measured 2026-12-14).
CLAUDE_BASELINE_S_PER_FRAME_1080 = {"miniature_city": 1.432, "river_valley": 2.208}
BLENDER = {
    "version": "5.2.5",
    "url": "https://download.blender.org/release/Blender5.2/blender-5.2.5-linux-x64.tar.xz",
    "sha256": "6a93f1316ea794dec3027129fbc05f48b368184be25a8f993dd0301a6020a204",
}
THREE_VERSION = "0.170.0"
SOFTWARE_RENDERERS = ("swiftshader", "llvmpipe", "softpipe", "software", "mesa offscreen", "lavapipe")


# --------------------------------------------------------------------------- basics
def in_colab() -> bool:
    try:
        import google.colab  # noqa: F401
        return True
    except Exception:
        return False


def run(cmd, check=True, capture=False, cwd=None, env=None, timeout=None):
    """Run a shell command, printing it first. Returns CompletedProcess."""
    shown = cmd if isinstance(cmd, str) else " ".join(map(str, cmd))
    print(f"$ {shown}")
    return sp.run(cmd, shell=isinstance(cmd, str), check=check, cwd=cwd, env=env, timeout=timeout,
                  text=True, capture_output=capture)


def now_tag() -> str:
    return _dt.datetime.now().strftime("%Y-%m-%d_%H%M")


def require_approval(approved: bool, what: str, estimate: str):
    print(f"\n=== {what} ===\nEstimated runtime use: {estimate}")
    if not approved:
        raise SystemExit("STOPPED: tick 'I_APPROVE_COMPUTE' in ① Settings and run ① again, then this cell. "
                         "Nothing was run.")


def write_json(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2))
    print(f"saved {path}")


# --------------------------------------------------------------------------- folders and Drive
def prepare_output(save_to_drive: bool, task: str, local_root="/content/why_out") -> Path:
    """Return the output folder. On Colab with save_to_drive, mount Drive (asks for permission once)."""
    if save_to_drive and in_colab():
        from google.colab import drive
        drive.mount("/content/drive")
        root = Path("/content/drive/MyDrive/WHY_Colab_Render_Studio")
    else:
        if save_to_drive:
            print("Not on Colab: saving locally instead of Google Drive.")
        root = Path(local_root if in_colab() else os.environ.get("WHY_OUT", "/tmp/why_out"))
    out = root / task
    out.mkdir(parents=True, exist_ok=True)
    print(f"Output folder: {out}")
    return out


# --------------------------------------------------------------------------- hardware
def _cgroup_cpu_limit():
    try:
        q, p = Path("/sys/fs/cgroup/cpu.max").read_text().split()
        return None if q == "max" else round(int(q) / int(p), 2)
    except Exception:
        pass
    try:
        q = int(Path("/sys/fs/cgroup/cpu/cpu.cfs_quota_us").read_text())
        p = int(Path("/sys/fs/cgroup/cpu/cpu.cfs_period_us").read_text())
        return None if q <= 0 else round(q / p, 2)
    except Exception:
        return None


def usable_cpus() -> int:
    n = len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else (os.cpu_count() or 1)
    lim = _cgroup_cpu_limit()
    if lim:
        n = max(1, min(n, int(lim)))
    return n


def hardware_report(out: Path) -> dict:
    rep = {"time": _dt.datetime.now().isoformat(timespec="seconds"), "colab": in_colab(),
           "logical_cpus": os.cpu_count(), "affinity_cpus": len(os.sched_getaffinity(0)),
           "cgroup_cpu_limit": _cgroup_cpu_limit(), "usable_cpus": usable_cpus(),
           "cpu_model": None, "ram_gib": None, "disk_free_gb": None, "gpus": [], "nvidia_driver": None,
           "cuda_version": None, "python": sys.version.split()[0], "platform": platform.platform()}
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                rep["cpu_model"] = line.split(":", 1)[1].strip(); break
        for line in Path("/proc/meminfo").read_text().splitlines():
            if line.startswith("MemTotal"):
                rep["ram_gib"] = round(int(line.split()[1]) / 1024 ** 2, 1); break
    except Exception:
        pass
    rep["disk_free_gb"] = round(shutil.disk_usage("/content" if Path("/content").exists() else "/").free / 1e9, 1)
    if shutil.which("nvidia-smi"):
        r = sp.run(["nvidia-smi", "--query-gpu=name,memory.total,driver_version", "--format=csv,noheader"],
                   text=True, capture_output=True)
        for line in r.stdout.strip().splitlines():
            name, mem, drv = [x.strip() for x in line.split(",")]
            rep["gpus"].append({"name": name, "vram": mem}); rep["nvidia_driver"] = drv
        m = re.search(r"CUDA Version:\s*([\d.]+)", sp.run(["nvidia-smi"], text=True, capture_output=True).stdout)
        rep["cuda_version"] = m.group(1) if m else None
    print(json.dumps(rep, indent=2))
    print(f"\n→ CPU benchmark will use at most {rep['usable_cpus']} workers."
          + ("" if rep["gpus"] else "\n→ No NVIDIA GPU: GPU checks will report SKIPPED."))
    write_json(out / "hardware.json", rep)
    return rep


# --------------------------------------------------------------------------- code
def get_studio(ref="main", dest="/content/why-channel-studio") -> Path:
    """Clone the public studio repo (or reuse it) and check out `ref`. Returns its path."""
    dest = Path(dest if in_colab() else os.environ.get("WHY_STUDIO", dest))
    if not (dest / ".git").exists():
        run(["git", "clone", "--depth", "50", STUDIO_URL, str(dest)])
    run(["git", "-C", str(dest), "fetch", "--depth", "50", "origin", ref], check=False)
    run(["git", "-C", str(dest), "-c", "advice.detachedHead=false", "checkout", "--detach",
         "FETCH_HEAD" if ref != "main" else "origin/main"], check=False)
    head = sp.run(["git", "-C", str(dest), "rev-parse", "HEAD"], text=True, capture_output=True).stdout.strip()
    print(f"studio at {head}")
    return dest


def clone_pinned(studio: Path, name: str, root="/content/external") -> Path:
    """Fetch one repository from catalog/repos.tsv at its pinned commit (hooks disabled, nothing installed)."""
    for line in (studio / LAB / "catalog/repos.tsv").read_text().splitlines():
        parts = line.split("\t")
        if parts and parts[0] == name:
            _, repo, sha = parts[:3]
            break
    else:
        raise SystemExit(f"{name} is not in catalog/repos.tsv")
    target = Path(root) / name
    if (target / ".git").exists() and sp.run(["git", "-C", str(target), "rev-parse", "HEAD"], text=True,
                                             capture_output=True).stdout.strip() == sha:
        print(f"{name} already at {sha}"); return target
    target.mkdir(parents=True, exist_ok=True)
    run(["git", "-C", str(target), "init", "-q"])
    run(["git", "-C", str(target), "remote", "add", "origin", f"https://github.com/{repo}.git"], check=False)
    run(["git", "-C", str(target), "-c", "core.hooksPath=/dev/null", "fetch", "-q", "--depth=1", "origin", sha])
    run(["git", "-C", str(target), "-c", "core.hooksPath=/dev/null", "checkout", "-q", "--detach", "FETCH_HEAD"])
    got = sp.run(["git", "-C", str(target), "rev-parse", "HEAD"], text=True, capture_output=True).stdout.strip()
    if got != sha:
        raise SystemExit(f"{name}: expected {sha}, got {got}")
    print(f"VERIFIED {name} {sha}")
    return target


# --------------------------------------------------------------------------- install
def install_for(task: str):
    need = []
    if task in ("cpu_benchmark", "cpu_render_resume"):
        if not shutil.which("clang++"): need.append("clang")
        if not shutil.which("ffmpeg"): need.append("ffmpeg")
    if task == "gpu_checks":
        if not shutil.which("ffmpeg"): need.append("ffmpeg")
    if need:
        run("apt-get -qq update && DEBIAN_FRONTEND=noninteractive apt-get -qq install -y " + " ".join(need))
    else:
        print("Nothing to install for", task)
    for tool in ("clang++", "ffmpeg", "node", "python3"):
        print(f"{tool:8s} {shutil.which(tool) or 'not found'}")


# --------------------------------------------------------------------------- C++ build and render
def build_scene(studio: Path, scene: str) -> Path:
    folder, src, binary = SCENES[scene]
    d = studio / LIB / folder
    exe = d / binary
    run(["clang++", "-std=c++20", "-O3", "-march=native", "-ffast-math", src, "-o", binary], cwd=d)
    return exe


def _render_segment(exe: Path, W: int, H: int, first: int, count: int, seg: Path, fps: int = 24) -> float:
    """Render frames [first, first+count) through FFmpeg into seg. Returns seconds. Atomic (tmp → rename)."""
    tmp = seg.with_suffix(".part.mp4")
    t = time.perf_counter()
    r = sp.Popen([str(exe), str(W), str(H), str(first), str(count)], stdout=sp.PIPE, stderr=sp.DEVNULL,
                 cwd=exe.parent)
    f = sp.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                "-framerate", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "fast", "-crf", "16",
                "-pix_fmt", "yuv420p", "-threads", "1", str(tmp)], stdin=r.stdout)
    r.stdout.close(); rc = r.wait()
    if rc or f.returncode:
        tmp.unlink(missing_ok=True)
        raise RuntimeError(f"render failed for frames {first}-{first + count - 1} (C++ {rc}, FFmpeg {f.returncode})")
    n = frame_count(tmp)
    if n != count:
        tmp.unlink(missing_ok=True)
        raise RuntimeError(f"segment {seg.name}: expected {count} frames, got {n}")
    tmp.rename(seg)
    return time.perf_counter() - t


def frame_count(path: Path) -> int:
    r = sp.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
                "stream=nb_read_frames", "-of", "csv=p=0", str(path)], text=True, capture_output=True)
    try:
        return int(r.stdout.strip())
    except ValueError:
        return -1


def concat(segments, out: Path):
    lst = out.with_suffix(".txt")
    lst.write_text("".join(f"file '{s}'\n" for s in segments))
    run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy",
         "-movflags", "+faststart", str(out)])
    lst.unlink()


# --------------------------------------------------------------------------- CPU benchmark
def cpu_benchmark(studio: Path, out: Path, scenes, resolution: str, frames: int, first: int,
                  approved: bool, worker_steps=(1, 2, 4, 6, 8, 12)):
    """Render the same representative frame range with 1,2,4,…,N workers per scene. Resumable: worker counts
    already in results.csv are skipped. Writes results.csv and report.md to `out`."""
    W, H = map(int, resolution.split("x"))
    cpus = usable_cpus()
    steps = [k for k in worker_steps if k <= cpus]
    if cpus not in steps and cpus > max(steps):
        steps.append(cpus)
    base = CLAUDE_BASELINE_S_PER_FRAME_1080
    est = sum(base[s] * 2 * (W * H) / (1080 * 1920) * frames * sum(1 / min(k, 2) for k in steps) for s in scenes)
    require_approval(approved, f"CPU benchmark: {', '.join(scenes)} at {resolution}, {frames} frames, "
                               f"workers {steps}", f"≈ {est / 60:.0f} min or less (from the 2-core baseline; "
                                                    "more cores are faster)")
    res_csv = out / "results.csv"
    done = set()
    if res_csv.exists():
        with res_csv.open() as fh:
            for row in csv.DictReader(fh):
                done.add((row["scene"], row["resolution"], int(row["frames"]), int(row["workers"])))
    for scene in scenes:
        exe = build_scene(studio, scene)
        for k in steps:
            key = (scene, resolution, frames, k)
            if key in done:
                print(f"skip {key}: already measured"); continue
            segdir = out / "bench_segments" / f"{scene}_{resolution}_{k}w"
            shutil.rmtree(segdir, ignore_errors=True); segdir.mkdir(parents=True)
            chunk = -(-frames // k)
            jobs = [(first + i * chunk, min(chunk, frames - i * chunk)) for i in range(k) if i * chunk < frames]
            t = time.perf_counter()
            with ThreadPoolExecutor(max_workers=k) as pool:
                list(pool.map(lambda j: _render_segment(exe, W, H, j[0], j[1],
                                                        segdir / f"seg_{j[0]:05d}.mp4"), jobs))
            wall = time.perf_counter() - t
            row = {"scene": scene, "resolution": resolution, "frames": frames, "first_frame": first, "workers": k,
                   "usable_cpus": cpus, "wall_s": round(wall, 2), "s_per_frame": round(wall / frames, 4),
                   "fps": round(frames / wall, 3), "time": _dt.datetime.now().isoformat(timespec="seconds")}
            new = not res_csv.exists()
            with res_csv.open("a", newline="") as fh:
                w = csv.DictWriter(fh, fieldnames=list(row)); new and w.writeheader(); w.writerow(row)
            print(f"{scene} {resolution} {k:2d} workers: {row['s_per_frame']:.3f} s/frame ({row['fps']} fps)")
            if k == steps[-1]:
                concat(sorted(segdir.glob("seg_*.mp4")), out / f"sample_{scene}_{resolution}.mp4")
            shutil.rmtree(segdir, ignore_errors=True)
    return benchmark_report(out)


def benchmark_report(out: Path) -> str:
    rows = list(csv.DictReader((out / "results.csv").open()))
    hw = json.loads((out / "hardware.json").read_text()) if (out / "hardware.json").exists() else {}
    lines = ["# WHY? Colab CPU benchmark — C++ 3D Styles", "",
             f"Measured {_dt.date.today()} on: {hw.get('cpu_model')} · usable CPUs {hw.get('usable_cpus')} · "
             f"RAM {hw.get('ram_gib')} GiB · GPU {', '.join(g['name'] for g in hw.get('gpus', [])) or 'none'}", "",
             "| Scene | Resolution | Frames | Workers | s/frame | fps | Speed-up vs 1 worker | vs Claude 2-core (1080, 2 workers) |",
             "|---|---|---|---|---|---|---|---|"]
    one = {(r["scene"], r["resolution"]): float(r["s_per_frame"]) for r in rows if int(r["workers"]) == 1}
    best = {}
    for r in rows:
        spf = float(r["s_per_frame"]); key = (r["scene"], r["resolution"])
        su = f"{one[key] / spf:.2f}×" if key in one else "—"
        vs = (f"{CLAUDE_BASELINE_S_PER_FRAME_1080[r['scene']] / spf:.2f}× faster"
              if r["resolution"] == "1080x1920" else "n/a (other resolution)")
        lines.append(f"| {r['scene']} | {r['resolution']} | {r['frames']} | {r['workers']} | {spf:.3f} | {r['fps']} | {su} | {vs} |")
        if key not in best or spf < best[key]:
            best[key] = spf
    lines += ["", "## Projection from the best measured rate (not measured)", "",
              "| Scene | Resolution | 2.5 min at 24 fps (3,600 frames) | 2.5 min at 30 fps (4,500 frames) |", "|---|---|---|---|"]
    for (s, res), spf in best.items():
        lines.append(f"| {s} | {res} | {3600 * spf / 60:.1f} min | {4500 * spf / 60:.1f} min |")
    lines += ["", "Claude baseline: 2-core cloud workspace, 1080×1920, 2 workers, 192 frames, encode included: "
              "miniature_city 1.432 s/frame, river_valley 2.208 s/frame.",
              "The benchmark renders a representative frame range only; times include H.264 encoding."]
    text = "\n".join(lines)
    (out / "report.md").write_text(text)
    print(text)
    return text


# --------------------------------------------------------------------------- resumable render
def render_resumable(studio: Path, out: Path, scene: str, resolution: str, first: int, last: int,
                     approved: bool, chunk: int = 24, workers: int | None = None) -> Path | None:
    """Render frames first..last in chunks to out/<scene>_<res>/segments. Completed chunks are kept and skipped,
    so the cell can be re-run after a disconnect. Joins the film when every chunk exists."""
    W, H = map(int, resolution.split("x"))
    workers = workers or usable_cpus()
    n = last - first + 1
    spf = CLAUDE_BASELINE_S_PER_FRAME_1080[scene] * 2 * (W * H) / (1080 * 1920) / workers
    require_approval(approved, f"Render {scene} frames {first}-{last} at {resolution} with {workers} workers",
                     f"≈ {n * spf / 60:.0f} min or less")
    exe = build_scene(studio, scene)
    segdir = out / f"{scene}_{resolution}" / "segments"; segdir.mkdir(parents=True, exist_ok=True)
    for p in segdir.glob("*.part.mp4"):
        p.unlink()  # unfinished pieces from an interrupted run
    jobs = []
    for s in range(first, last + 1, chunk):
        c = min(chunk, last + 1 - s)
        seg = segdir / f"seg_{s:05d}_{s + c - 1:05d}.mp4"
        if seg.exists() and frame_count(seg) == c:
            continue
        jobs.append((s, c, seg))
    total = -(-n // chunk)
    print(f"{total - len(jobs)} of {total} chunks already done; rendering {len(jobs)}.")
    t = time.perf_counter()

    def work(j):
        sec = _render_segment(exe, W, H, j[0], j[1], j[2])
        print(f"  done {j[2].name} in {sec:.1f} s", flush=True)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(work, jobs))
    print(f"rendered {len(jobs)} chunks in {time.perf_counter() - t:.0f} s")
    segs = [segdir / f"seg_{s:05d}_{min(s + chunk, last + 1) - 1:05d}.mp4" for s in range(first, last + 1, chunk)]
    if all(p.exists() for p in segs):
        film = out / f"{scene}_{resolution}_{first:05d}-{last:05d}.mp4"
        concat(segs, film)
        print(f"FILM: {film} ({frame_count(film)} frames)")
        return film
    print("Not all chunks are done yet; run this cell again to continue.")
    return None


# --------------------------------------------------------------------------- GPU checks (no fallback)
def _is_software(name: str) -> bool:
    n = (name or "").lower()
    return any(s in n for s in SOFTWARE_RENDERERS)


def _verdict(name: str, renderer: str | None, extra=None) -> dict:
    if not renderer:
        st = "FAIL"
    elif _is_software(renderer):
        st = "FAIL (software renderer — refused, no fallback)"
    elif "nvidia" in renderer.lower():
        st = "PASS"
    else:
        st = "UNCLEAR"
    d = {"check": name, "status": st, "renderer": renderer}
    if extra: d.update(extra)
    print(f"[{st}] {name}: {renderer}")
    return d


def gpu_present() -> bool:
    return bool(shutil.which("nvidia-smi")) and sp.run(["nvidia-smi", "-L"], capture_output=True).returncode == 0


def gpu_shader_check(seconds_of_frames: int = 48, W=1080, H=1920) -> dict:
    """OpenGL through EGL (no display). PASS only if GL_RENDERER is the NVIDIA GPU; then time a noisy
    full-screen fragment shader (stand-in for shader films) and read the pixels back."""
    run([sys.executable, "-m", "pip", "-q", "install", "moderngl==5.13.0"], check=False)
    try:
        import moderngl
        ctx = moderngl.create_standalone_context(backend="egl")
    except Exception as e:
        return _verdict("GPU shader (OpenGL/EGL)", None, {"error": str(e)})
    renderer = ctx.info.get("GL_RENDERER")
    v = _verdict("GPU shader (OpenGL/EGL)", renderer)
    if not v["status"].startswith("PASS"):
        return v
    prog = ctx.program(vertex_shader="""#version 330
in vec2 p; out vec2 uv; void main(){uv=p*.5+.5; gl_Position=vec4(p,0,1);}""", fragment_shader="""#version 330
in vec2 uv; out vec4 o; uniform float t;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
void main(){vec2 p=uv*vec2(6.,10.);float s=0.,a=.5;for(int k=0;k<8;k++){s+=a*n(p+t*.2);p*=2.03;a*=.5;}
for(int k=0;k<200;k++){s=fract(s*1.0001+.0001);}o=vec4(vec3(s,s*.8,s*.6),1);}""")
    import numpy as np
    vbo = ctx.buffer(np.array([-1, -1, 1, -1, -1, 1, 1, 1], dtype="f4").tobytes())
    vao = ctx.simple_vertex_array(prog, vbo, "p")
    fbo = ctx.simple_framebuffer((W, H)); fbo.use()
    t0 = time.perf_counter()
    for f in range(seconds_of_frames):
        prog["t"].value = f / 24; vao.render(moderngl.TRIANGLE_STRIP); fbo.read(components=3)
    dt = time.perf_counter() - t0
    v.update({"frames": seconds_of_frames, "s_per_frame": round(dt / seconds_of_frames, 4), "size": f"{W}x{H}"})
    print(f"  shader test: {v['s_per_frame']} s/frame including read-back")
    return v


CHROME_FLAG_SETS = {
    "angle-vulkan": ["--use-angle=vulkan", "--enable-features=Vulkan,VulkanFromANGLE", "--ignore-gpu-blocklist",
                     "--enable-unsafe-webgpu"],
    "egl": ["--use-gl=angle", "--use-angle=gl-egl", "--ignore-gpu-blocklist", "--enable-unsafe-webgpu"],
}

PROBE_HTML = """<!doctype html><html><body><canvas id=c width=1080 height=1920></canvas><script type=module>
import * as THREE from './node_modules/three/build/three.module.js';
const out={};
const gl=document.createElement('canvas').getContext('webgl2');
if(gl){const e=gl.getExtension('WEBGL_debug_renderer_info');out.webgl=e?gl.getParameter(e.UNMASKED_RENDERER_WEBGL):gl.getParameter(gl.RENDERER);}
try{const a=await navigator.gpu?.requestAdapter();out.webgpu=a?(a.info?`${a.info.vendor} ${a.info.architecture} ${a.info.description}`:'adapter'):null;}catch(e){out.webgpu='error '+e;}
const r=new THREE.WebGLRenderer({canvas:document.getElementById('c'),antialias:true});
const s=new THREE.Scene(),cam=new THREE.PerspectiveCamera(40,1080/1920,.1,100);cam.position.set(0,2,9);
s.add(new THREE.HemisphereLight(0xffffff,0x334455,1.2));const d=new THREE.DirectionalLight(0xffeedd,2);d.position.set(3,5,2);d.castShadow=true;s.add(d);
r.shadowMap.enabled=true;const g=new THREE.TorusKnotGeometry(1,.3,400,64);
for(let i=0;i<60;i++){const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({color:0xffb224,metalness:.8,roughness:.25}));m.position.set((i%6-2.5)*1.6,Math.floor(i/6)*1.1-4,-i*.4);m.castShadow=m.receiveShadow=true;s.add(m);}
const t0=performance.now();for(let f=0;f<120;f++){s.rotation.y=f*.01;r.render(s,cam);}r.getContext().finish();
out.three_ms_per_frame=(performance.now()-t0)/120;out.three_renderer=r.getContext().getParameter(r.getContext().RENDERER);
window.__probe=out;</script></body></html>"""


def chrome_three_check(work=Path("/content/why_gpu_probe")) -> list:
    """Headless Chromium (Playwright) with two GPU flag sets. Reads the unmasked WebGL renderer and the WebGPU
    adapter, then times a heavy three.js scene. PASS only if the renderer is the NVIDIA GPU."""
    work.mkdir(parents=True, exist_ok=True)
    run([sys.executable, "-m", "pip", "-q", "install", "playwright==1.66.0"], check=False)
    run(f"{sys.executable} -m playwright install --with-deps chromium", check=False)
    if not shutil.which("npm"):
        run("apt-get -qq update && apt-get -qq install -y nodejs npm", check=False)
    run(["npm", "i", "--silent", "--no-save", f"three@{THREE_VERSION}"], cwd=work, check=False)
    (work / "probe.html").write_text(PROBE_HTML)
    srv = sp.Popen([sys.executable, "-m", "http.server", "8765", "--bind", "127.0.0.1"], cwd=work,
                   stdout=sp.DEVNULL, stderr=sp.DEVNULL)
    results = []
    try:
        time.sleep(1)
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            for label, flags in CHROME_FLAG_SETS.items():
                try:
                    b = p.chromium.launch(headless=True, args=flags)
                    pg = b.new_page()
                    pg.goto("http://127.0.0.1:8765/probe.html")
                    pg.wait_for_function("window.__probe", timeout=180000)
                    o = pg.evaluate("window.__probe"); b.close()
                    v = _verdict(f"Chromium WebGL + three.js r{THREE_VERSION.split('.')[1]} ({label})",
                                 o.get("webgl"), {"webgpu_adapter": o.get("webgpu"),
                                                  "three_ms_per_frame": round(o.get("three_ms_per_frame", -1), 2)})
                except Exception as e:
                    v = _verdict(f"Chromium WebGL ({label})", None, {"error": str(e)[:300]})
                results.append(v)
    finally:
        srv.terminate()
    return results


def blender_check(work=Path("/content/blender")) -> dict:
    """Download the pinned Blender, verify its checksum, enable OptiX (else CUDA) GPU devices ONLY, refuse if
    none are found, render a 1080x1920 Cycles test frame and confirm the device used."""
    work.mkdir(parents=True, exist_ok=True)
    tar = work / Path(BLENDER["url"]).name
    if not tar.exists():
        print(f"Downloading Blender {BLENDER['version']} (~384 MB)…")
        urllib.request.urlretrieve(BLENDER["url"], tar)
    h = hashlib.sha256(tar.read_bytes()).hexdigest()
    if h != BLENDER["sha256"]:
        tar.unlink()
        return {"check": "Blender Cycles GPU", "status": "FAIL", "error": "checksum mismatch; file deleted"}
    bdir = work / tar.name.replace(".tar.xz", "")
    if not bdir.exists():
        run(["tar", "-xf", str(tar), "-C", str(work)])
    script = work / "gpu_probe.py"
    script.write_text(r'''
import bpy, json, sys, time
prefs = bpy.context.preferences.addons["cycles"].preferences
chosen, devices = None, []
for kind in ("OPTIX", "CUDA"):
    try:
        prefs.compute_device_type = kind
    except TypeError:
        continue
    prefs.get_devices()
    gpus = [d for d in prefs.devices if d.type == kind]
    if gpus:
        chosen = kind
        for d in prefs.devices:
            d.use = (d.type == kind)          # GPU devices only: CPU is NOT added to the render
        devices = [(d.name, d.type, d.use) for d in prefs.devices]
        break
res = {"backend": chosen, "devices": devices}
if not chosen:
    print("WHYPROBE" + json.dumps(res)); sys.exit(3)
sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.device = "GPU"; sc.cycles.samples = 128
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, 100
bpy.ops.mesh.primitive_monkey_add(location=(0, 0, 1)); bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_plane_add(size=20)
bpy.ops.object.light_add(type="SUN", location=(3, -3, 6))
bpy.ops.object.camera_add(location=(0, -6, 2.5), rotation=(1.2, 0, 0)); sc.camera = bpy.context.object
sc.render.filepath = sys.argv[-1]
t = time.time(); bpy.ops.render.render(write_still=True); res["render_s"] = round(time.time() - t, 2)
print("WHYPROBE" + json.dumps(res))
''')
    r = sp.run([str(bdir / "blender"), "-b", "--factory-startup", "-noaudio", "--python", str(script), "--",
                str(work / "cycles_gpu_test.png")], text=True, capture_output=True)
    line = next((l for l in r.stdout.splitlines() if l.startswith("WHYPROBE")), None)
    info = json.loads(line[8:]) if line else {"error": r.stdout[-800:] + r.stderr[-800:]}
    used = [d for d in info.get("devices", []) if d[2]]
    ok = bool(info.get("backend")) and used and all(d[1] in ("OPTIX", "CUDA") for d in used) and r.returncode == 0
    st = "PASS" if ok else "FAIL (no GPU device — refused, no CPU fallback)"
    print(f"[{st}] Blender {BLENDER['version']} Cycles: {info}")
    return {"check": f"Blender {BLENDER['version']} Cycles GPU", "status": st, **info}


def motion_pack_check(studio: Path) -> dict:
    """Fetch motion-pack at its pinned commit and run its own `mp doctor`, which refuses software WebGL."""
    mp = clone_pinned(studio, "motion-pack")
    run(["npm", "i", "--silent", "--no-save", "puppeteer-core"], cwd=mp, check=False)
    r = sp.run(["node", "tools/mp.mjs", "doctor"], cwd=mp, text=True, capture_output=True)
    txt = (r.stdout + r.stderr)[-3000:]
    print(txt)
    hw = "NOT on the hardware GPU" not in txt and r.returncode == 0
    st = "PASS" if hw else "FAIL (motion-pack doctor did not confirm hardware WebGL)"
    print(f"[{st}] motion-pack doctor (exit {r.returncode})")
    return {"check": "motion-pack mp doctor", "status": st, "exit": r.returncode, "log_tail": txt[-1200:]}


def gpu_checks(studio: Path, out: Path, approved: bool, which=("shader", "chrome_three", "blender", "motion_pack")):
    if not gpu_present():
        rep = [{"check": c, "status": "SKIPPED (no NVIDIA GPU on this runtime)"} for c in which]
        print("No NVIDIA GPU detected. Nothing was run. Choose a GPU runtime only after the CPU tests, with approval.")
        write_json(out / "gpu_report.json", rep)
        return rep
    require_approval(approved, f"GPU checks: {', '.join(which)}", "≈ 10–20 min (Blender download is ~384 MB)")
    rep = [hardware_report(out)]
    for c in which:
        try:
            if c == "shader": rep.append(gpu_shader_check())
            elif c == "chrome_three": rep.extend(chrome_three_check())
            elif c == "blender": rep.append(blender_check())
            elif c == "motion_pack": rep.append(motion_pack_check(studio))
        except Exception as e:
            rep.append({"check": c, "status": "FAIL", "error": str(e)[:500]})
            print(f"[FAIL] {c}: {e}")
        write_json(out / "gpu_report.json", rep)
    print("\nSUMMARY"); [print(f"  {r.get('status', '?'):55s} {r.get('check', 'hardware')}") for r in rep[1:]]
    return rep


# --------------------------------------------------------------------------- archive and stop
def archive_sources(studio: Path, out: Path, scenes):
    dst = out / "sources"; dst.mkdir(parents=True, exist_ok=True)
    for s in scenes:
        folder = SCENES[s][0]
        shutil.copytree(studio / LIB / folder, dst / folder, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns(SCENES[s][2], "*.mp4"))
    shutil.copy(studio / LIB / "LICENSE", dst / "LICENSE")
    head = sp.run(["git", "-C", str(studio), "rev-parse", "HEAD"], text=True, capture_output=True).stdout.strip()
    (dst / "STUDIO_COMMIT.txt").write_text(head + "\n")
    print(f"sources and studio commit {head[:12]} saved to {dst}")


def stop_runtime():
    """Release the Colab runtime (stops compute-unit use). Files outside Google Drive are deleted."""
    if in_colab():
        from google.colab import runtime
        print("Releasing the runtime now. The page will disconnect.")
        runtime.unassign()
    else:
        print("Not on Colab: nothing to stop.")
