import yfinance as yf

tickers = ["AAPL", "MSFT", "GOOGL", "AMZN", "NVDA"]
df = yf.download(tickers, start="2023-01-01", group_by="ticker")

data = (df.stack(level=0, future_stack=True)
          .rename_axis(["Date", "Ticker"])
          .reset_index())

data.to_csv("stock_data.csv", index=False)
print(data.head())
print(data.shape)