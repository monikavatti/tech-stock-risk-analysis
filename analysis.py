import pandas as pd

data = pd.read_csv("clean_data.csv", parse_dates=["Date"])
close = data.pivot(index="Date", columns="Ticker", values="Close")
returns = close.pct_change().dropna()

summary = pd.DataFrame({
    "Total Return %": (close.iloc[-1] / close.iloc[0] - 1) * 100,
    "Avg Daily Return %": returns.mean() * 100,
    "Annual Volatility %": returns.std() * (252 ** 0.5) * 100,
})
print(summary.round(2))
print(returns.corr().round(2))

# moving averages for each stock
for days in [50, 200]:
    data[f"MA{days}"] = data.groupby("Ticker")["Close"].transform(
        lambda s: s.rolling(days).mean())
data["Daily Return"] = data.groupby("Ticker")["Close"].pct_change()

data.to_csv("analysis_data.csv", index=False)
summary.to_csv("summary.csv")