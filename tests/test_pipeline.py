import pandas as pd

from day3_pipeline.pipeline import run_with_paths


def test_pipeline_writes_outputs(tmp_path):
    population_csv = tmp_path / "population.csv"
    gdp_csv = tmp_path / "gdp.csv"
    population_csv.write_text(
        "Code,Year,Population\nAAA,2020,100\nBBB,2020,200\n",
        encoding="utf-8",
    )
    gdp_csv.write_text(
        "Code,Year,GDP per capita\nAAA,2020,10\nBBB,2020,20\n",
        encoding="utf-8",
    )
    out = tmp_path / "out"

    run_with_paths(population_csv, gdp_csv, out)

    assert (out / "country_year.parquet").exists()
    assert (out / "gdp_per_capita_by_year.parquet").exists()
    assert (out / "gdp_per_capita.png").exists()
    result = pd.read_parquet(out / "country_year.parquet")
    assert len(result) == 2
