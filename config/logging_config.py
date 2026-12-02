"""
logging_config.py
"""

import logging

from logging.handlers import RotatingFileHandler

from .paths import LOG_DIR #.paths imports the current package, it imports LOG_DIR from the paths module in the same package (config)

LOG_FILE = LOG_DIR / "rag.log"


def setup_logging():

    logger = logging.getLogger()

    if logger.handlers:
        return

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    handler = RotatingFileHandler(
        LOG_FILE,
        maxBytes=10_000_000,
        backupCount=5
    )

    handler.setFormatter(formatter)

    logger.addHandler(handler)

    console = logging.StreamHandler()

    console.setFormatter(formatter)

    logger.addHandler(console)