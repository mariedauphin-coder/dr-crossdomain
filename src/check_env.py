"""Check that the Python environment is set up correctly.

What this script does, in plain words:
  1. Imports every package the project needs. If one is missing, the import
     fails and you see which one.
  2. Prints the version of each package, the Python version, the CPU name
     and how many threads PyTorch will use.
  3. Runs one tiny forward pass through MobileNetV3-Large with random
     weights (no download, no data) to prove that PyTorch really works.
  4. Saves all of this to a JSON file, so the environment used for the
     paper is recorded in results/ and not just remembered.

It does NOT measure speed. The real latency benchmark is step 9.

Run from the repo root:
    python -m src.check_env --out results/env_dell.json
"""

import argparse
import json
import platform
import sys
from datetime import datetime, timezone
from pathlib import Path


def cpu_name() -> str:
    """Read the CPU model name from /proc/cpuinfo (Linux only)."""
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def os_release() -> str:
    """Read the distribution name, e.g. "Ubuntu 26.04 LTS", from /etc/os-release.

    platform.platform() only gives the kernel version, which does not say
    which Ubuntu release is installed.
    """
    try:
        for line in Path("/etc/os-release").read_text().splitlines():
            if line.startswith("PRETTY_NAME="):
                return line.split("=", 1)[1].strip().strip('"')
    except OSError:
        pass
    return "unknown"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--out", default="results/env_dell.json",
                        help="where to save the environment record")
    args = parser.parse_args()

    # Step 1: import everything. An ImportError here names the missing package.
    import cv2
    import imagehash
    import matplotlib
    import numpy
    import pandas
    import PIL
    import sklearn
    import torch
    import torchvision
    import tqdm
    import yaml

    # Step 2: collect the facts.
    info = {
        "recorded_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "python": sys.version.split()[0],
        "os": platform.platform(),
        "os_release": os_release(),
        "cpu": cpu_name(),
        "torch_threads": torch.get_num_threads(),
        "cuda_available": torch.cuda.is_available(),
        "packages": {
            "torch": torch.__version__,
            "torchvision": torchvision.__version__,
            "numpy": numpy.__version__,
            "pandas": pandas.__version__,
            "pillow": PIL.__version__,
            "opencv": cv2.__version__,
            "scikit-learn": sklearn.__version__,
            "imagehash": imagehash.__version__,
            "matplotlib": matplotlib.__version__,
            "pyyaml": yaml.__version__,
            "tqdm": tqdm.__version__,
        },
    }

    # Step 3: one forward pass with random weights (weights=None means
    # nothing is downloaded). Input is one fake 384x384 RGB image.
    model = torchvision.models.mobilenet_v3_large(weights=None).eval()
    with torch.no_grad():
        output = model(torch.zeros(1, 3, 384, 384))
    info["forward_pass_ok"] = list(output.shape) == [1, 1000]

    # Step 4: print and save.
    text = json.dumps(info, indent=2)
    print(text)
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text + "\n")
    print(f"\nSaved to {out_path}")

    if not info["forward_pass_ok"]:
        sys.exit("Forward pass gave an unexpected output shape.")


if __name__ == "__main__":
    main()
