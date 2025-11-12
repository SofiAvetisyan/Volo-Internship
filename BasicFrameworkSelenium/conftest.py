import os
import logging
import pytest
from selenium import webdriver
from utils import config


@pytest.fixture(scope="function")
def logger(request):
   
    base_dir = str(request.config.rootpath)
    log_dir = os.path.join(base_dir, "logs")
    os.makedirs(log_dir, exist_ok=True)

    test_file = os.path.basename(request.node.fspath)
    log_filename = os.path.splitext(test_file)[0] + ".log"
    log_path = os.path.join(log_dir, log_filename)

    logger_name = f"logger_{test_file}"
    logger = logging.getLogger(logger_name)
    logger.setLevel(logging.INFO)

    if logger.hasHandlers():
        logger.handlers.clear()

    file_handler = logging.FileHandler(log_path, mode="a", encoding="utf-8")
    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    logger.info(f"=== Starting test file: {test_file} ===")

    yield logger

    logger.info(f"=== Finished test file: {test_file} ===")

    for handler in logger.handlers:
        handler.flush()
        handler.close()


@pytest.fixture(scope="function")
def driver(logger):
    """Initialize and quit WebDriver for each test function."""
    logger.info("Initializing Chrome WebDriver")
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(config.url)
    logger.info(f"Opened URL: {config.url}")

    yield driver

    logger.info("Quitting Chrome WebDriver")
    driver.quit()