import pandas as pd
import pytest

from day3_pipeline.merger import join_indicators, median_gdp_by_year


def test_join_keeps_only_matching_keys_and_computes_median():
    population = pd.DataFrame(
        {
            "Code": ["AAA", "BBB", "CCC"],
            "Year": [2020, 2020, 2020],
            "population": [10, 20, 30],
        }
    )
    gdp = pd.DataFrame(
        {
            "Code": ["AAA", "BBB", "DDD"],
            "Year": [2020, 2020, 2020],
            "gdp_per_capita": [100.0, 300.0, 999.0],
        }
    )

    matched = join_indicators(population, gdp)
    by_year = median_gdp_by_year(matched)

    assert matched["Code"].tolist() == ["AAA", "BBB"]
    assert by_year["gdp_per_capita"].tolist() == [200.0]


def test_join_fails_without_matching_keys():
    population = pd.DataFrame({"Code": ["AAA"], "Year": [2020], "population": [10]})
    gdp = pd.DataFrame({"Code": ["BBB"], "Year": [2020], "gdp_per_capita": [5.0]})

    with pytest.raises(ValueError, match="Нет совпадающих"):
        join_indicators(population, gdp)
