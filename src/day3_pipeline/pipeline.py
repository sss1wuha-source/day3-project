import logging
from pathlib import Path

from day3_pipeline.cleaner import clean_indicator
from day3_pipeline.config import Settings
from day3_pipeline.loader import load_gdp, load_population
from day3_pipeline.merger import join_indicators, median_gdp_by_year
from day3_pipeline.report import write_report

logger = logging.getLogger(__name__)


def run(settings: Settings) -> None:
    run_with_paths(settings.population_csv, settings.gdp_csv, settings.output_dir)


def run_with_paths(population_csv: Path, gdp_csv: Path, output_dir: Path) -> None:
    logger.info("Загрузка: %s, %s", population_csv.name, gdp_csv.name)
    population = clean_indicator(load_population(population_csv), "population")
    gdp = clean_indicator(load_gdp(gdp_csv), "gdp_per_capita")
    matched = join_indicators(population, gdp)
    by_year = median_gdp_by_year(matched)
    write_report(matched, by_year, output_dir)
    logger.info("Результат записан в %s (строк: %d)", output_dir, len(matched))
