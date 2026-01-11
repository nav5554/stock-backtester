import pandas as pd

# COLUMN HEADERS

# Date | Adj Close | Close | High | Low | Open | Volume


# DATA
# -----------------
# Relative Strength Index(RSI)
# Moving Average
# Average True Range
# Parabolic Stop and Reverse
# On-Balance Volume
# Bollinger Bands


# STRATEGIES
# ------------------
# Mean Reversion
# Moving Average Crossover
# Breakout Strategy
# Volatility Breakout
# Turtles Trading Rules



class stock:
    def __init__(self, file):
        self.df = pd.read_csv(file)


    def retreiveData(self, date, column):
        # Find index of row where Date equals date parameter
        index = self.df[self.df["Date"] == date].index[0]

        # Print value of column based on row
        return self.df.loc[index, column]
    
    def indexFromDate(self, date):
        return self.df[self.df["Date"] == date].index[0]
    
    def dateFromIndex(self, index):
        return self.df.iloc[index, 0]
    



    # Highest price over x amount of weeks
    def getHigh(self, date, weeks):
        days = weeks * 5
        # Finds index of date provided which will serve as finalIndex
        finalIndex = self.indexFromDate(date)
        # Finds index of date provided minus the total days
        startIndex = finalIndex - days

        # Defines data between start and end index
        past_data = self.df.loc[startIndex:finalIndex, "Adj Close"]
        high = past_data.max()

        return high
    
    # Mean of prices over a range of days
    def getMovingAverage(self, days, date):
        # Index of date provided
        finalIndex = self.indexFromDate(date)
        # Index of date days day back
        startIndex = finalIndex - days
        
        # Defines data between start and end index
        past_data = self.df.loc[startIndex:finalIndex, "Adj Close"]
        
        movingAverage = past_data.mean()

        return movingAverage
    
    # Ratio of Average gain to Average Loss (RSI = 100 - 100/(1 + Average Gain/Average Loss))
    def getRSI(self, date, days):
        # Index of date provided
        finalIndex = self.indexFromDate(date)
        
        # Starting Index
        startIndex = finalIndex - days

        prices = self.df.loc[startIndex:finalIndex, "Adj Close"]
        deltas = prices.diff()

        gains = deltas.copy()
        losses = deltas.copy()
        gains[gains < 0] = 0
        losses[losses > 0] = 0
        losses = abs(losses)

        averageGain = gains.mean()
        averageLoss = losses.mean()

        for i in range(days, len(gains)):
            averageGain = ((averageGain * (days - 1)) + gains.iloc[i] / days)
            averageLoss = ((averageLoss * (days - 1)) + losses.iloc[i] / days)

        #Calculate RS and RSI
        RS = averageGain / averageLoss
        RSI = 100 - (100 / (1 + RS))
        
        return RSI
    
    # Exponential moving average of price over a range of days
    def getEMA(self, date, days):

        finalIndex = self.indexFromDate(date)

        startIndex = finalIndex - days

        past_data = self.df.loc[startIndex:finalIndex, "Adj Close"]
        
        ema = past_data.ewm(span = days, adjust=False).mean()

        return ema.iloc[-1]

    


