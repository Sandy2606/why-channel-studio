# Run the WHY? Colab Render Studio (phone or laptop)

**Status:** the notebook's code was tested on a Linux machine (hardware report, approval gate, CPU benchmark, interrupted-then-resumed render, GPU "skip" path). **It has not run on Google Colab yet**; your first run is the verification.

## Open it
Tap this link while signed in to the Google account that has Google AI Pro:

https://colab.research.google.com/github/Sandy2606/why-channel-studio/blob/main/filmmaking_lab/compute/WHY_Colab_Render_Studio.ipynb

(Or in Colab: File ▸ Open notebook ▸ GitHub ▸ `Sandy2606/why-channel-studio`.) Colab may warn that the notebook is from GitHub; that is expected. Use *File ▸ Save a copy in Drive* if you want your own copy.

## First session: hardware check only (no approval needed, minutes)
1. Runtime ▸ Change runtime type ▸ **CPU**.
2. ① Settings: leave `TASK = hardware_check`. Tap ▶.
3. ② Tap ▶. Allow Google Drive access when asked. It prints CPUs, RAM, GPU, disk.
4. ⑥ Tap ▶ to stop the runtime.
5. Send me `Drive/WHY_Colab_Render_Studio/<date>_hardware_check/hardware.json` (or a screenshot).

## Second session: CPU benchmark (needs your approval)
1. Runtime type **CPU**.
2. ① `TASK = cpu_benchmark`, `BENCH_SCENES = both`, `RESOLUTION = 1080x1920`, `BENCH_FRAMES = 48`, tick **I_APPROVE_COMPUTE**, optionally tick STOP_RUNTIME_WHEN_DONE.
3. ▶ ① ② ③ ④ ⑤, then ⑥ (if auto-stop was off).
4. Results: `results.csv`, `report.md`, a sample clip per scene, `sources/` — in Drive.
Worker counts 1, 2, 4, 6, 8, 12 are capped at the CPUs the runtime actually has. If the runtime disconnects, run ② and ④ again: finished measurements are skipped.

## GPU checks (later, separately approved)
Runtime type **T4** first. ① `TASK = gpu_checks`, tick I_APPROVE_COMPUTE. Each check reports PASS only when the NVIDIA GPU is proven to be used:
- OpenGL/EGL shader: `GL_RENDERER` must be NVIDIA, then a 1080×1920 shader timing.
- Chromium WebGL/WebGPU + three.js r170: the unmasked WebGL renderer must be NVIDIA (SwiftShader/llvmpipe = FAIL).
- Blender 5.2.5 Cycles (checksum-verified download): OptiX or CUDA devices only, CPU not added; FAIL if none.
- motion-pack: its own `mp doctor`, which refuses software WebGL.

## Stopping
Always run ⑥ or use **Runtime ▸ Disconnect and delete runtime** (phone: ⋮ menu). Then check *Runtime ▸ Manage sessions* shows nothing active. Stopping ends compute-unit use; files not in Drive are deleted.
