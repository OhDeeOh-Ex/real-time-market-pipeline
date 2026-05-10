import pandas as pd

df = pd.read_csv("data/market_data.csv")

df.columns = [
    "Datetime",
    "Open",
    "High",
    "Low",
    "Close",
    "Volume",
    "Dividends",
    "Stock Splits",
    "timestamp"
]

df["Moving_Average_5"] = df["Close"].rolling(window=5).mean()

df["Volatility"] = df["Close"].rolling(window=5).std()

print(df[["Close", "Moving_Average_5", "Volatility"]].tail())