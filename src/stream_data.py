import yfinance as yf
import pandas as pd
import time
from datetime import datetime

ticker = "BTC-USD"

while True:
    stock = yf.Ticker(ticker)

    data = stock.history(period="1d", interval="1m")

    latest = data.tail(1)

    latest["timestamp"] = datetime.now()

    print(latest[["Close", "Volume", "timestamp"]])

    latest.to_csv(
        "data/market_data.csv",
        mode="a",
        header=False,
        index=True
    )

    time.sleep(60)