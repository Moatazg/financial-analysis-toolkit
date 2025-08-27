import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt

# Download historical data for SPY (S&P 500 ETF)
ticker = "AAPL"
data = yf.download("AAPL", start="2020-01-01", end="2024-12-31", auto_adjust=True)
data = data[['Close']].dropna()

# Calculate indicators
data['SMA_20'] = data['Close'].rolling(window=20).mean()
data['SMA_50'] = data['Close'].rolling(window=50).mean()
data['EMA_12'] = data['Close'].ewm(span=12, adjust=False).mean()
data['EMA_26'] = data['Close'].ewm(span=26, adjust=False).mean()
data['MACD'] = data['EMA_12'] - data['EMA_26']
data['Signal_Line'] = data['MACD'].ewm(span=9, adjust=False).mean()
data['ROC_10'] = data['Close'].pct_change(periods=10)

# RSI calculation
delta = data['Close'].diff()
gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
rs = gain / loss
data['RSI'] = 100 - (100 / (1 + rs))

# Drop NA values for clean plots
data = data.dropna()

# Plot indicators
plt.figure(figsize=(14, 8))

# Price and moving averages
plt.subplot(3, 1, 1)
plt.plot(data['Close'], label='Close Price')
plt.plot(data['SMA_20'], label='SMA 20')
plt.plot(data['SMA_50'], label='SMA 50')
plt.title('SPY Price and Moving Averages')
plt.legend()

# MACD and Signal Line
plt.subplot(3, 1, 2)
plt.plot(data['MACD'], label='MACD')
plt.plot(data['Signal_Line'], label='Signal Line')
plt.title('MACD')
plt.legend()

# RSI
plt.subplot(3, 1, 3)
plt.plot(data['RSI'], label='RSI')
plt.axhline(70, color='red', linestyle='--')
plt.axhline(30, color='green', linestyle='--')
plt.title('RSI')
plt.legend()

plt.tight_layout()
plt.show()

# import bt

# # Example: Simple momentum strategy
# def momentum_strategy():
#     s = bt.Strategy('momentum', [bt.algos.RunMonthly(),
#                                  bt.algos.SelectAll(),
#                                  bt.algos.SelectMomentum(5),
#                                  bt.algos.WeighEqually(),
#                                  bt.algos.Rebalance()])
#     return bt.Backtest(s, bt.get('spy,agg,eem,efa,tip', start='2010-01-01'))

