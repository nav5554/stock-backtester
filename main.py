from stock import stock
from backtest import backtest

from strategies.buyAndHold import buyAndHold
from strategies.RSI import RSI
from strategies.SMA import SMA

def main():
    # print(calculateInvestmentProfit("2020-06-01", "2021-06-01", 100))
    s = stock("Stock Data/etfs/SPY.csv")
    b = backtest("2015-09-14", "2019-04-01", 100000, s)

    date = "2024-12-12"

    #print(s.df.columns)

    #print(b.buyAndHold())
    #print(s.df.columns)
    print("RSI: " + str(RSI(b, 14, 35, 65)))
    print("SMA: " + str(SMA(b, 20, 50)))
    print("Buy and Hold: " + str(buyAndHold(b)))
    #print("Kalman Filtering: " + str(b.kalmanStrategy()))

    #print(s.getRSI("2021-06-02", 14))
    #print(s.getHigh(date, 52))
    #print(s.getMovingAverage(5, date))
    #print(s.getRSI(date, 14))
    #print(s.getEMA(date, 5))


    


    
    

    
    
    
    
    

if __name__ == '__main__':
    main()