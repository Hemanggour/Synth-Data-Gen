import logging
from logging.handlers import RotatingFileHandler

from app.core.config import settings


class ColoredFormatter(logging.Formatter):
    def format(self, record):
        level_color = settings.COLORS.get(record.levelname, "")
        message = super().format(record)
        return f"{level_color}{message}{settings.COLOR_RESET}"


def setup_logger(name: str) -> logging.Logger:
    """
    Creates a logger that outputs to both console and rotating file.
    Import this function and call `setup_logger(__name__)`.
    """

    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    logger.propagate = False  # Avoid duplicate logs

    if not logger.handlers:
        # File Handler (Rotating)
        file_handler = RotatingFileHandler(
            settings.LOG_FILE,
            maxBytes=5 * 1024 * 1024,  # 5 MB per file
            backupCount=3              # Keep last 3 logs
        )
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(logging.Formatter(settings.LOG_FORMAT))

        # Console Handler (Colored)
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.DEBUG)
        console_handler.setFormatter(ColoredFormatter(settings.LOG_FORMAT))

        # Add Handlers
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger
