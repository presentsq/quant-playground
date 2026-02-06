import argparse
import os
from pathlib import Path

import yfinance as yf


def download(ticker: str, interval: str = "1d") -> Path:
    """Download maximum available historical data for a ticker and save as CSV.

    Args:
        ticker: Stock/ETF ticker symbol (e.g. "AAPL").
        interval: Data interval. Valid values: 1m, 2m, 5m, 15m, 30m, 60m, 90m,
                  1h, 1d, 5d, 1wk, 1mo, 3mo. Note: intraday intervals are
                  limited to the last 30-60 days by Yahoo Finance.

    Returns:
        Path to the saved CSV file.
    """
    tk = yf.Ticker(ticker)
    df = tk.history(period="max", interval=interval)

    if df.empty:
        raise ValueError(f"No data returned for ticker '{ticker}' with interval '{interval}'")

    out_dir = Path("data") / ticker.upper()
    out_dir.mkdir(parents=True, exist_ok=True)

    fname = f"{ticker.upper()}_{interval}.csv"
    out_path = out_dir / fname
    df.to_csv(out_path)

    print(f"Saved {len(df)} rows to {out_path}")
    return out_path


def main():
    parser = argparse.ArgumentParser(description="Download historical market data via yfinance.")
    parser.add_argument("ticker", help="Ticker symbol (e.g. AAPL)")
    parser.add_argument(
        "-i", "--interval",
        default="1d",
        help="Data interval (default: 1d). Options: 1m,2m,5m,15m,30m,60m,90m,1h,1d,5d,1wk,1mo,3mo",
    )
    args = parser.parse_args()
    download(args.ticker, args.interval)


if __name__ == "__main__":
    main()
