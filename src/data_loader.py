"""Data loader module for CSC17104 Final Project.
Centralizes paths to raw and processed data.
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
PROCESSED_DIR = ROOT / "data" / "processed"


def load_postings() -> pd.DataFrame:
    """Load job_postings.csv into a pandas DataFrame."""
    path = RAW_DIR / "job_postings.csv"
    if not path.exists():
        raise FileNotFoundError(
            f"Missing {path}. Please run `python src/download_data.py` first."
        )
    return pd.read_csv(path)


def load_skills() -> pd.DataFrame:
    """Load job_skills.csv into a pandas DataFrame."""
    path = RAW_DIR / "job_skills.csv"
    if not path.exists():
        raise FileNotFoundError(
            f"Missing {path}. Please run `python src/download_data.py` first."
        )
    return pd.read_csv(path)


def load_summary() -> pd.DataFrame:
    """Load job_summary.csv into a pandas DataFrame."""
    path = RAW_DIR / "job_summary.csv"
    if not path.exists():
        raise FileNotFoundError(
            f"Missing {path}. Please run `python src/download_data.py` first."
        )
    return pd.read_csv(path)


def merge_job_skills(postings: pd.DataFrame, skills: pd.DataFrame) -> pd.DataFrame:
    """Join the two tables and report missing keys in both directions."""
    left = postings["job_link"]
    right = skills["job_link"]
    if left.isna().any() or right.isna().any():
        raise ValueError("job_link contains missing keys.")
    joined = postings.merge(skills, on="job_link", how="inner", validate="one_to_one")
    print(f"Ghép {len(left):,} tin × {len(right):,} bản kỹ năng, thu được {len(joined):,} tin.")
    print(f"Chỉ có ở bảng tin: {(~left.isin(right)).sum():,}. Chỉ có ở bảng kỹ năng: {(~right.isin(left)).sum():,}.")
    return joined
