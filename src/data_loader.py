import yfinance as yf
import pandas as py
from pathlib import Path

def download_stock_data(
        ticker = 'SPY',
        start = '2015-01-01',
        end = '2025-01-01',
):
    data = yf.download(
        ticker,
        start = start,
        end=end,
        progress=False
    )

    if data.empty:
        raise ValueError("No data downloaded")
    
    data.reset_index(inplace=True)

    output_dir = Path("data/raw")
    output_dir.mkdir(parents=True, exist_ok=True)

    file_path = output_dir / "spy.csv"
    data.to_csv(file_path, index=False)

    print(f"Data saved to {file_path}")
    return data

if __name__ == "__main__":
    download_stock_data()