# Tech Stock Trend and Risk Analysis

Price trend, return and risk analysis of five US tech stocks (AAPL, AMZN, GOOGL, MSFT, NVDA), from 3 January 2023 to 16 December 2026.

**Live dashboard:** [View on Tableau Public](https://public.tableau.com/app/profile/vatti.monika.devi/viz/Book1_17975029171130/Dashboard1)

## Tools
- Python: yfinance, pandas, Matplotlib, Seaborn
- Tableau Public
- VS Code

## Workflow
1. `get_data.py` downloads daily prices from Yahoo Finance (4,965 rows).
2. `clean_data.py` checks for missing values and duplicates, then sorts the data.
3. `analysis.py` calculates returns, volatility, correlation and 50/200-day moving averages.
4. `charts.py` creates the Python charts.
5. The Tableau dashboard shows price trend, total return and volatility.

## Results

| Stock | Total return | Annual volatility |
|-------|-------------:|------------------:|
| AAPL  | 166.0% | 25.62% |
| AMZN  | 191.6% | 32.80% |
| GOOGL | 201.5% | 31.53% |
| MSFT  |  82.0% | 26.73% |
| NVDA  | 765.5% | 51.35% |

## Key findings
- NVDA had by far the highest return, and also the highest volatility.
- NVDA fell sharply late in the period and ended below both its 50-day and 200-day moving averages.
- MSFT had the lowest return, while AAPL was the least volatile.
- AMZN and GOOGL moved together the most (correlation 0.58), and AAPL and NVDA the least (0.30).

![Growth of 100 invested](growth.png)
![Correlation of daily returns](correlation.png)

## How to run
```
pip install yfinance pandas matplotlib seaborn
python get_data.py
python clean_data.py
python analysis.py
python charts.py
```
Results will change if you download the data on a later date.
