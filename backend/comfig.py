import os
from pathlib import Path
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).parent.parent
load_dotenv(ROOT_DIR / '.env')

# Security Configuration
SECRET_KEY = os.environ.get('SECRET_KEY', 'your-secret-key-change-in-production-12345')
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7  # 7 days

# Database Configuration
MONGO_URL = os.environ['MONGO_URL']
DB_NAME = os.environ['DB_NAME']

# Exchange Configuration
EXCHANGES = [
    "Binance",
    "Coinbase",
    "Kraken",
    "Huobi",
    "Bitfinex",
    "Bitstamp"
]

TRADING_PAIRS = [
    "BTC/USDT",
    "ETH/USDT",
    "BNB/USDT",
    "SOL/USDT",
    "XRP/USDT",
    "ADA/USDT",
    "DOGE/USDT"
]

# System Configuration
PRICE_UPDATE_INTERVAL = 3  # seconds
MAX_OPPORTUNITIES = 15
MIN_PROFITABLE_SPREAD = 0.1  # percentage
MIN_VOLUME_THRESHOLD = 100

# Risk Assessment Thresholds
CONFIDENCE_THRESHOLDS = {
    "High": {"spread": 0.5, "volume": 5000},
    "Medium": {"spread": 0.3, "volume": 1000},
    "Low": {"spread": 0.1, "volume": 100}
}