"""Explore the raw dataset and write a short data report to reports/eda.md.

Run from the project root:  python -m ml.explore
"""

from pathlib import Path

import pandas as pd

from ml import config


def load_raw(path: Path = config.RAW_FILE) -> pd.DataFrame:
    """Read the raw CSV exactly as downloaded."""
    return pd.read_csv(path)


def english_only(df: pd.DataFrame, language: str = config.LANGUAGE) -> pd.DataFrame:
    """Keep only the tickets in one language."""
    return df[df["language"] == language].reset_index(drop=True)


def build_text(df: pd.DataFrame) -> pd.Series:
    """Model input: subject and body joined. Some tickets have no subject."""
    subject = df["subject"].fillna("").str.strip()
    body = df["body"].fillna("").str.strip()
    return (subject + "\n\n" + body).str.strip()


def distribution(values: pd.Series) -> pd.DataFrame:
    """Count and percentage of each label, largest first."""
    counts = values.value_counts()
    return pd.DataFrame(
        {
            "count": counts,
            "percent": (counts / counts.sum() * 100).round(1),
        }
    )


def to_markdown_table(df: pd.DataFrame) -> str:
    """Render a DataFrame as a Markdown table (index becomes the first column)."""
    header = [str(df.index.name or "")] + [str(c) for c in df.columns]
    lines = [
        "| " + " | ".join(header) + " |",
        "|" + "---|" * len(header),
    ]
    # itertuples keeps each column's type (iterrows would turn counts into floats)
    for index, *values in df.itertuples():
        cells = [str(index)] + [str(value) for value in values]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def profile(raw: pd.DataFrame) -> str:
    """Build the Markdown report."""
    df = english_only(raw)
    text = build_text(df)
    words = text.str.split().str.len()

    missing = df[["subject", "body", "queue", "priority"]].isna().sum()
    missing_table = missing.rename("missing").to_frame()
    missing_table.index.name = "column"

    length_table = words.describe().round(1).rename("words").to_frame()
    length_table.index.name = "statistic"

    queue_table = distribution(df["queue"])
    queue_table.index.name = "queue (category)"
    priority_table = distribution(df["priority"])
    priority_table.index.name = "priority"

    cross = pd.crosstab(df["queue"], df["priority"])
    cross.index.name = "queue \\ priority"

    sections = [
        "# Data report: raw tickets",
        "",
        f"Source: `{config.DATASET_REPO}` / `{config.DATASET_FILE}` "
        f"(revision `{config.DATASET_REVISION[:7]}`).",
        "",
        "## Size",
        "",
        f"- All rows: {len(raw):,}",
        f"- Rows per language: {raw['language'].value_counts().to_dict()}",
        f"- English rows kept: {len(df):,}",
        f"- Duplicate texts (subject + body): {int(text.duplicated().sum())}",
        "",
        "## Missing values (English rows)",
        "",
        to_markdown_table(missing_table),
        "",
        "## Text length in words (subject + body)",
        "",
        to_markdown_table(length_table),
        "",
        "## Category (queue) distribution",
        "",
        to_markdown_table(queue_table),
        "",
        "## Priority distribution",
        "",
        to_markdown_table(priority_table),
        "",
        "## Category vs priority",
        "",
        to_markdown_table(cross),
        "",
    ]
    return "\n".join(sections)


def main() -> None:
    report = profile(load_raw())
    config.REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    out = config.REPORTS_DIR / "eda.md"
    out.write_text(report, encoding="utf-8")
    print(report)
    print(f"Report written to {out}")


if __name__ == "__main__":
    main()
