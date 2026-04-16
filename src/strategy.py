import pandas as pd
from backtesting import Strategy
from backtesting.lib import crossover


def sma(values, n):
    return pd.Series(values).rolling(n).mean()


class SmaCrossStrategy(Strategy):
    short_window = 5
    long_window = 15
    stop_loss_pct = 0.02  # 2% stop loss
    take_profit_pct = 0.04  # 4% take profit

    def init(self):
        close = self.data.Close
        self.sma_short = self.I(sma, close, self.short_window)
        self.sma_long = self.I(sma, close, self.long_window)

    def next(self):
        if not self.position:
            if crossover(self.sma_short, self.sma_long):
                price = self.data.Close[-1]
                sl = price * (1 - self.stop_loss_pct)
                tp = price * (1 + self.take_profit_pct)
                self.buy(sl=sl, tp=tp)

        elif crossover(self.sma_long, self.sma_short):
            self.position.close()
