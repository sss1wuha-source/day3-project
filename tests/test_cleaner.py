import pandas as pd
import pytest

from day3_pipeline.cleaner import clean_indicator


def test_clean_removes_missing_invalid_and_exact_duplicates():
    source = pd.DataFrame(
        {
            "Code": ["AAA", "BBB", "CCC", "AAA"],
            "Year": [2020, 2020, 2020, 2020],
            "population": [10, None, -1, 10],
        }
    )

    result = clean_indicator(source, "population")

    assert result[["Code", "Year"]].values.tolist() == [["AAA", 2020]]


def test_clean_rejects_conflicting_duplicate_keys():
    source = pd.DataFrame(
        {
            "Code": ["AAA", "AAA"],
            "Year": [2020, 2020],
            "population": [10, 11],
        }
    )

    with pytest.raises(ValueError, match="не уникален"):
        clean_indicator(source, "population")


def test_clean_excludes_owid_aggregates():
    source = pd.DataFrame(
        {
            "Code": ["AAA", "OWID_WRL", "OWID_USS"],
            "Year": [2020, 2020, 2020],
            "population": [10, 1000, 50],
        }
    )

    result = clean_indicator(source, "population")

    assert result["Code"].tolist() == ["AAA"]


def test_clean_excludes_zero_values():
    source = pd.DataFrame(
        {
            "Code": ["AAA", "BBB"],
            "Year": [2020, 2020],
            "population": [0, 5],
        }
    )

    result = clean_indicator(source, "population")

    assert result["Code"].tolist() == ["BBB"]
