import logging
from binance.exceptions import BinanceAPIException, BinanceRequestException

logger = logging.getLogger(__name__)

def place_order(client, symbol, side, order_type, quantity, price=None, stop_price=None):
    try:
        logger.info(f"Placing {order_type} {side} order for {quantity} {symbol}")
        if order_type == 'MARKET':
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type='MARKET',
                quantity=quantity
            )
        elif order_type == 'LIMIT':
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type='LIMIT',
                quantity=quantity,
                price=price,
                timeInForce='GTC'
            )
        elif order_type == 'STOP_LIMIT':
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type='STOP',
                quantity=quantity,
                price=price,
                stopPrice=stop_price,
                timeInForce='GTC'
            )
        logger.info(f"Order placed successfully: {order}")
        return order
    except BinanceAPIException as e:
        logger.error(f"Binance API error: {e}")
        raise
    except BinanceRequestException as e:
        logger.error(f"Binance request error: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        raise