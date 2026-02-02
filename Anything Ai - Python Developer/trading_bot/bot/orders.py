from binance.exceptions import BinanceAPIException, BinanceRequestException
from bot.logging_config import logger

def place_order(client, symbol, side, order_type, quantity, price=None):
    params = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
    }

    if order_type == "LIMIT":
        params["price"] = price
        params["timeInForce"] = "GTC"

    logger.info(f"SENDING ORDER: {params}")

    try:
        response = client.futures_create_order(**params)
        logger.info(f"RESPONSE: {response}")
        return response

    except BinanceAPIException as e:
        logger.error(f"API ERROR: {e.message}")
        raise

    except BinanceRequestException as e:
        logger.error(f"NETWORK ERROR: {str(e)}")
        raise
