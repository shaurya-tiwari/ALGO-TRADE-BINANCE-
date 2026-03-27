"""
client.py
This module is responsible for connecting to the Binance Futures Testnet.
It encapsulates the connection logic so that the rest of our app doesn't
need to worry about how the connection is made.
"""
import os
from binance.client import Client
from binance.exceptions import BinanceAPIException
from dotenv import load_dotenv
from bot.logging_config import logger

# Load the environment variables from the .env file
load_dotenv()

def get_binance_client() -> Client:
    """
    Initializes and returns a Binance Python Client connected to the Futures Testnet.
    It reads the API keys from the environment variables safely.
    """
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_SECRET_KEY")

    if not api_key or not api_secret:
        logger.error("API keys missing! Please ensure BINANCE_API_KEY and BINANCE_SECRET_KEY are set in your .env file.")
        raise ValueError("Missing Binance API Keys in the environment.")

    logger.info("Connecting to Binance Futures Testnet...")
    
    try:
        # We explicitly set testnet=True to ensure we aren't using real money.
        # The python-binance library automatically handles the testnet URL routing for Futures 
        # when we use the futures endpoints.
        client = Client(api_key, api_secret, testnet=True)
        logger.info("Successfully connected to Binance Futures Testnet.")
        return client
        
    except BinanceAPIException as e:
        logger.error(f"Failed to connect to Binance API: {e.message}")
        raise e
    except Exception as e:
        logger.error(f"An unexpected error occurred during connection: {str(e)}")
        raise e
