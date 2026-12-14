# Google Colab Pro for WHY? rendering

## 1. What the owner verified (2026-12-14)
Access to **Google Colab Pro** through the existing Google AI subscription. One allocated runtime:

| Item | Value |
|---|---|
| GPU | NVIDIA A100-SXM4, 80 GB VRAM |
| CPU | 12 logical CPUs |
| System RAM | 167 GiB |
| Temporary disk | ≈ 236 GB available |
| Driver | CUDA 13.0 support |
| Selectable runtime types | G4, A100, L4, T4 |

The runtime was **terminated**; no sessions are active. Allocation varies by session, so these specs are not guaranteed next time. Colab Pro runtime time is metered (compute units); current rates were not checked here — check in Colab before any session.

## 2. Officially supported ways to connect (researched 2026-12-14, not yet tested)

| Path | What it is | Fits our workflow | Notes |
|---|---|---|---|
| **Google Colab CLI** (`google-colab-cli`, github.com/googlecolab/google-colab-cli; PyPI) | Google's command-line tool, announced June 2026: provision CPU/GPU/TPU runtimes, run local scripts on them (`colab new`, `colab exec`, `colab stop`), move files, keep-alive. | **Best fit for batch renders.** A render job is: upload source → build → render → download MP4 → stop. | Linux and macOS (owner's Windows laptop → use WSL). Auth by browser OAuth code or Application Default Credentials. Listed GPU types include T4, L4, G4, H100, A100. |
| **Colab API remote MCP server** (`https://colaboratory.googleapis.com/mcp`, developers.google.com/colab/api/reference/mcp) | Google-hosted MCP endpoint with tools such as `list_runtime_specs`, `get_subscription`, `create_runtime`, `create_session`, `execute_code`, `get_runtime`, `delete_runtime`. | Good for agent-driven jobs if it can be enabled for the owner's account. | Needs MCP enabled and authentication set up (Google Cloud MCP setup). Runtime creation is quota-limited; quota errors are returned as FAILED_PRECONDITION / RESOURCE_EXHAUSTED. Whether consumer Colab Pro accounts can use it through claude.ai is unverified. |
| **Colab MCP server** (github.com/googlecolab/colab-mcp, Apache-2.0, March 2026) | A local MCP server that connects a local agent (Claude Code, Gemini CLI) to a Colab notebook session open in the browser. | Interactive notebook work on the owner's computer. | Runs locally; not reachable from this cloud workspace. |
| **Plain notebook** (colab.research.google.com) | Owner opens a prepared `.ipynb`, picks the runtime, runs all cells. | Simplest first test; no setup. | Manual steps; the notebook must download results to Drive or the browser. |
| Colab Enterprise (Google Cloud: `gcloud colab`, notebook execution jobs) | Cloud project billing, separate from Colab Pro. | **Not applicable**: it would need a Google Cloud project and separate billing. | Listed only so it isn't confused with Colab Pro. |

### Does our consumer Google AI Pro plan support these? (researched 2026-12-14)
| Option | Consumer Google AI Pro | Evidence | Verified by us? |
|---|---|---|---|
| Colab notebook in the browser | **Yes.** Google AI Pro lists Google Colab among its benefits; the plans page states 200 Colab compute units per month for AI Pro. | Google One help page; one.google.com plans page; Google Developers Blog, 22 Sep 2026 | Yes — the owner allocated an A100 runtime on 2026-12-14 |
| Official Colab CLI | **Probably yes.** It signs in with the user's own Google account (OAuth) and shows the account's compute-unit balance (`colab usage`). Its README names no account tiers; high-memory shapes need a Pro/Pro+ entitlement. A third-party write-up shows it working on a consumer AI Ultra account. Linux and macOS only (Windows → WSL). | github.com/googlecolab/google-colab-cli README | **No** — first step: `colab usage` on the owner's laptop |
| Colab API remote MCP (`colaboratory.googleapis.com/mcp`) | **Unclear.** Its `get_subscription` tool reports free / Pro / Pro+, which suggests consumer tiers, but it must be enabled and authenticated through Google Cloud MCP setup. | developers.google.com/colab/api/reference/mcp | **No** |
| Local Colab MCP server (`googlecolab/colab-mcp`) | Works with a normal Colab session open in the browser; needs a local agent (Claude Code, Gemini CLI). | github.com/googlecolab/colab-mcp | **No** |
| Background execution (runtime keeps running after the tab closes) | **Not included in AI Pro** according to third-party reports of the plan benefits (listed for AI Ultra). Keep the Colab tab open during long renders, or rely on the resumable render. | Third-party summaries of the 22 Sep 2026 announcement | No |

### Target agent workflow (later, once verified)
1. Claude or ChatGPT prepares a render job: studio commit, scene, frame range, resolution, workers.
2. Job submitted with the official CLI from the owner's laptop: `colab new` (CPU first) → `colab upload` / `git clone` → `colab exec -f job.py` → `colab download` → `colab stop`.
3. Results land in Drive or locally; Claude reviews and records them in `tests/`.
4. The runtime is always stopped at the end, success or failure.

Not allowed: unofficial tunnels (ngrok, SSH hacks), sharing OAuth tokens or credentials with any agent or file, bypassing Colab usage limits, buying compute units.

**Constraint today:** this Claude cloud workspace reaches only an allowlist of hosts, so Claude cannot drive Colab directly from here. The owner runs the notebook; Claude prepares it and analyses the results.

## 3. Two rendering paths

### Path A — CPU-parallel C++ 3D Styles
- The renderers are **single-threaded CPU code**. A GPU does **not** speed them up; on Colab they gain only from **more CPU cores**.
- Run `animation_library/cpp-3d-styles/src/tools/prender.py` with one worker per core (12 on the verified runtime; try 10–12, since logical CPUs may be hyperthreads).
- **Projection (not measured):** 2 cores gave 1.4–2.2 s/frame at 1080 × 1920. With 12 logical CPUs, expect roughly 4–6× faster → **≈ 10–25 min for a 2.5-min film**. Still not the 5-minute target.
- Pick the cheapest runtime that offers the most CPUs; an A100 is not needed for this path. Check `nproc` first.
- Dependencies: `apt-get install clang ffmpeg` (Colab images usually include ffmpeg), Python 3.

### Path B — GPU engines
Candidates that genuinely need or benefit from a GPU:
- **Blender Cycles** (CUDA/OptiX) for physically based hero shots.
- **motion-pack** 3D styles: its renderer refuses software WebGL (`tests/2026-12-14_native-benchmark/REPORT.md`), so it needs a hardware GPU.
- **WebGL / Three.js / shader films** (every-frame-is-code, our Three.js engine) under headless Chromium with GPU acceleration. Getting hardware WebGL in a headless Colab VM (EGL/Vulkan) is **unverified** and must be tested first.
- SDF/raymarched shaders could be ported to GPU, but that is new engineering, not a free speed-up.

## 4. First Colab session (proposal, needs owner approval)
Use `WHY_Colab_Render_Studio.ipynb` (instructions: `RUN_ON_COLAB.md`).
1. CPU or T4 runtime, ≤ 30 minutes.
2. `nproc`, `nvidia-smi`, `clang --version`, `ffmpeg -version`.
3. C++: render Clip C (miniature city) 192 frames at 1080 × 1920 with 1, 6 and 12 workers; record s/frame.
4. GPU smoke test: headless Chromium `chrome://gpu` report (is WebGL hardware-accelerated?).
5. Download results, stop the runtime, record in `tests/`.
