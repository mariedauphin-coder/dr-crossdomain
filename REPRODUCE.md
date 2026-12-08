# Reproduce

Exact commands, in order. A step is added here only after it has been run
successfully.

## Step 1: environment on the CPU machine (Ubuntu 24.04, Python 3.12)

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
python3 -m venv .venv
```

```bash
source .venv/bin/activate
```

```bash
pip install --upgrade pip
```

```bash
pip install -r requirements-cpu.txt
```

```bash
python -m src.check_env --out results/env_dell.json
```

The last command prints the package versions, runs one forward pass and saves
the record to `results/env_dell.json`.

## Step 2 onwards

Not written yet.
