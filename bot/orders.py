"""
orders.py
This module contains the actual logic for placing orders on the market.
It takes validated inputs and tells the Binance client what to do.
"""
from binance.client import Client
from binance.exceptions import BinanceAPIException
from bot.logging_config import logger
from bot.telegram_notifier import send_telegram_alert

def place_order(client: Client, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    """
    Places an order on the Binance Futures Testnet (USDT-M).
    Handles both MARKET and LIMIT orders, logs the result, and dispatches a Telegram alert.
    """
    logger.info(f"Preparing to place a {side.upper()} {order_type.upper()} order for {quantity} of {symbol.upper()}.")
    if price:
         logger.info(f"Target limit price set to: {price}")

    try:
        # We prepare a dictionary (payload) with the order parameters.
        # 'futures_create_order' is the specific method required for Binance Futures Testnet requests.
        order_params = {
            'symbol': symbol.upper(),
            'side': side.upper(),
            'type': order_type.upper(),
            'quantity': quantity
        }

        # If it's a LIMIT order, we must also specify the price and TimeInForce 
        # (GTC = Good Till Canceled)
        if order_type.upper() == 'LIMIT':
            order_params['price'] = price
            order_params['timeInForce'] = 'GTC'
            
        logger.info(f"Sending request to Binance API with params: {order_params}")
        
        # Execute the order!
        response = client.futures_create_order(**order_params)
        
        # Determine average filled price
        avg_price = response.get('avgPrice')
        filled_price_display = avg_price if avg_price and float(avg_price) > 0 else "N/A (Not filled yet)"

        # -------------------------------------------------------------
        # ✅ 1. Terminal Output Logging
        # -------------------------------------------------------------
        logger.info("✅ SUCCESS: Order placed successfully!")
        logger.info("--------- Order Details ---------")
        logger.info(f"Order ID:      {response.get('orderId')}")
        logger.info(f"Status:        {response.get('status')}")
        logger.info(f"Symbol:        {response.get('symbol')}")
        logger.info(f"Executed Qty:  {response.get('executedQty')}")
        logger.info(f"Average Price: {filled_price_display}")
        logger.info("---------------------------------")


        # -------------------------------------------------------------
        # 📱 2. Telegram Alert Dispatch
        # -------------------------------------------------------------
        emoji = "🟢" if side.upper() == "BUY" else "🔴"
        order_msg = (
            f"<b>{emoji} TRADE EXECUTED ({side.upper()})</b>\n\n"
            f"<b>Symbol:</b> {symbol.upper()}\n"
            f"<b>Type:</b> {order_type.upper()}\n"
            f"<b>Status:</b> {response.get('status')}\n"
            f"<b>Quantity:</b> {quantity}\n"
        )
        # If limit order, show their target price
        if order_type.upper() == 'LIMIT' and price:
            order_msg += f"<b>Target Limit Price:</b> ${price:,.2f}\n"
            
        # Add the actual filled average price 
        order_msg += f"<b>Filled Avg Price:</b> {filled_price_display}\n"
        
        # Send it beautifully formatted!
        send_telegram_alert(order_msg)

        return response

    except BinanceAPIException as e:
        logger.error(f"❌ API ERROR: Binance rejected the order. Reason: {e.message}")
        # Re-raise the exception if the CLI processor needs to handle it
        raise e
    except Exception as e:
        logger.error(f"❌ UNEXPECTED ERROR: An issue occurred during order placement: {str(e)}")
        raise e
