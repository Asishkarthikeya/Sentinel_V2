import streamlit as st
import requests
import json
import pandas as pd
from io import StringIO

# API Endpoint
API_URL = "http://localhost:8000"

st.set_page_config(
    page_title="Sentinel V2 | Enterprise Forecasting",
    page_icon="🛡️",
    layout="wide"
)

# ---- UI Components ----

st.title("🛡️ Sentinel V2")
st.subheader("Enterprise-Grade Multi-Agent Financial Forecasting Workbench")

tab1, tab2 = st.tabs(["🚀 Quick Forecast (Live Demo)", "🏢 Enterprise Workbench"])

# ---- TAB 1: Quick Forecast ----
with tab1:
    st.markdown("""
    **Hackathon Demo Mode:** Instantly forecast a stock's movement based on price history and live news sentiment.
    """)
    
    col1, col2 = st.columns([1, 2])
    with col1:
        ticker = st.text_input("Enter Ticker Symbol", "AAPL")
        horizon = st.slider("Forecast Horizon (Days)", 1, 30, 7)
        prompt = f"Forecast {horizon}-day volatility and price movement for {ticker}, factoring in recent news sentiment."
        
        if st.button("Run Quick Forecast", type="primary"):
            with st.spinner(f"Agents are analyzing {ticker}..."):
                try:
                    response = requests.post(
                        f"{API_URL}/forecast",
                        json={"prompt": prompt, "ticker": ticker}
                    )
                    if response.status_code == 200:
                        data = response.json()
                        st.session_state['quick_result'] = data
                    else:
                        st.error(f"Error: {response.status_code} - {response.text}")
                except requests.exceptions.ConnectionError:
                    st.error("Backend API is not running. Please start the FastAPI server on port 8000.")

    with col2:
        if 'quick_result' in st.session_state:
            st.success("✅ Forecast Complete")
            st.markdown(f"**Insight:** {st.session_state['quick_result']['insights']}")
            st.markdown(f"**Report:** {st.session_state['quick_result']['report']}")
            st.info("Charts will appear here once the Report Agent is fully wired to Plotly.")

# ---- TAB 2: Enterprise Workbench ----
with tab2:
    st.markdown("""
    **Full Pipeline Mode:** Upload your internal datasets (P&L, transactions, custom schema) and define a natural language forecasting goal. The Orchestrator Agent will automatically build the required ML features.
    """)
    
    uploaded_file = st.file_uploader("Upload Financial Dataset (CSV)", type="csv")
    
    if uploaded_file is not None:
        # Show a preview
        df = pd.read_csv(uploaded_file)
        st.write("Data Preview:", df.head(3))
        
        # Reset file pointer for upload
        uploaded_file.seek(0)
        
        enterprise_prompt = st.text_area("Forecasting Goal:", "E.g., Forecast Q3 margin based on this P&L and highlight anomalies.")
        
        if st.button("Deploy Agents"):
            with st.spinner("Uploading and processing dataset..."):
                files = {"file": (uploaded_file.name, uploaded_file, "text/csv")}
                try:
                    # 1. Upload File
                    upload_res = requests.post(f"{API_URL}/upload", files=files)
                    if upload_res.status_code == 200:
                        dataset_id = upload_res.json().get("dataset_id")
                        
                        # 2. Trigger Forecast
                        st.info("File uploaded. Triggering Orchestrator...")
                        forecast_res = requests.post(
                            f"{API_URL}/forecast",
                            json={"prompt": enterprise_prompt, "dataset_id": dataset_id}
                        )
                        if forecast_res.status_code == 200:
                            st.success("Analysis Complete!")
                            data = forecast_res.json()
                            st.markdown(f"**Report:**\n{data['report']}")
                        else:
                            st.error("Forecast failed.")
                    else:
                        st.error("Upload failed.")
                except requests.exceptions.ConnectionError:
                     st.error("Backend API is not running.")
