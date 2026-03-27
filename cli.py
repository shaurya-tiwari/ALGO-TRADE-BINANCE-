"""
cli.py
This is the Command-Line Interface (CLI) entry point for the user.
It parses commands typed in the terminal, validates them, and triggers the bot logic.
"""
import argparse
import sys
from bot.logging_config import logger
from bot.validators import validate_input
from bot.client import get_binance_client
from bot.orders import place_order

def main():
    """
    The main execution function. It takes terminal arguments and translates them into an action.
    """
    # 1. Set up the Argument Parser (this defines what commands the user can type)
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot (Internship Assessment)",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )

    # 2. Add all the required arguments based on the assignment prompt
    parser.add_argument("--symbol", type=str, required=True, help="Trading pair symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", type=str, required=True, choices=['BUY', 'build', 'SELL', 'sell', 'Buy', 'Sell'], help="Order side: BUY or SELL")
    parser.add_argument("--type", type=str, required=True, choices=['MARKET', 'market', 'LIMIT', 'limit'], dest="order_type", help="Order type: MARKET or LIMIT")
    parser.add_argument("--quantity", type=float, required=True, help="Amount of the asset to trade")
    parser.add_argument("--price", type=float, help="Target price (Required ONLY if type is LIMIT)")

    # 3. Read the arguments typed by the user
    args = parser.parse_args()

    # Convert inputs to uppercase for consistency
    symbol = args.symbol.upper()
    side = args.side.upper()
    order_type = args.order_type.upper()
    quantity = args.quantity
    price = args.price

    logger.info("=== Application Started ===")
    logger.info("Received user request from CLI.")

    # 4. Validate the user input using our security guard (validator)
    is_valid = validate_input(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=price
    )

    # If the input is invalid, stop the program gracefully
    if not is_valid:
        logger.warning("Application stopped due to validation failure.")
        sys.exit(1)

    # 5. Connect to Binance and Place the Order
    try:
        client = get_binance_client()
        logger.info(f"Processing order: {side} {order_type} for {quantity} {symbol}")
        
        # Actually place the order on the market
        place_order(
            client=client, 
            symbol=symbol, 
            side=side, 
            order_type=order_type, 
            quantity=quantity, 
            price=price
        )
        
    except Exception as e:
        # All detailed errors are already logged in their specific modules.
        # This is the final catch to ensure the program exits cleanly.
        logger.critical("Application aborted due to a critical error.")
        sys.exit(1)
        
    logger.info("=== Application Finished ===")

if __name__ == "__main__":
    # This runs the main function when the script is executed directly
    main()
