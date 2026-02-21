from typing import Dict, Any

class ReportAgent:
    """
    The Financial Analyst: Translates mathematical outputs into human-readable business intelligence.
    """
    def __init__(self, llm=None):
        self.llm = llm

    def run(self, forecast_result: Dict[str, Any], prompt: str) -> Dict[str, Any]:
        """
        Takes the forecast array and writes a professional narrative.
        """
        if not forecast_result or "forecast_data" not in forecast_result:
             return {"report": "No valid forecast data to report.", "insights": "N/A", "charts_data": []}
             
        # Mocking the LLM narrative generation
        insights = "The Prophet model indicates an upward trend, supported by positive market movement."
        report = f"""### Sentinel Executive Report
        
**Directive:** {prompt}

**Model Used:** {forecast_result.get('metrics', {}).get('model_used')}
**Confidence Level:** {forecast_result.get('metrics', {}).get('confidence')}

**Summary:** 
Based on the advanced time-series analysis, Sentinel forecasts continuous growth over the upcoming period. 
The expected baseline value will increase, bounded by statistical confidence intervals.
"""
        
        # Format the JSON data specifically so Streamlit can render beautiful charts
        # (For this bootstrap, returning raw data to let the UI handle Plotly logic)
        charts_data = forecast_result.get('forecast_data', [])
        
        return {
            "report": report,
            "insights": insights,
            "charts_data": charts_data
        }
