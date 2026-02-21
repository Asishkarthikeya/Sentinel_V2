import pandas as pd
import numpy as np

class FinancePreprocessingAgent:
    """
    The Quant Data Engineer: Transforms raw numbers into ML features.
    """
    def __init__(self, llm=None):
        self.llm = llm

    def run(self, df: pd.DataFrame, schema_info: dict) -> pd.DataFrame:
        """
        Builds financial features based on the inferred schema.
        """
        if df.empty: return df

        # Make a copy to avoid SettingWithCopyWarning
        processed_df = df.copy()

        # Handle time index
        time_col = schema_info.get("inferred_mapping", {}).get("time_index")
        if time_col and time_col in processed_df.columns:
            processed_df[time_col] = pd.to_datetime(processed_df[time_col])
            processed_df.sort_values(by=time_col, inplace=True)
            
            # Simple feature engineering for time series
            # If market data (assume 'Close' exists), calculate returns & volatility
            if 'Close' in processed_df.columns:
                processed_df['Daily_Return'] = processed_df['Close'].pct_change()
                # 7-day rolling volatility
                processed_df['Realized_Vol_7d'] = processed_df['Daily_Return'].rolling(window=7).std() * np.sqrt(252) # Annualized
                
            # If corporate finance (assume 'Revenue' exists), create lag features
            if 'Revenue' in processed_df.columns:
                processed_df['Revenue_Lag1'] = processed_df['Revenue'].shift(1)
                
        # Drop rows with NaNs introduced by rolling/shifting
        processed_df.dropna(inplace=True)
        return processed_df
