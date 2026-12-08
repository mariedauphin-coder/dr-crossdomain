# Reproduce

Exact commands, in order. A step is added here only after it has been run
successfully.

## Step 1: environment on the CPU machine (Dell, Ubuntu, system Python 3.14)

Tested on 2026-12-08 with Python 3.14.4 (record: `results/env_dell.json`).

Use the system Python, not Anaconda. If your prompt shows `(base)`, leave
conda first; otherwise `python3` points to Anaconda's Python 3.11, which
cannot install the pinned packages.

```bash
conda deactivate
```

```bash
sudo apt install -y python3-venv git
```

```bash
git clone https://github.com/mariedauphin-coder/dr-crossdomain.git
```

```bash
cd dr-crossdomain
```

```bash
/usr/bin/python3 -m venv .venv
```

```bash
source .venv/bin/activate
```

```bash
python --version
```

The last command must print `Python 3.14.x`.

```bash
pip install --upgrade pip
```

```bash
pip install -r requirements-cpu.txt
```

```bash
python -m src.check_env --out results/env_dell.json
```

The last command prints the package versions and the OS release, runs one
forward pass and saves the record to `results/env_dell.json`.

In every new terminal: `conda deactivate`, then `source .venv/bin/activate`.

## Step 2 onwards

Not written yet.
