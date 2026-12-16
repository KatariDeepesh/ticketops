import pandas as pd

from ml import prepare

CATEGORIES = ["Technical Support", "Billing and Payments"]
PRIORITIES = ["high", "medium", "low"]


def make_raw(rows_per_combo: int = 20) -> pd.DataFrame:
    """Fake raw data: every category/priority pair, plus noise to be cleaned away."""
    records = []
    for category in CATEGORIES:
        for priority in PRIORITIES:
            for i in range(rows_per_combo):
                records.append(
                    {
                        "subject": f"{category} {priority} {i}",
                        "body": "Some details.",
                        "queue": f" {category} ",
                        "priority": priority.upper(),
                        "language": "en",
                    }
                )
    noise = [
        # German ticket: dropped
        {"subject": "Hallo", "body": "Text", "queue": "IT Support", "priority": "low",
         "language": "de"},
        # Duplicate of an existing English ticket: dropped
        dict(records[0]),
        # Empty text: dropped
        {"subject": None, "body": "  ", "queue": "IT Support", "priority": "low",
         "language": "en"},
    ]  # fmt: skip
    return pd.DataFrame(records + noise)


def test_clean_keeps_three_columns_and_tidies_labels():
    df = prepare.clean(make_raw())
    assert list(df.columns) == ["text", "category", "priority"]
    assert set(df["category"]) == set(CATEGORIES)
    assert set(df["priority"]) == set(PRIORITIES)


def test_clean_drops_other_languages_duplicates_and_empty_texts():
    df = prepare.clean(make_raw(rows_per_combo=20))
    assert len(df) == len(CATEGORIES) * len(PRIORITIES) * 20
    assert df["text"].is_unique
    assert (df["text"].str.len() > 0).all()


def test_split_sizes_are_70_15_15():
    df = prepare.clean(make_raw(rows_per_combo=20))  # 120 rows
    train, validation, test = prepare.split(df)
    assert (len(train), len(validation), len(test)) == (84, 18, 18)


def test_split_has_no_overlap():
    train, validation, test = prepare.split(prepare.clean(make_raw()))
    texts = [set(part["text"]) for part in (train, validation, test)]
    assert texts[0].isdisjoint(texts[1])
    assert texts[0].isdisjoint(texts[2])
    assert texts[1].isdisjoint(texts[2])


def test_split_is_stratified():
    train, validation, test = prepare.split(prepare.clean(make_raw(rows_per_combo=20)))
    for part in (train, validation, test):
        combos = part.groupby(["category", "priority"]).size()
        assert len(combos) == len(CATEGORIES) * len(PRIORITIES)  # every pair present
        assert combos.max() - combos.min() <= 1  # and evenly spread


def test_split_is_repeatable_with_the_same_seed():
    df = prepare.clean(make_raw())
    first = prepare.split(df, seed=42)
    second = prepare.split(df, seed=42)
    for a, b in zip(first, second, strict=True):
        pd.testing.assert_frame_equal(a, b)
