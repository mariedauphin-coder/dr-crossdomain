# Lab notebook: dr-crossdomain

Rules: every decision, problem and fix is appended here with its date.
Old entries are never deleted or edited; a correction is a new entry that
points back to the old one.

---

## 2026-12-08: Step 1, repository skeleton

**Done**
- Created the repo layout from the project brief: `data_prep/`, `src/`,
  `notebooks/`, `splits/`, `results/`, `docs/`, plus `configs/` (needed in
  step 6 for `configs/frozen.yaml`).
- `.gitignore` excludes `data/`, model files (`*.pt`, `*.pth`, `*.ckpt`,
  `*.onnx`), virtual environments, caches, `kaggle.json` and `.env`.
- MIT licence.
- `requirements-cpu.txt` for the Dell with exact version pins.
- `requirements-colab.txt` for Colab, without torch (see decisions).
- `src/check_env.py` records the Dell environment to `results/env_dell.json`.

**Decisions**
- Pinned versions on the Dell are the newest releases on 2026-12-08 that
  resolve together for Python 3.12 (the default on Ubuntu 24.04):
  torch 2.15.0, torchvision 0.29.2, numpy 2.5.5 (full list in
  `requirements-cpu.txt`).
- Colab keeps its preinstalled torch/torchvision (CUDA build matched to its
  GPU driver). Consequence: the Colab versions may differ from the Dell and
  may change between sessions, so the training script must write the exact
  library versions into every `result.json`. To do in step 5.
- A tool for counting MACs is not chosen yet. It is only needed in step 9
  and will be chosen and recorded then.

**Not verified yet**
- The version set was checked by dependency resolution only. The actual
  install with the PyTorch CPU index (`download.pytorch.org/whl/cpu`) has not
  been run. It is first tested when the venv is built on the Dell; the result
  goes in the next entry.

**Open items for later steps**
- Head type (regression or ordinal) over grades 0 to 4: to be chosen,
  explained and recorded in step 5.
- APTOS competition data-use rules: to be read and recorded in step 2.

---

## 2026-12-08: Step 1, building the Dell environment (problems and fixes)

**Problem 1: wrong Python inside the venv.** The first venv was created
while Anaconda's `(base)` environment was active, so `python3` was
Anaconda's Python 3.11. `pip install -r requirements-cpu.txt` then failed:
numpy 2.5.5 requires Python 3.12 or newer.
*Fix:* `conda deactivate`, delete the venv, recreate it with the system
interpreter by full path: `/usr/bin/python3 -m venv .venv`.

**Problem 2 (correction to the step 1 entry above).** The step 1 entry says
the pins were resolved for Python 3.12, "the default on Ubuntu 24.04". That
assumption was wrong for this machine: `/usr/bin/python3.12` does not exist,
and apt shows the system Python is 3.14. The pinned versions were kept,
because every pinned package publishes a Python 3.14 build; this was checked
before installing, and the install below confirms it.

**Result.** With the system Python the install succeeded and
`python -m src.check_env` ran with `forward_pass_ok: true`. All versions are
in `results/env_dell.json` (Python 3.14.4, torch 2.15.0+cpu, torchvision
0.29.2+cpu, CPU 13th Gen Intel Core i5-1334U, no CUDA).

**Open points found in this run**
- The record shows kernel Linux 7.0.0-44, which is newer than Ubuntu 24.04
  ships, and Python 3.14 is not the 24.04 default. The project brief says
  Ubuntu 24.04. `src/check_env.py` now also records the distribution name
  (`os_release`) so the paper states the true OS; the environment record
  is regenerated after this change.
- PyTorch uses 10 threads by default on this CPU. The brief fixes the
  latency benchmark at 4 threads, so the benchmark script (step 9) must set
  the thread count explicitly.

---

## 2026-12-08: Step 1, first push and OS record

**OS.** After the `os_release` field was added, `results/env_dell.json`
records the Dell's OS as Ubuntu 26.04.1 LTS, not Ubuntu 24.04 as written in
the project brief. The paper will state the OS from `results/env_dell.json`.

**Mistake 1: old files pushed.** The first commit was pushed before the
updated files (from the environment-fix entry above) were copied in.
*Fix:* a second commit with the updated files. History was not rewritten.

**Mistake 2: an update zip was committed.** The update zip was unzipped
inside the repo folder, and `git add .` committed the zip itself
(`dr-crossdomain-step1-update.zip`). It holds only four project text files,
no data and no secrets, so it stays in the history.
*Fix:* removed it from the repo with `git rm`, and added `*.zip` to
`.gitignore` so archives cannot be committed by accident again.
