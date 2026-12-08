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
