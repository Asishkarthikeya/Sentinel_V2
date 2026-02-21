import pandas as pd
from typing import Dict, Any, Optional
import os

from src.agents.schema_agent import SchemaAgent
from src.agents.finance_prep import FinancePreprocessingAgent
from src.agents.model_agent import ModelAgent
from src.agents.report_agent import ReportAgent
from src.tools.data_loaders import load_dataset_by_id, fetch_ticker_data

class OrchestratorAgent:
    """
    The Boss Agent: Takes natural language prompt and dataset, and curates workflow.
    """
    def __init__(self, llm=None):
        self.llm = llm
        
        # Initialize the crew
        self.schema_agent = SchemaAgent(llm=llm)
        self.finance_prep_agent = FinancePreprocessingAgent(llm=llm)
        self.model_agent = ModelAgent(llm=llm)
        self.report_agent = ReportAgent(llm=llm)

    def run_pipeline(self, prompt: str, dataset_id: Optional[str] = None, ticker: Optional[str] = None) -> Dict[str, Any]:
        """
        Executes the multi-agent workflow based on user inputs.
        """
        df = pd.DataFrame()
        
        # 1. Data Loading Phase
        if dataset_id:
            df = load_dataset_by_id(dataset_id)
        elif ticker:
            df = fetch_ticker_data(ticker, days=100)
        else:
            return {"error": "Must provide either dataset_id or ticker."}
            
        if df.empty:
            return {"error": "Failed to load data."}

        # 2. Schema Profiling
        schema_info = self.schema_agent.run(df)
        if "error" in schema_info:
            return schema_info
            
        # 3. Finance Preprocessing
        processed_df = self.finance_prep_agent.run(df, schema_info)
        
        # 4. Model Selection & Training
        # Assume orchestrator infers task_type from prompt. For demo, default to 'trend'
        model_results = self.model_agent.run(processed_df, task_type="trend")
        if "error" in model_results:
            return model_results
            
        # 5. Dashboard & Report Generation
        final_report = self.report_agent.run(model_results, prompt)
        
        return {
            "task": prompt,
            "status": "success",
            "report": final_report.get("report"),
            "insights": final_report.get("insights"),
            "charts_data": final_report.get("charts_data")
        }
