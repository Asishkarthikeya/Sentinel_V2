import pandas as pd
import numpy as np

# Stub for time-series models
def fit_simple_trend(df: pd.DataFrame, target_col: str, horizon: int) -> list:
    """
    Fits a simple naive trend model for demonstration.
    Returns a mocked prediction list.
    """
    last_val = df[target_col].iloc[-1] if not df.empty else 100
    mock_forecast = []
    
    for i in range(1, horizon + 1):
        # Add slight positive drift
        last_val += np.random.normal(loc=1.0, scale=0.5)
        mock_forecast.append({
            "step": i,
            "predicted_value": last_val,
            "lower_bound": last_val * 0.95,
            "upper_bound": last_val * 1.05
        })
        
    return mock_forecast
