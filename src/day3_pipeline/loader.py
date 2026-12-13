from pathlib import Path

import pandas as pd


def load_population(path: Path) -> pd.DataFrame:
    return pd.read_csv(
        path,
        usecols=["Code", "Year", "Population"],
        dtype={"Code": "string"},
    ).rename(columns={"Population": "population"})


def load_gdp(path: Path) -> pd.DataFrame:
    return pd.read_csv(
        path,
        usecols=["Code", "Year", "GDP per capita"],
        dtype={"Code": "string"},
    ).rename(columns={"GDP per capita": "gdp_per_capita"})
