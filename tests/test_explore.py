import pandas as pd

from ml import explore


def make_tickets() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "subject": ["VPN down", None, "Invoice wrong", "Passwort"],
            "body": ["Cannot connect.", "Laptop broken.", "Charged twice.", "Bitte helfen."],
            "queue": ["IT Support", "IT Support", "Billing and Payments", "IT Support"],
            "priority": ["high", "medium", "low", "low"],
            "language": ["en", "en", "en", "de"],
        }
    )


def test_english_only_drops_other_languages():
    df = explore.english_only(make_tickets())
    assert len(df) == 3
    assert set(df["language"]) == {"en"}


def test_build_text_joins_subject_and_body():
    text = explore.build_text(make_tickets())
    assert text[0] == "VPN down\n\nCannot connect."


def test_build_text_handles_missing_subject():
    text = explore.build_text(make_tickets())
    assert text[1] == "Laptop broken."


def test_distribution_percentages_add_up_to_100():
    table = explore.distribution(pd.Series(["a", "a", "b"]))
    assert table.loc["a", "count"] == 2
    assert table["percent"].sum() == 100.0


def test_markdown_table_has_header_separator_and_rows():
    df = pd.DataFrame({"count": [2, 1]}, index=pd.Index(["a", "b"], name="label"))
    lines = explore.to_markdown_table(df).splitlines()
    assert lines[0] == "| label | count |"
    assert lines[1] == "|---|---|"
    assert lines[2] == "| a | 2 |"
    assert len(lines) == 4


def test_profile_contains_every_section():
    report = explore.profile(make_tickets())
    for heading in [
        "## Size",
        "## Missing values",
        "## Text length",
        "## Category (queue) distribution",
        "## Priority distribution",
        "## Category vs priority",
    ]:
        assert heading in report
    assert "English rows kept: 3" in report
