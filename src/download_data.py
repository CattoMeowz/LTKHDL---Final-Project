r"""Script to download the Kaggle dataset into data/raw/.
Dataset: https://www.kaggle.com/datasets/asaniczka/data-science-job-postings-and-skills

Prerequisites:
  1. Kaggle Account with API Token:
     - Go to kaggle.com -> Account -> Create New Token -> downloads kaggle.json
     - Place kaggle.json in:
       * Windows: C:\Users\<Username>\.kaggle\kaggle.json
       * Linux/macOS: ~/.kaggle/kaggle.json
  2. Run:
     python src/download_data.py
"""
import subprocess
import sys
from pathlib import Path

DATASET = "asaniczka/data-science-job-postings-and-skills"
DATASET_VERSION = 2
ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"


def main():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Downloading dataset '{DATASET}', version {DATASET_VERSION}, into {RAW_DIR}...")
    try:
        subprocess.run(
            [
                sys.executable,
                "-m",
                "kaggle",
                "datasets",
                "download",
                f"{DATASET}/{DATASET_VERSION}",
                "-p",
                str(RAW_DIR),
                "--unzip",
            ],
            check=True,
        )
        print("Download & extraction complete! Files in data/raw:")
        for p in sorted(RAW_DIR.iterdir()):
            if p.is_file() and not p.name.startswith("."):
                size_mb = p.stat().st_size / (1024 * 1024)
                print(f"  - {p.name} ({size_mb:.2f} MB)")
    except FileNotFoundError:
        print(
            "ERROR: Unable to start the dataset downloader. "
            "Please activate the project environment and install its dependencies."
        )
        sys.exit(1)
    except subprocess.CalledProcessError as e:
        print(f"ERROR downloading dataset: {e}")
        print("Check the Kaggle error above, the project environment and your Kaggle credentials.")
        sys.exit(1)


if __name__ == "__main__":
    main()
