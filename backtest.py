from colorama import Fore, Back, Style, init
import numpy as np



from strategies.buyAndHold import buyAndHold


class backtest:
    def __init__(self, startDate, endDate, startingCapital, stock):
        # Backtest start and end dates 
        self.startDate = startDate
        self.endDate = endDate
        
        # Starting capital
        self.startingCapital = startingCapital

        # Current capital is initally set to starting capital but it does change
        self.currentCapital = startingCapital
        self.shares = 0

        # Stock object
        self.stock = stock
        self.bought = False


    def kalmanStrategy(self):
        #Create copy of stock data set
        df = self.stock.df.copy()
        #Create array
        z = df["Close"].values
        n = len(z)

        xhat = [0] * n # filtered estimate
        P = [0] * n      # estimate covariance
        K = [0]  * n    # Kalman gain

        # Initialization
        xhat[0] = z[0]
        P[0] = 1.0
        Q = 1e-5
        R = 0.01

        for t in range(1, n):
            xhatminus = xhat[t - 1]
            Pminus = P[t - 1] + Q

            K[t] = Pminus / (Pminus + R)
            xhat[t] = xhatminus + K[t] * (z[t] - xhatminus)
            P[t] = (1 - K[t]) * Pminus

        df["Kalman"] = xhat
        df["Signal"] = 0
        df.loc[df["Close"] < df["Kalman"] * 0.98, "Signal"] = 1   # Buy
        df.loc[df["Close"] > df["Kalman"] * 1.02, "Signal"] = -1  # Sell

        # Simulate trading
        capital = self.startingCapital
        shares = 0
        for i in range(len(df)):
            date = df.loc[i, "Date"]
            signal = df.loc[i, "Signal"]
            price = df.loc[i, "Close"]

            if signal == 1 and shares == 0:  # Buy
                print("Buy")
                shares = capital / price
                capital = 0
            elif signal == -1 and shares > 0:  # Sell
                print("Sell")
                capital = shares * price
                shares = 0

        # Final liquidation if still holding
        if shares > 0:
            print("Sell")
            capital = shares * df.loc[n - 1, "Close"]

        self.currentCapital = capital
        return capital