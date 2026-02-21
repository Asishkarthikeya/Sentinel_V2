import pandas as pd
import yfinance as yf
import os

def load_dataset_by_id(dataset_id: str) -> pd.DataFrame:
    """
    Loads a dataset from the local data/raw directory.
    """
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    file_path = os.path.join(base_dir, "data", "raw", dataset_id)
    
    if not os.path.exists(file_path):
        return pd.DataFrame()
        
    try:
        return pd.read_csv(file_path)
    except Exception as e:
        print(f"Error loading {file_path}: {e}")
        return pd.DataFrame()

def fetch_ticker_data(ticker: str, days: int = 100) -> pd.DataFrame:
    """
    Fetches historical OHLCV data using yfinance.
    """
    try:
        data = yf.download(ticker, period=f"{days}d", progress=False)
        if data.empty:
            return pd.DataFrame()
        data.reset_index(inplace=True)
        return data
    except Exception as e:
        print(f"Error fetching {ticker}: {e}")
        return pd.DataFrame()
