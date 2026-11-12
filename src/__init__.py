"""Shared utilities for the CSC17104 final project."""

import os
import sys
from pathlib import Path


def _ensure_conda_dll_path() -> None:
    """Ensure Windows Conda Library\\bin is on PATH for delay-loaded BLAS/MKL DLLs.

    When VS Code Jupyter launches a Conda kernel directly without full shell
    activation, `<env>\\Library\\bin` may be missing from PATH, causing Windows
    fatal exception 0xc06d007f on the first BLAS/MKL call (e.g. `@` / matmul in
    matplotlib/seaborn).
    """
    if sys.platform != "win32":
        return

    prefix = Path(sys.prefix)
    candidate_dirs = [
        prefix / "Library" / "bin",
        prefix / "Library" / "mingw-w64" / "bin",
        prefix / "Library" / "usr" / "bin",
        prefix / "Scripts",
        prefix,
    ]
    current_path = os.environ.get("PATH", "")
    path_entries = current_path.split(os.pathsep) if current_path else []
    normalized = {os.path.normcase(os.path.normpath(p)) for p in path_entries if p}

    missing = []
    for directory in candidate_dirs:
        if directory.is_dir():
            dir_str = str(directory)
            norm = os.path.normcase(os.path.normpath(dir_str))
            if norm not in normalized:
                missing.append(dir_str)
                normalized.add(norm)

    if missing:
        os.environ["PATH"] = os.pathsep.join(missing + path_entries)


_ensure_conda_dll_path()
