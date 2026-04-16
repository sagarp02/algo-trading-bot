# Algorithmic Trading Bot

A small Python project for downloading historical stock data and backtesting a moving average crossover strategy.

## Features
- Downloads stock data using yfinance
- Uses SMA crossover strategy
- Includes stop loss and take profit
- Saves backtest results to CSV
- Supports testing multiple stocks

## Tech Stack
- Python
- pandas
- yfinance
- backtesting.py
- matplotlib

How to Run

1. Create virtual environment
python -m venv venv

2. Activate environment
venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Download data
python src/download_data.py

5. Run backtest
python src/main.py