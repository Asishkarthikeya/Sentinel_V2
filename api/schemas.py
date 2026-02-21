from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any

class ForecastRequest(BaseModel):
    prompt: str = Field(..., description="The natural language forecasting goal, e.g., 'Forecast 30-day volatility for AAPL'")
    dataset_id: Optional[str] = Field(None, description="Optional ID if data was uploaded")
    ticker: Optional[str] = Field(None, description="Optional ticker symbol for fast demo mode")

class ForecastResponse(BaseModel):
    task: str
    status: str
    report: str
    charts_data: Optional[List[Dict[str, Any]]] = None # Ploly JSON
    insights: str
