import logging

from day3_pipeline.config import Settings

logger = logging.getLogger(__name__)


def run(settings: Settings) -> None:
    logger.info("Конвейер запущен, выходная папка: %s", settings.output_dir)
