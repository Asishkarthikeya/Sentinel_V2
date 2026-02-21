import pandas as pd
import numpy as np

def calculate_rsi(data: pd.Series, periods: int = 14) -> pd.Series:
    """
    Calculates Relative Strength Index.
    """
    delta = data.diff()
    up = delta.clip(lower=0)
    down = -1 * delta.clip(upper=0)
    
    ema_up = up.ewm(com=periods - 1, adjust=False).mean()
    ema_down = down.ewm(com=periods - 1, adjust=False).mean()
    
    rs = ema_up / ema_down
    return 100 - (100 / (1 + rs))

def calculate_moving_average(data: pd.Series, window: int) -> pd.Series:
    """
    Calculates Simple Moving Average.
    """
    return data.rolling(window=window).mean()
