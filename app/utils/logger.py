import logging

from app.configs.settings import get_settings


def get_logger(name: str) -> logging.Logger:
    """Return a consistently configured logger for an application module."""
    settings = get_settings()
    log_level = getattr(logging, settings.log_level.upper(), logging.INFO)

    # Configure the standard library logger only when the application has not
    # already configured logging (for example, when running under Uvicorn).
    if not logging.getLogger().handlers:
        logging.basicConfig(
            level=log_level,
            format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        )

    logger = logging.getLogger(name)
    logger.setLevel(log_level)
    return logger
