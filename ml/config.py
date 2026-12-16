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

# Source dataset on Hugging Face (synthetic tickets, CC BY-NC 4.0).
# The revision is a commit hash, so every download gets exactly the same file.
DATASET_REPO = "Tobi-Bueck/customer-support-tickets"
DATASET_FILE = "aa_dataset-tickets-multi-lang-5-2-50-version.csv"
DATASET_REVISION = "ddf1c81a5475992c4fa6752bf1e8b4e31f07bbeb"
RAW_FILE = RAW_DIR / DATASET_FILE

LANGUAGE = "en"  # we keep English tickets only
