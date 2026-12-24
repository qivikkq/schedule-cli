"""Настройка логирования приложения."""

import logging
from pathlib import Path


def setup_logging(log_file: Path, verbose: bool = False):
    """Настраивает вывод логов в консоль и файл."""
    logger = logging.getLogger("schedulecli")
    logger.setLevel(logging.DEBUG)
    logger.propagate = False

    log_file.parent.mkdir(parents=True, exist_ok=True)

    formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    console_handler = logging.StreamHandler()
    console_handler.setLevel(
        logging.DEBUG if verbose else logging.INFO
    )
    console_handler.setFormatter(formatter)

    file_handler = logging.FileHandler(
        log_file, mode="a", encoding="utf-8"
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger

