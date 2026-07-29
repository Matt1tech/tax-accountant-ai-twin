import logging
import sys

from tax_accountant_ai.core.config import settings


def configure_logging() -> None:
    """Configure the application's logging."""

    logging.basicConfig(
        level=settings.log_level,
        format=(
            "%(asctime)s | %(levelname)-8s | "
            "%(name)s | %(message)s"
        ),
        handlers=[
            logging.StreamHandler(sys.stdout),
        ],
        force=True,
    )


def get_logger(name: str) -> logging.Logger:
    """Return a configured logger."""

    return logging.getLogger(name)