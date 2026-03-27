"""
logging_config.py
This module sets up logging for the trading bot.
It creates a log file and also prints to the console, ensuring we can
track all API requests, responses, and errors effectively.
"""
import logging
import os
from datetime import datetime

def setup_logger():
    # Create logs directory if it doesn't exist
    log_dir = "logs"
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    # Generate a log file name based on the current date
    date_str = datetime.now().strftime("%Y-%m-%d")
    log_file = os.path.join(log_dir, f"trading_bot_{date_str}.log")

    # Set up the logger
    logger = logging.getLogger("TradingBot")
    logger.setLevel(logging.INFO)

    # Avoid adding multiple handlers if the logger is already set up
    if not logger.handlers:
        # File handler (writes logs to a file)
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(file_formatter)

        # Stream handler (prints logs to the console)
        console_handler = logging.StreamHandler()
        console_formatter = logging.Formatter('%(levelname)s: %(message)s')
        console_handler.setFormatter(console_formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger

# Create a global logger instance that other modules can import and use
logger = setup_logger()
