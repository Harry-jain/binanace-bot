import binance
print(dir(binance))
try:
    from binance.error import ClientError
    print("binance.error.ClientError found")
except ImportError:
    print("binance.error not found")

try:
    from binance.exceptions import BinanceAPIException
    print("binance.exceptions.BinanceAPIException found")
except ImportError:
    print("binance.exceptions not found")
