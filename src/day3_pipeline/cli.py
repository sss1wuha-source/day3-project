import logging

from day3_pipeline.config import load_settings
from day3_pipeline.errors import AppError
from day3_pipeline.pipeline import run


def main() -> int:
    logger = logging.getLogger(__name__)
    try:
        settings = load_settings()
        logging.basicConfig(
            level=settings.log_level,
            format="%(asctime)s %(levelname)s %(name)s: %(message)s",
        )
        run(settings)
    except AppError:
        logger.exception("Обработка данных завершилась ошибкой")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
