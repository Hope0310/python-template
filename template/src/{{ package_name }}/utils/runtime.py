"""Runtime utilities for logging, reproducibility, and hardware device selection."""

from __future__ import annotations

import importlib
import logging
import os
import random


def setup_logging(level: str = "INFO") -> None:
    """Configure root logging with a concise timestamped format."""
    numeric_level = getattr(logging, level.upper(), logging.INFO)
    logging.basicConfig(
        level=numeric_level,
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        force=True,
    )


def set_seed(seed: int = 42) -> None:
    """Set random seeds across Python, NumPy, and PyTorch (if installed)."""
    random.seed(seed)
    os.environ["PYTHONHASHSEED"] = str(seed)

    try:
        np = importlib.import_module("numpy")
        np.random.seed(seed)
    except ImportError:
        pass

    try:
        torch = importlib.import_module("torch")
        torch.manual_seed(seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)
    except ImportError:
        pass


def get_device(preferred: str = "auto") -> str:
    """Select the best available compute device (cuda -> mps -> cpu)."""
    if preferred != "auto":
        return preferred

    try:
        torch = importlib.import_module("torch")
        if torch.cuda.is_available():
            return "cuda"
        if hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
            return "mps"
    except ImportError:
        pass

    return "cpu"
