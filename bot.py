import logging
from binance.client import Client
from binance.exceptions import BinanceAPIException as ClientError
from rich.logging import RichHandler
from rich.console import Console
import config


logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    datefmt="[%X]",
    handlers=[
        RichHandler(rich_tracebacks=True),
        logging.FileHandler("trading.log")
    ]
)

logger = logging.getLogger("rich")

class BasicBot:
    def __init__(self, api_key, api_secret, testnet=True):
        """
        Initialize the Binance Client.
        :param api_key: Your Binance API Key
        :param api_secret: Your Binance API Secret
        :param testnet: Boolean, True to use Testnet
        """
        if not api_key or not api_secret:
            logger.error("API credentials missing! Please check your .env file.")
            raise ValueError("API credentials missing")
        
        try:
            self.client = Client(api_key, api_secret, testnet=testnet)
            logger.info("Successfully connected to Binance Client (Testnet: %s)", testnet)
            # Ping to verify connection
            self.client.ping()
            logger.info("Connection test: Ping successful.")
        except Exception as e:
            logger.error("Failed to initialize Binance Client: %s", e)
            raise

    def get_stuff(self):
        """Fetch and log account information."""
        try:
            info = self.client.futures_account()
            return info
        except ClientError as e:
            logger.error("Error fetching account info: %s", e)
            return None

    def count_beans(self, asset='USDT'):
        """Get the available balance for a specific asset."""
        try:
            info = self.client.futures_account_balance()
            for balance in info:
                if balance['asset'] == asset:
                    return float(balance['balance']), float(balance['availableBalance'])
            return 0.0, 0.0
        except ClientError as e:
            logger.error("Error fetching balance: %s", e)
            return 0.0, 0.0

    def smash_market_button(self, symbol, side, quantity):
        """
        Place a Market Order.
        :param symbol: Trading pair, e.g., 'BTCUSDT'
        :param side: 'BUY' or 'SELL'
        :param quantity: Amount to trade
        """
        try:
            logger.info(f"Attempting to place MARKET {side} order for {quantity} {symbol}...")
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side.upper(),
                type='MARKET',
                quantity=quantity
            )
            logger.info(f"Order placed successfully: ID {order['orderId']}")
            return order
        except ClientError as e:
            logger.error(f"Failed to place market order: {e}")
            return None

    def wait_for_price(self, symbol, side, quantity, price):
        """
        Place a Limit Order.
        :param symbol: Trading pair, e.g., 'BTCUSDT'
        :param side: 'BUY' or 'SELL'
        :param quantity: Amount to trade
        :param price: Limit price
        """
        try:
            logger.info(f"Attempting to place LIMIT {side} order for {quantity} {symbol} at {price}...")
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side.upper(),
                type='LIMIT',
                timeInForce='GTC',  # Good Till Cancelled
                quantity=quantity,
                price=price
            )
            logger.info(f"Order placed successfully: ID {order['orderId']}")
            return order
        except ClientError as e:
            logger.error(f"Failed to place limit order: {e}")
            return None

    def do_fancy_order(self, symbol, side, quantity, price, stop_price):
        """
        Place a Stop-Limit Order.
        :param symbol: Trading pair
        :param side: 'BUY' or 'SELL'
        :param quantity: Amount
        :param price: Limit price
        :param stop_price: Stop Limit price
        """
        try:
            logger.info(f"Attempting to place STOP-LIMIT {side} order for {quantity} {symbol} at {price} (Stop: {stop_price})...")
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side.upper(),
                type='STOP',
                timeInForce='GTC',
                quantity=quantity,
                price=price,
                stopPrice=stop_price
            )
            logger.info(f"Order placed successfully: ID {order['orderId']}")
            return order
        except ClientError as e:
            logger.error(f"Failed to place stop-limit order: {e}")
            return None
