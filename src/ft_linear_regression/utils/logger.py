import logging
import colorlog

def setup_logging():
    colors = {
        'DEBUG': 'cyan',
        'INFO': 'green',
        'WARNING': 'yellow',
        'ERROR': 'red',
        'CRITICAL': 'red,bg_white',
    }

    # Create color formatter - only color the level name
    formatter = colorlog.ColoredFormatter(
        fmt='[%(asctime)s] [%(log_color)s%(levelname)s%(reset)s] [%(name)s] - %(message)s',
        datefmt='%b.%d %H:%M:%S',
        log_colors=colors
    )

    # Setup root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)

    # Remove existing handlers
    if root_logger.handlers:
        root_logger.handlers.clear()

    # Setup console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    root_logger.addHandler(console_handler)

    # Get logger for this module
    return logging.getLogger(__name__)
