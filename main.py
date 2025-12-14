from dotenv import load_dotenv
import os
from bot.basic_bot import BasicBot
from bot.validator import validate_order

load_dotenv()

bot = BasicBot(
    os.getenv("BINANCE_API_KEY"),
    os.getenv("BINANCE_API_SECRET")
)

print("=== Binance Futures Testnet Bot ===")
symbol = input("Symbol (e.g. BTCUSDT): ").upper()
side = input("Side (BUY/SELL): ").upper()
order_type = input("Order Type (MARKET/LIMIT/STOP): ").upper()
quantity = float(input("Quantity: "))

price = None
stop_price = None

if order_type == "LIMIT":
    price = float(input("Price: "))
elif order_type == "STOP":
    price = float(input("Limit Price: "))
    stop_price = float(input("Stop Price: "))

validate_order(symbol, side, order_type, quantity, price)

if order_type == "MARKET":
    result = bot.place_market_order(symbol, side, quantity)
elif order_type == "LIMIT":
    result = bot.place_limit_order(symbol, side, quantity, price)
elif order_type == "STOP":
    result = bot.place_stop_limit(symbol, side, quantity, price, stop_price)

print("Order Response:")
print(result)
