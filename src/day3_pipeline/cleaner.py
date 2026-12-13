import pandas as pd


def clean_indicator(df: pd.DataFrame, value_column: str) -> pd.DataFrame:
    """Очищает показатель: убирает пропуски, агрегаты, отрицательные значения и дубли.

    Строки без Code и с кодами OWID_* (регионы, мир, исторические государства)
    исключаются. Точные повторы строк удаляются. Если для одного ключа
    Code + Year остаются разные значения, выбрасывается ValueError до объединения.
    """
    result = df.dropna(subset=["Code", "Year", value_column])
    result = result[~result["Code"].astype("string").str.startswith("OWID_")]
    result = result[result[value_column] >= 0]
    result = result.drop_duplicates()
    if result.duplicated(subset=["Code", "Year"]).any():
        raise ValueError("Ключ Code + Year не уникален")
    return result.reset_index(drop=True)
