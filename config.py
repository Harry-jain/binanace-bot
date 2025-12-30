import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv('BINANCE_TESTNET_API_KEY')
API_SECRET = os.getenv('BINANCE_TESTNET_API_SECRET')

TESTNET_BASE_URL = 'https://testnet.binancefuture.com'
