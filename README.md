# Binance Testnet Trading Bot

This is a Python-based trading bot for the Binance Futures Testnet, submitted as part of the job application.

## Files
- `main.py`: Entry point for the interactive CLI.
- `bot.py`: Core logic for API interaction (with some "creative" function names!).
- `config.py`: Configuration loader.
- `trading.log`: Log file containing execution details and API responses.
- `requirements.txt`: Python dependencies.

## Setup & Run

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Configuration**:
    - Rename `.env.example` to `.env`.
    - Add your Binance Testnet API Key and Secret.

3.  **Run**:
    ```bash
    python main.py
    ```

## Features
- Market & Limit Orders
- Stop-Limit Orders
- Balance Check

## Note
The logs from the successful test run are included in `trading.log`.
