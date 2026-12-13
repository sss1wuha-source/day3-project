import pandas as pd


def clean_indicator(df: pd.DataFrame, value_column: str) -> pd.DataFrame:
    """Очищает показатель: убирает пропуски, отрицательные значения и дубли.

    Точные повторы строк удаляются. Если для одного ключа Code + Year
    остаются разные значения, выбрасывается ValueError до объединения.
    """
    result = df.dropna(subset=["Code", "Year", value_column])
    result = result[result[value_column] >= 0]
    result = result.drop_duplicates()
    if result.duplicated(subset=["Code", "Year"]).any():
        raise ValueError("Ключ Code + Year не уникален")
    return result.reset_index(drop=True)
