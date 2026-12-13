import logging

import pandas as pd

logger = logging.getLogger(__name__)


def clean_indicator(df: pd.DataFrame, value_column: str) -> pd.DataFrame:
    """Очищает показатель по явным правилам.

    Исключаются: пропуски в Code, Year или показателе, агрегаты OWID_*,
    нулевые и отрицательные значения, точные дубли. Конфликтующий ключ
    Code + Year останавливает обработку.
    """
    keys = ["Code", "Year"]
    before = len(df)
    result = df.dropna(subset=keys + [value_column]).copy()
    result = result.loc[~result["Code"].astype("string").str.startswith("OWID_")]
    result = result.loc[result[value_column] > 0]
    result = result.drop_duplicates()
    conflicts = result.duplicated(keys, keep=False)
    if conflicts.any():
        examples = result.loc[conflicts, keys].head(5).to_dict("records")
        raise ValueError(f"Ключ Code + Year не уникален: {examples}")
    logger.info(
        "Очистка %s: %d -> %d строк; исключено %d",
        value_column,
        before,
        len(result),
        before - len(result),
    )
    return result
