
from pathlib import Path
import yfinance as yf
import pandas as pd

# Project directories
RAW_DIR = Path("data/raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)

# Initial research universe
TICKERS = [
    "RELIANCE.NS",
    "TCS.NS",
    "INFY.NS",
    "HDFCBANK.NS",
    "ICICIBANK.NS",
]

START_DATE = "2016-01-01"


def download_stock_data(ticker: str):

    print(f"Downloading {ticker}...")

    df = yf.download(
        ticker,
        start=START_DATE,
        auto_adjust=True,
        progress=False
    )

    if df.empty:
        print(f"No data received for {ticker}")
        return

    # Handle yfinance's possible MultiIndex columns
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df.index.name = "Date"
    df = df.reset_index()

    df["Symbol"] = ticker.replace(".NS", "")

    # Save adjusted OHLCV observations (auto_adjust=True)
    output_path = RAW_DIR / f"{ticker.replace('.NS', '')}.csv"

    df.to_csv(output_path, index=False)

    print(f"Saved {len(df)} rows to {output_path}")


def main():

    for ticker in TICKERS:
        download_stock_data(ticker)


if __name__ == "__main__":
    main()

