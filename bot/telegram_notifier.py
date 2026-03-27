"""
telegram_notifier.py
This module handles pushing real-time notifications to a Telegram chat.
It allows the user to monitor what the bot is buying/selling and at what price,
without needing to be constantly checking the terminal.
"""
import os
import requests
from dotenv import load_dotenv
from bot.logging_config import logger

load_dotenv()

def send_telegram_alert(message: str) -> None:
    """
    Sends an HTML-formatted message to the configured Telegram chat.
    If the Telegram credentials are not set in the .env file, it silently skips.
    """
    bot_token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")

    if not bot_token or not chat_id:
        logger.debug("Telegram credentials not found in .env. Skipping Telegram alert.")
        return

    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "HTML"
    }

    try:
        response = requests.post(url, json=payload, timeout=10)
        if response.status_code == 200:
            logger.info("📱 Successfully dispatched Telegram notification.")
        else:
            logger.warning(f"Failed to send Telegram message. Response: {response.text}")
    except requests.exceptions.RequestException as e:
        logger.warning(f"Error connecting to Telegram API: {e}")
