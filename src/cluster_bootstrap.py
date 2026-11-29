"""Resample additive statistics while keeping company clusters intact."""
import numpy as np


def resample_company_totals(totals: np.ndarray, *, repeats: int = 2000, seed: int = 42) -> np.ndarray:
    """Return sums across company rows for each bootstrap draw."""
    if len(totals) < 2:
        return np.empty((0, totals.shape[1]), dtype=float)
    rng = np.random.default_rng(seed)
    draws = np.empty((repeats, totals.shape[1]), dtype=float)
    for i in range(repeats):
        selected = rng.integers(len(totals), size=len(totals))
        draws[i] = totals[selected].sum(axis=0)
    return draws
