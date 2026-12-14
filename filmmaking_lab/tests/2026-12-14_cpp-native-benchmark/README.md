# C++ 3D Styles — native CPU benchmark and three WHY? proof clips (2026-12-14)

Experiment only. Not a production rule. Nothing in `playbook/`, `pipeline/`, `setup.sh` or any video project was changed.

Upstream: [petergpt/cpp-3d-styles](https://github.com/petergpt/cpp-3d-styles) at `839fc738a85513fc7bd14fb36076029e3d6ac89f`, MIT (see `catalog/repos.tsv`, fetched with `catalog/clone.sh`).

## Folder layout

| Path | What it is |
|---|---|
| `chatgpt_package/original/` | ChatGPT's unmodified upstream files (`examples/wet-enamel`): `main.cpp`, `enamel.hpp`, `lamp.hpp`, `test.cpp` |
| `chatgpt_package/modified/` | ChatGPT's portrait adaptation `portrait.cpp` (kept separate from the originals) |
| `chatgpt_package/REPORT_chatgpt.md`, `media/` | ChatGPT's report, renders and contact sheet, as delivered |
| `chatgpt_package/LICENSE` | Upstream MIT licence |
| `claude/bench/` | Benchmark scripts (`bench.py`, `batch.py`, `prender.py` parallel renderer) and raw results |
| `claude/clips/clipA…C/` | Source of the three proof clips. `PROVENANCE.txt` says which files are unmodified upstream copies; `lens.hpp.diff` shows the only edits to upstream files. `build.sh` rebuilds each clip. |
| `claude/clips/LICENSE` | Upstream MIT licence that covers the adapted code |
| `claude/frames/` | Representative 1080 × 1920 frames (JPEG q95) |
| `claude/comparison/` | Side-by-side with the original styles |
| `claude/*.mp4` | The three proof clips (8 s, 1080 × 1920, 24 fps, silent) |
| `OWNER_REVIEW.md` | Owner's scores and decision (approved as EXPERIMENTAL; Clip B not a production reference). Closed: no re-renders. |
| `REPORT.md` | Full findings: style picks, timings, optimisation, quality, limits, production assessment |

## Verification of ChatGPT's package (Claude, this session)
- A real clone at the pinned commit now exists. `git hash-object` of ChatGPT's `main.cpp`, `enamel.hpp`, `lamp.hpp`, `test.cpp` and `LICENSE` **match** the repository byte for byte.
- `test.cpp` compiles with clang++ 18 (C++20) and passes: "the iris opens, both marks travel with the blade and each finish differs."
- ChatGPT's other results (full 6 s film, portrait adaptation, 2.3 s per 1080 × 1920 frame on 5 CPUs) were not repeated, as asked.
