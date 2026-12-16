"""Paths and constants shared by every ML script.

Keeping them in one place means no script hard-codes a path, and the
DVC pipeline (v2) can point at the same folders.
"""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"  # untouched download
PROCESSED_DIR = DATA_DIR / "processed"  # cleaned train/validation/test splits
MODELS_DIR = PROJECT_ROOT / "models"  # trained model files
REPORTS_DIR = PROJECT_ROOT / "reports"  # metrics and plots

RANDOM_SEED = 42  # same seed everywhere, so splits and training are repeatable
TARGETS = ("category", "priority")  # what the model predicts
