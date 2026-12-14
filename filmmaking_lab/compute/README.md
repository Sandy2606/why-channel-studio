# Compute resources for the Filmmaking Lab

Where lab renders can run. Documentation only: **no runtime has been started from here, no compute units bought, no new subscription.** Nothing in `playbook/` or `pipeline/` depends on this folder.

| Resource | Status | Cores / GPU | Use | File |
|---|---|---|---|---|
| Claude cloud workspace | In use | 2 CPU cores, 7 GB RAM, no GPU | Drafts, all benchmarks so far | — |
| Owner's laptop (Dell Latitude 7420) | Available | 4 cores / 8 threads (Intel, integrated graphics), no NVIDIA GPU | Overnight CPU renders (projection only) | — |
| **Google Colab Pro** (via the owner's Google AI subscription) | **Verified by the owner, 2026-12-14; not yet connected to our workflow** | A100 80 GB runtime: 12 logical CPUs, 167 GiB RAM; G4, A100, L4, T4 selectable | CPU-parallel C++ renders and GPU renders | `colab.md` |

Next tests are queued in `benchmark_plan.md`.

**Colab notebook:** `WHY_Colab_Render_Studio.ipynb` (how to run: `RUN_ON_COLAB.md`; helper code: `colab_studio/why_colab.py`; regenerate with `colab_studio/make_notebook.py`). Status: tested on Linux, **not yet run on Colab**.

## Rules for any paid runtime (lab guardrails)
1. The owner approves each runtime session before it starts (type, expected duration, purpose).
2. Every session has a written stop step (`colab stop`, `delete_runtime`, or Runtime ▸ Disconnect and delete) and a time limit.
3. Use the cheapest runtime that fits the test: CPU for C++ 3D Styles; T4 or L4 before A100 for GPU tests.
4. Bring results back (MP4s, logs, timings) before stopping; Colab storage is temporary.
5. Record the session in `tests/` with runtime type, duration and result.
