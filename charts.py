import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv("analysis_data.csv", parse_dates=["Date"])
close = data.pivot(index="Date", columns="Ticker", values="Close")

# 1. growth of 100 invested in each stock
(close / close.iloc[0] * 100).plot(figsize=(10, 5), title="Growth of 100 invested")
plt.savefig("growth.png")

# 2. correlation heatmap
plt.figure(figsize=(6, 5))
sns.heatmap(close.pct_change().corr(), annot=True, cmap="coolwarm")
plt.title("Correlation of daily returns")
plt.savefig("correlation.png")

# 3. NVDA price with moving averages
nvda = data[data["Ticker"] == "NVDA"].set_index("Date")
nvda[["Close", "MA50", "MA200"]].plot(figsize=(10, 5), title="NVDA trend")
plt.savefig("nvda_trend.png")

plt.show()