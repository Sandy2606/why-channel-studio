"""Generate ../WHY_Colab_Render_Studio.ipynb. Run: python3 make_notebook.py"""
import json
from pathlib import Path

def md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": text.strip("\n").splitlines(True)}

def code(text):
    return {"cell_type": "code", "metadata": {"cellView": "form"}, "execution_count": None, "outputs": [],
            "source": text.strip("\n").splitlines(True)}

cells = [
md("""
# 🎬 WHY? Colab Render Studio

Lab tool of the WHY? Filmmaking Lab (`filmmaking_lab/compute/`). **Not part of the production pipeline.**

> ⚠️ **Status: prepared and tested on a Linux machine, NOT yet run on Google Colab.** The first Colab run is the verification.

## How to use it (phone friendly)
1. **Runtime ▸ Change runtime type.** For CPU tests pick **CPU** (cheapest). Choose a GPU (T4 first) **only** for the GPU checks, and only after you have approved them.
2. Tap ▶ on the numbered cells **in order: ① → ② → ③ → ④ → ⑤**. You never edit code: change the boxes and drop-downs in ① only.
3. When you are done, run **⑥ STOP THE RUNTIME**. On a phone you can also use ⋮ ▸ *Disconnect and delete runtime*.

## Cost protection
- Nothing heavy runs unless **I_APPROVE_COMPUTE** is ticked in ①. Each heavy step prints an estimate first.
- No purchases, no new subscriptions, no ElevenLabs, no automatic GPU runtime. Colab only uses the runtime **you** picked.
- Results are saved to **Google Drive ▸ WHY_Colab_Render_Studio** so the runtime can be deleted safely.
- A stopped/deleted runtime stops compute-unit use. Files outside Drive are lost when it stops.
"""),
code("""
#@title ① Settings — change only these boxes, then tap ▶ { display-mode: "form" }
TASK = "hardware_check"  #@param ["hardware_check", "cpu_benchmark", "cpu_render_resume", "gpu_checks"]
#@markdown **CPU benchmark** (same frame range rendered with 1, 2, 4, 6, 8, 12 workers, capped at the CPUs this runtime really has)
BENCH_SCENES = "both"  #@param ["both", "miniature_city", "river_valley"]
RESOLUTION = "1080x1920"  #@param ["540x960", "720x1280", "1080x1920"]
BENCH_FRAMES = 48  #@param {type:"integer"}
BENCH_FIRST_FRAME = 72  #@param {type:"integer"}
#@markdown **Resumable render** (re-run ④ after a disconnect: finished chunks are kept)
RENDER_SCENE = "miniature_city"  #@param ["miniature_city", "river_valley"]
RENDER_FIRST_FRAME = 0  #@param {type:"integer"}
RENDER_LAST_FRAME = 191  #@param {type:"integer"}
#@markdown **GPU checks** (need a GPU runtime; each one must prove hardware acceleration, no CPU/software fallback)
GPU_SHADER = True  #@param {type:"boolean"}
GPU_CHROME_THREEJS = True  #@param {type:"boolean"}
GPU_BLENDER_CYCLES = True  #@param {type:"boolean"}
GPU_MOTION_PACK = True  #@param {type:"boolean"}
#@markdown **Safety and storage**
I_APPROVE_COMPUTE = False  #@param {type:"boolean"}
SAVE_TO_DRIVE = True  #@param {type:"boolean"}
STOP_RUNTIME_WHEN_DONE = False  #@param {type:"boolean"}
STUDIO_REF = "main"  #@param {type:"string"}

SCENE_LIST = ["miniature_city", "river_valley"] if BENCH_SCENES == "both" else [BENCH_SCENES]
GPU_LIST = [n for n, on in [("shader", GPU_SHADER), ("chrome_three", GPU_CHROME_THREEJS),
                            ("blender", GPU_BLENDER_CYCLES), ("motion_pack", GPU_MOTION_PACK)] if on]
print(f"Task: {TASK} | approved: {I_APPROVE_COMPUTE} | save to Drive: {SAVE_TO_DRIVE} | auto-stop: {STOP_RUNTIME_WHEN_DONE}")
if STOP_RUNTIME_WHEN_DONE and not SAVE_TO_DRIVE:
    print("⚠️ Auto-stop is on but Drive saving is off: results would be lost. Turn SAVE_TO_DRIVE on.")
"""),
code("""
#@title ② Prepare: get the studio code, connect Google Drive, check the hardware { display-mode: "form" }
import subprocess, sys, os
from pathlib import Path
STUDIO = Path("/content/why-channel-studio")
if not (STUDIO / ".git").exists():
    subprocess.run(["git", "clone", "--depth", "50", "https://github.com/Sandy2606/why-channel-studio.git", str(STUDIO)], check=True)
sys.path.insert(0, str(STUDIO / "filmmaking_lab/compute/colab_studio"))
import importlib, why_colab as W
importlib.reload(W)
STUDIO = W.get_studio(STUDIO_REF, str(STUDIO))
importlib.reload(W)   # use the module from the checked-out ref
OUT = W.prepare_output(SAVE_TO_DRIVE, f"{W.now_tag()}_{TASK}")
HW = W.hardware_report(OUT)
"""),
code("""
#@title ③ Install only what the selected task needs { display-mode: "form" }
W.install_for(TASK)
"""),
md("""
### ④ Run the task
- **hardware_check** — nothing more runs (② already saved `hardware.json`).
- **cpu_benchmark** — real C++ 3D Styles scenes (miniature city, river valley) from `animation_library/cpp-3d-styles/src`. Re-running skips measurements already in `results.csv`. Writes `report.md` with the comparison to Claude's 2-core benchmark.
- **cpu_render_resume** — renders the chosen frames in 24-frame chunks to Drive; if the runtime disconnects, run ② then ④ again and only the missing chunks render.
- **gpu_checks** — OpenGL/EGL shader test, Chromium WebGL/WebGPU + three.js, Blender 5.2.5 Cycles (OptiX/CUDA only), motion-pack `mp doctor`. Each reports PASS only when the NVIDIA GPU is proven to be used.
"""),
code("""
#@title ④ Run the selected task (needs I_APPROVE_COMPUTE for anything heavy) { display-mode: "form" }
RESULT = None
try:
    if TASK == "hardware_check":
        print("Hardware report saved in ②. Nothing else to run.")
    elif TASK == "cpu_benchmark":
        RESULT = W.cpu_benchmark(STUDIO, OUT, SCENE_LIST, RESOLUTION, BENCH_FRAMES, BENCH_FIRST_FRAME, I_APPROVE_COMPUTE)
    elif TASK == "cpu_render_resume":
        OUT = W.prepare_output(SAVE_TO_DRIVE, "renders")   # fixed folder so a re-run resumes
        RESULT = W.render_resumable(STUDIO, OUT, RENDER_SCENE, RESOLUTION, RENDER_FIRST_FRAME, RENDER_LAST_FRAME, I_APPROVE_COMPUTE)
    elif TASK == "gpu_checks":
        RESULT = W.gpu_checks(STUDIO, OUT, I_APPROVE_COMPUTE, GPU_LIST)
finally:
    if STOP_RUNTIME_WHEN_DONE and SAVE_TO_DRIVE and I_APPROVE_COMPUTE:
        W.stop_runtime()
"""),
code("""
#@title ⑤ Save the source code and settings used, next to the results { display-mode: "form" }
import json
W.archive_sources(STUDIO, OUT, ["miniature_city", "river_valley"])
(OUT / "settings.json").write_text(json.dumps({k: v for k, v in globals().items() if k.isupper() and isinstance(v, (str, int, bool, list))}, indent=2))
print("Saved to", OUT)
"""),
md("""
## ⑥ Stop the runtime when you are done
Run the cell below. It calls Colab's `runtime.unassign()`, which releases the machine and stops compute-unit use.
**Anything not in Google Drive is deleted.**

Other ways: menu **Runtime ▸ Disconnect and delete runtime** (phone: ⋮ ▸ *Disconnect and delete runtime*), or close the session from *Manage sessions*.
Check afterwards that no session is listed as active.
"""),
code("""
#@title ⑥ STOP THE RUNTIME { display-mode: "form" }
from google.colab import runtime
print("Releasing the runtime…")
runtime.unassign()
"""),
]

nb = {"nbformat": 4, "nbformat_minor": 0,
      "metadata": {"colab": {"provenance": [], "name": "WHY_Colab_Render_Studio.ipynb"},
                   "kernelspec": {"name": "python3", "display_name": "Python 3"},
                   "language_info": {"name": "python"}},
      "cells": cells}
out = Path(__file__).resolve().parents[1] / "WHY_Colab_Render_Studio.ipynb"
out.write_text(json.dumps(nb, indent=1, ensure_ascii=False) + "\n")
print("wrote", out)
