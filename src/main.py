import pandas as pd
from backtesting import Backtest
from strategy import SmaCrossStrategy
from pathlib import Path


def run_backtest():
    stock_name = input(
        "Enter stock CSV name without .csv (example: AAPL, TSLA, MSFT): "
    ).upper()
    file_path = f"data/{stock_name}.csv"

    df = pd.read_csv(file_path, index_col=0, parse_dates=True)

    bt = Backtest(
        df, SmaCrossStrategy, cash=100000, commission=0.002, exclusive_orders=True
    )

    stats = bt.run()
    print(stats)

    results_folder = Path("data")
    results_folder.mkdir(exist_ok=True)

    results_file = results_folder / f"{stock_name}_backtest_results.csv"
    pd.DataFrame([stats]).to_csv(results_file, index=False)

    print(f"\nBacktest result saved to: {results_file}")

    bt.plot()


if __name__ == "__main__":
    run_backtest()
