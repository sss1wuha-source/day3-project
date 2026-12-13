import logging

import pandas as pd

logger = logging.getLogger(__name__)

KEYS = ["Code", "Year"]


def join_indicators(population: pd.DataFrame, gdp: pd.DataFrame) -> pd.DataFrame:
    """Соединяет очищенные наборы по Code + Year и возвращает совпавшие строки."""
    assert population[KEYS].notna().all().all()
    assert gdp[KEYS].notna().all().all()
    assert not population.duplicated(KEYS).any()
    assert not gdp.duplicated(KEYS).any()

    joined = population.merge(
        gdp,
        on=KEYS,
        how="outer",
        validate="one_to_one",
        indicator=True,
    )
    coverage = joined["_merge"].value_counts()
    logger.info("Покрытие merge: %s", coverage.to_dict())

    matched = joined.loc[joined["_merge"] == "both"].drop(columns="_merge")
    if matched.empty:
        raise ValueError("Нет совпадающих Code + Year")
    return matched


def median_gdp_by_year(matched: pd.DataFrame) -> pd.DataFrame:
    """Невзвешенная медиана ВВП на душу населения по годам."""
    return matched.groupby("Year", as_index=False)["gdp_per_capita"].median()
