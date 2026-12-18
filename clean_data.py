import pandas as pd

data = pd.read_csv("stock_data.csv", parse_dates=["Date"])

data.info()
print(data.isnull().sum())
print("Duplicates:", data.duplicated(subset=["Date", "Ticker"]).sum())
print(data.describe())

data = data.dropna().drop_duplicates(subset=["Date", "Ticker"])
data = data.sort_values(["Ticker", "Date"])

data.to_csv("clean_data.csv", index=False)
print(data.shape)