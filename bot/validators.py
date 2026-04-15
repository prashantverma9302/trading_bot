def validate_symbol(symbol):
    # Simple validation: should be uppercase, like BTCUSDT
    if not symbol.isupper() or not symbol.endswith('USDT'):
        raise ValueError("Symbol must be uppercase and end with USDT")

def validate_side(side):
    if side not in ['BUY', 'SELL']:
        raise ValueError("Side must be BUY or SELL")

def validate_order_type(order_type):
    if order_type not in ['MARKET', 'LIMIT', 'STOP_LIMIT']:
        raise ValueError("Order type must be MARKET, LIMIT, or STOP_LIMIT")

def validate_quantity(quantity):
    try:
        qty = float(quantity)
        if qty <= 0:
            raise ValueError
    except ValueError:
        raise ValueError("Quantity must be a positive number")

def validate_price(price, order_type, stop_price=None):
    if order_type in ['LIMIT', 'STOP_LIMIT']:
        if price is None:
            raise ValueError("Price is required for LIMIT and STOP_LIMIT orders")
        try:
            p = float(price)
            if p <= 0:
                raise ValueError
        except ValueError:
            raise ValueError("Price must be a positive number")
    elif order_type == 'MARKET' and price is not None:
        raise ValueError("Price should not be provided for MARKET orders")

    if order_type == 'STOP_LIMIT':
        if stop_price is None:
            raise ValueError("Stop price is required for STOP_LIMIT orders")
        try:
            sp = float(stop_price)
            if sp <= 0:
                raise ValueError
        except ValueError:
            raise ValueError("Stop price must be a positive number")