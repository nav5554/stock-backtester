def buyAndHold(backtest):

    backtest.currentCapital = backtest.startingCapital
    # Retreive start and end stock prices with retreiveData method
    startPrice = backtest.stock.retreiveData(backtest.startDate, "Close")
    endPrice = backtest.stock.retreiveData(backtest.endDate, "Close")

    # Calculate increase and return profit
    shares = backtest.currentCapital / startPrice
    backtest.currentCapital = shares * endPrice
    return backtest.currentCapital