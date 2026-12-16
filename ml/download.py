"""Download the raw ticket dataset from Hugging Face into data/raw/.

Run from the project root:  python -m ml.download
"""

from pathlib import Path

from huggingface_hub import hf_hub_download

from ml import config


def download() -> Path:
    """Fetch the pinned CSV (skipped if it is already there) and return its path."""
    path = hf_hub_download(
        repo_id=config.DATASET_REPO,
        filename=config.DATASET_FILE,
        revision=config.DATASET_REVISION,
        repo_type="dataset",
        local_dir=config.RAW_DIR,
    )
    return Path(path)


if __name__ == "__main__":
    saved = download()
    size_mb = saved.stat().st_size / 1_000_000
    print(f"Saved {saved} ({size_mb:.1f} MB)")
