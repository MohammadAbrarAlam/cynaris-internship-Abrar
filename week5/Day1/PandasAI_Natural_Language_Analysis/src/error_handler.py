import logging
from pathlib import Path

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

ERROR_LOG_FILE = LOG_DIR / "application_errors.log"

# Configure project logger
logger = logging.getLogger("PandasAI_Project")
logger.setLevel(logging.INFO)
logger.propagate = False

if not logger.handlers:
    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")

    file_handler = logging.FileHandler(ERROR_LOG_FILE, encoding="utf-8")
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)


def log_info(message):
    """Record general information."""
    logger.info(message)


def log_warning(message):
    """Record warning messages."""
    logger.warning(message)


def log_error(message):
    """Record error messages."""
    logger.error(message)


def log_exception(message):
    """Record an error with its traceback. Call inside an except block."""
    logger.exception(message)


def handle_error(error, context="Application"):
    """Log an exception and return its description."""
    error_details = f"{context} failed: {type(error).__name__}: {error}"

    traceback_info = (
        (type(error), error, error.__traceback__) if error.__traceback__ else False
    )

    logger.error(error_details, exc_info=traceback_info)
    return error_details


def log_query_failure(question, error):
    """Log failed PandasAI natural-language queries."""
    traceback_info = (
        (type(error), error, error.__traceback__) if error.__traceback__ else False
    )

    logger.error(
        "PandasAI query failed | Question: %s | Error: %s",
        question,
        error,
        exc_info=traceback_info,
    )


def log_execution_success(message):
    """Record successful execution."""
    logger.info("SUCCESS: %s", message)


def get_error_log_path():
    """Return the error log file location."""
    return ERROR_LOG_FILE


if __name__ == "__main__":
    print("Testing PandasAI error handler...")

    log_info("Application started.")
    log_warning("This is a sample warning.")

    try:
        result = 10 / 0
    except ZeroDivisionError as error:
        handle_error(error, "Sample division test")

    log_execution_success("Error handler test completed.")

    print("\nError handler testing completed.")
    print(f"Log file: {get_error_log_path()}")
