import logging
import os


def get_logger(name):

    log_folder = "reports/logs"
    os.makedirs(log_folder, exist_ok=True)

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not logger.handlers:

        file_handler = logging.FileHandler(
            f"{log_folder}/test.log"
        )

        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )

        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger


def log_based_on_input(sentence, log_type="info"):

    logger = get_logger(__name__)

    if log_type.lower() == "error":
        logger.error(sentence)

    elif log_type.lower() == "warning":
        logger.warning(sentence)

    else:
        logger.info(sentence)