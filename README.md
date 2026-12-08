# dr-crossdomain

How much accuracy does a small, CPU-friendly diabetic retinopathy (DR) grading
model lose when it is tested on a different camera and patient population than
it was trained on, compared with a larger model? And does temperature scaling
fix the reliability of its probabilities?

The aim is honest external validation for low-resource clinics, not a new
state-of-the-art number on one dataset.

## Design in brief

| Part | Choice |
|---|---|
| Train / validation | APTOS 2019 (3,662 labelled images), stratified 80/20 split, seed 0 |
| External test 1 | IDRiD Disease Grading (516 images), never trained on |
| External test 2 | Messidor-2 with the adjudicated grades of Krause et al. (2018) |
| Small models | MobileNetV3-Large, EfficientNet-B0 |
| Large baseline | ResNet-50 |
| Seeds | 0, 1, 2 for every model |
| Metrics | QWK; referable-DR AUC and sensitivity at 90% specificity; ECE and Brier before/after temperature scaling; 95% bootstrap CIs; parameters, MACs, CPU latency |

## Rules of this repository

1. Every number in the paper comes from a file in `results/` produced by a run.
2. Hyperparameters are tuned on APTOS validation only; test sets are evaluated once.
3. Every decision, problem and fix is logged in `docs/LAB_NOTEBOOK.md`.
4. Negative results are reported.
5. Data, checkpoints and API keys are never committed.

## Status

Step 1 of 11 (setup). See `docs/LAB_NOTEBOOK.md`.

## Headline results

None yet. This section is filled only from `results/` after the full runs.

## Reproduce

See `REPRODUCE.md`.

## Licence

Code: MIT (see `LICENSE`). The datasets have their own licences and are not
redistributed here.
