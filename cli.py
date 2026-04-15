#!/usr/bin/env python3
import argparse
import sys
from bot.logging_config import setup_logging
from bot.client import BinanceClient
from bot.orders import place_order
from bot.validators import validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price


def prompt_choice(prompt, options):
    while True:
        print(f"\n{prompt}")
        for idx, option in enumerate(options, start=1):
            print(f"  {idx}. {option}")
        choice = input("Select an option: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            return options[int(choice) - 1]
        print("Invalid selection. Please choose a number from the list.")


def prompt_input(prompt, validator=None):
    while True:
        value = input(f"{prompt}: ").strip()
        if not value:
            print("Input cannot be empty.")
            continue
        if validator:
            try:
                validator(value)
                return value
            except ValueError as e:
                print(f"{e}")
        else:
            return value


def validate_positive_number(value, label):
    try:
        number = float(value)
        if number <= 0:
            raise ValueError
    except ValueError:
        raise ValueError(f"{label} must be a positive number")


def interactive_flow():
    symbol = prompt_input("Enter symbol (e.g. BTCUSDT)", validate_symbol)
    side = prompt_choice("Choose order side", ['BUY', 'SELL'])
    order_type = prompt_choice("Choose order type", ['MARKET', 'LIMIT', 'STOP_LIMIT'])
    quantity = prompt_input("Enter quantity", validate_quantity)
    price = None
    stop_price = None

    if order_type in ['LIMIT', 'STOP_LIMIT']:
        price = prompt_input("Enter limit price", lambda value: validate_positive_number(value, "Price"))

    if order_type == 'STOP_LIMIT':
        stop_price = prompt_input("Enter stop price", lambda value: validate_positive_number(value, "Stop price"))

    return symbol, side, order_type, quantity, price, stop_price


def main():
    setup_logging()
    parser = argparse.ArgumentParser(description='Binance Futures Testnet Trading Bot')
    parser.add_argument('--interactive', action='store_true', help='Run in interactive prompt mode')
    parser.add_argument('symbol', nargs='?', help='Trading symbol, e.g., BTCUSDT')
    parser.add_argument('side', nargs='?', choices=['BUY', 'SELL'], help='Order side')
    parser.add_argument('order_type', nargs='?', choices=['MARKET', 'LIMIT', 'STOP_LIMIT'], help='Order type')
    parser.add_argument('quantity', nargs='?', help='Order quantity')
    parser.add_argument('--price', help='Order price (required for LIMIT and STOP_LIMIT orders)')
    parser.add_argument('--stop-price', help='Stop price (required for STOP_LIMIT orders)')

    args = parser.parse_args()

    if args.interactive or not (args.symbol and args.side and args.order_type and args.quantity):
        args.symbol, args.side, args.order_type, args.quantity, args.price, args.stop_price = interactive_flow()

    try:
        # Validate inputs
        validate_symbol(args.symbol)
        validate_side(args.side)
        validate_order_type(args.order_type)
        validate_quantity(args.quantity)
        validate_price(args.price, args.order_type, args.stop_price)

        # Initialize client
        binance_client = BinanceClient()
        client = binance_client.get_client()

        # Place order
        order = place_order(client, args.symbol, args.side, args.order_type, args.quantity, args.price, args.stop_price)

        # Print output
        print("Order Request Summary:")
        print(f"Symbol: {args.symbol}")
        print(f"Side: {args.side}")
        print(f"Type: {args.order_type}")
        print(f"Quantity: {args.quantity}")
        if args.price:
            print(f"Price: {args.price}")
        if args.stop_price:
            print(f"Stop Price: {args.stop_price}")
        print("\nOrder Response Details:")
        print(f"Order ID: {order['orderId']}")
        print(f"Status: {order['status']}")
        print(f"Executed Quantity: {order.get('executedQty', 'N/A')}")
        print(f"Average Price: {order.get('avgPrice', 'N/A')}")
        print("\nSuccess: Order placed successfully!")

    except ValueError as e:
        print(f"Validation Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()