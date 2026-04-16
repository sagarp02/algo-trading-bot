import yfinance as yf
import pandas as pd
from pathlib import Path


def download_stock_data(symbol="AAPL", period="2y", interval="1d"):
    data = yf.download(symbol, period=period, interval=interval)

    if data.empty:
        print(f"No data found for {symbol}")
        return

    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)

    data = data[["Open", "High", "Low", "Close", "Volume"]].dropna()

    output_folder = Path("data")
    output_folder.mkdir(exist_ok=True)

    file_path = output_folder / f"{symbol}.csv"
    data.to_csv(file_path)

    print(f"Data saved successfully: {file_path}")
    print(data.head())


if __name__ == "__main__":
    stock_name = input("Enter stock symbol (example: AAPL, TSLA, MSFT): ").upper()
    download_stock_data(stock_name)
