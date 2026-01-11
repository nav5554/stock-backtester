from colorama import Fore, Back, Style, init

def SMA(backtest, shortAverage, longAverage):
        
    
        
        # Set current backtest capital to starting capital
        backtest.currentCapital = backtest.startingCapital
        backtest.bought = False

        # Find start date index
        startingIndex = backtest.stock.indexFromDate(backtest.startDate)
        print(startingIndex)

        # Find end date index
        finalIndex = backtest.stock.indexFromDate(backtest.endDate)
        print(finalIndex)

        count = startingIndex
        while(count < finalIndex):
            # [BUY] | If the RSI is less than argument lower bound and the stock is not currently owned
            if(backtest.stock.getMovingAverage(shortAverage, backtest.stock.dateFromIndex(count)) > backtest.stock.getMovingAverage(longAverage, backtest.stock.dateFromIndex(count)) and backtest.bought == False):
                
                #Set bought to true
                backtest.bought = True

                # Convert cash to shares
                backtest.shares = backtest.currentCapital / backtest.stock.retreiveData(backtest.stock.dateFromIndex(count), "Close")

                # Set cash capital to 0
                backtest.currentCapital = 0
                print(Fore.GREEN + "Buy" + " " + backtest.stock.dateFromIndex(count) + "Moving Average: " + str(backtest.stock.getMovingAverage(shortAverage, backtest.stock.dateFromIndex(count))) + " Price: " + str(backtest.stock.retreiveData(backtest.stock.dateFromIndex(count), "Close")) + Style.RESET_ALL)




            # [SELL] | If the RSI is greater than the argument upper bound and the stock is currently owned
            if(backtest.stock.getMovingAverage(shortAverage, backtest.stock.dateFromIndex(count)) < backtest.stock.getMovingAverage(longAverage, backtest.stock.dateFromIndex(count)) and backtest.bought == True):
               
               #Set bought to false 
               backtest.bought = False

               # Convert shares to cash
               backtest.currentCapital = backtest.shares * backtest.stock.retreiveData(backtest.stock.dateFromIndex(count), "Close")

               # Set owned shares to zero
               backtest.shares = 0
               print(Fore.RED + "Sell" + " " + backtest.stock.dateFromIndex(count) + "Moving Average: " + str(backtest.stock.getMovingAverage(shortAverage, backtest.stock.dateFromIndex(count))) + "   " + str(backtest.currentCapital) + Style.RESET_ALL)


            count += 1

        # If end of date is reached and the stock is still owned, sell stock
        if(backtest.bought == True):
            backtest.currentCapital = backtest.shares * backtest.stock.retreiveData(backtest.stock.dateFromIndex(count), "Close")
            backtest.shares = 0
            print("Sell" + " " + backtest.stock.dateFromIndex(count) + " " + str(backtest.stock.getRSI(backtest.stock.dateFromIndex(count), shortAverage)) + "   " + str(backtest.currentCapital))

        return backtest.currentCapital