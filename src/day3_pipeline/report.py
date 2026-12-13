from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def write_report(
    matched: pd.DataFrame,
    by_year: pd.DataFrame,
    output_dir: Path,
) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    matched.to_parquet(output_dir / "country_year.parquet", index=False)
    by_year.to_parquet(output_dir / "gdp_per_capita_by_year.parquet", index=False)

    ax = by_year.plot(
        x="Year",
        y="gdp_per_capita",
        legend=False,
        title="Медиана ВВП на душу населения",
    )
    ax.set_xlabel("Год")
    ax.set_ylabel("Международные доллары на человека")
    ax.figure.tight_layout()
    ax.figure.savefig(output_dir / "gdp_per_capita.png", dpi=150)
    plt.close(ax.figure)
