# Simplified Trading Bot for Binance Futures Testnet

This is a Python application that places MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

## Setup

1. Register and activate a Binance Futures Testnet account at https://testnet.binancefuture.com
2. Generate API credentials (API Key and Secret).
3. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
4. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
5. Create a `.env` file in the root directory with:
   ```
   BINANCE_API_KEY=your_api_key_here
   BINANCE_API_SECRET=your_api_secret_here
   ```

## How to Run

Activate the virtual environment and use the CLI to place orders:

### Interactive Mode
```
source venv/bin/activate
python cli.py --interactive
```
This launches menu-style prompts for symbol, side, order type, quantity, price, and stop price.

### MARKET Order
```
source venv/bin/activate
python cli.py BTCUSDT BUY MARKET 0.001
```

### LIMIT Order
```
source venv/bin/activate
python cli.py BTCUSDT SELL LIMIT 0.001 --price 50000
```

### STOP_LIMIT Order (experimental)
```
source venv/bin/activate
python cli.py BTCUSDT BUY STOP_LIMIT 0.001 --price 70000 --stop-price 69000
```

> Note: `STOP_LIMIT` is implemented in the CLI, but Binance Futures standard order endpoint may reject it on testnet. The endpoint often requires the Algo Order API for stop/stop-limit order placement.

Arguments:
- symbol: Trading symbol (e.g., BTCUSDT)
- side: BUY or SELL
- order_type: MARKET, LIMIT, or STOP_LIMIT
- quantity: Order quantity
- --price: Required for LIMIT and STOP_LIMIT orders
- --stop-price: Required for STOP_LIMIT orders

## Assumptions

- API credentials are stored in a `.env` file.
- The application uses Binance Futures Testnet.
- Quantity and price are provided as strings to handle precision.
- For LIMIT and STOP_LIMIT orders, timeInForce is set to GTC.
- STOP_LIMIT is included as an experimental option, but Binance Futures standard order endpoint may reject it with a testnet API endpoint limitation.

## Log Files

Logs are written to `trading_bot.log` in the root directory, including API requests, responses, and errors.

Example logs are included from running a MARKET order (successful) and a LIMIT order (failed due to price validation).