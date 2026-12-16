"""Clean the raw tickets and split them into train / validation / test.

Run from the project root:  python -m ml.prepare

Output (git-ignored, versioned by DVC in v2):
    data/processed/train.parquet
    data/processed/validation.parquet
    data/processed/test.parquet
Each file has three columns: text, category, priority.
"""

import pandas as pd
from sklearn.model_selection import train_test_split

from ml import config
from ml.explore import build_text, english_only, load_raw

TRAIN_SIZE = 0.70
VALIDATION_SIZE = 0.15
TEST_SIZE = 0.15
SPLITS = ("train", "validation", "test")


def clean(raw: pd.DataFrame) -> pd.DataFrame:
    """English rows only, one text column, tidy labels, no empty or duplicate texts."""
    df = english_only(raw)
    out = pd.DataFrame(
        {
            "text": build_text(df),
            "category": df["queue"].str.strip(),
            "priority": df["priority"].str.strip().str.lower(),
        }
    )
    out = out[out["text"].str.len() > 0]
    out = out.dropna(subset=["category", "priority"])
    out = out.drop_duplicates(subset="text")
    return out.reset_index(drop=True)


def split(
    df: pd.DataFrame, seed: int = config.RANDOM_SEED
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Stratified 70/15/15 split.

    Stratifying on category AND priority together keeps the mix of both
    labels the same in every split, so even the rarest combination
    appears in the test set.
    """
    strata = df["category"] + "|" + df["priority"]
    train, rest = train_test_split(
        df, test_size=VALIDATION_SIZE + TEST_SIZE, stratify=strata, random_state=seed
    )
    rest_strata = rest["category"] + "|" + rest["priority"]
    validation, test = train_test_split(
        rest,
        test_size=TEST_SIZE / (VALIDATION_SIZE + TEST_SIZE),
        stratify=rest_strata,
        random_state=seed,
    )
    return (
        train.reset_index(drop=True),
        validation.reset_index(drop=True),
        test.reset_index(drop=True),
    )


def main() -> None:
    df = clean(load_raw())
    parts = dict(zip(SPLITS, split(df), strict=True))

    config.PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Clean rows: {len(df):,}")
    for name, part in parts.items():
        path = config.PROCESSED_DIR / f"{name}.parquet"
        part.to_parquet(path, index=False)
        share = len(part) / len(df) * 100
        print(f"{name:<11} {len(part):>6,} rows ({share:.1f}%) -> {path}")

    # Quick check that stratification worked: category shares per split.
    shares = pd.DataFrame(
        {name: part["category"].value_counts(normalize=True) * 100 for name, part in parts.items()}
    ).round(1)
    print("\nCategory share (%) per split:")
    print(shares.to_string())


if __name__ == "__main__":
    main()
