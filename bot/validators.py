"""
validators.py
This module acts as a security guard for the user input.
It checks if the CLI arguments provided by the user are valid before
sending them to the Binance API. This prevents unnecessary API errors.
"""
from bot.logging_config import logger

def validate_input(symbol: str, side: str, order_type: str, quantity: float, price: float = None) -> bool:
    """
    Validates all the user inputs required to place an order.
    Returns True if everything is valid, otherwise logs an error and returns False.
    """
    try:
        # Check if the side is either BUY or SELL. We make it uppercase just in case.
        if side.upper() not in ["BUY", "SELL"]:
            logger.error("Invalid input: Side must be either 'BUY' or 'SELL'.")
            return False
            
        # Check if the order type is either MARKET or LIMIT.
        if order_type.upper() not in ["MARKET", "LIMIT"]:
            logger.error("Invalid input: Order type must be either 'MARKET' or 'LIMIT'.")
            return False
            
        # Quantity must be a positive number
        if quantity <= 0:
            logger.error("Invalid input: Quantity must be greater than zero.")
            return False
            
        # If the user chose a LIMIT order, they MUST provide a valid price
        if order_type.upper() == "LIMIT":
            if price is None or price <= 0:
                logger.error("Invalid input: A positive price is required for a LIMIT order.")
                return False
                
        # If everything looks good, return True!
        return True
        
    except Exception as e:
        logger.error(f"Validation Exception: {e}")
        return False
