import os
from fastapi import APIRouter, File, UploadFile, HTTPException
from api.schemas import ForecastRequest, ForecastResponse
import uuid
import shutil

router = APIRouter()

# Directory to save uploaded files
UPLOAD_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "raw")
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload", response_model=dict)
async def upload_file(file: UploadFile = File(...)):
    """
    Endpoint for the Enterprise Drag-and-Drop feature.
    Saves the CSV to data/raw for the Schema Agent to profile.
    """
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="Only CSV files are supported.")
    
    file_id = str(uuid.uuid4())
    file_path = os.path.join(UPLOAD_DIR, f"{file_id}_{file.filename}")
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    return {
        "filename": file.filename,
        "dataset_id": f"{file_id}_{file.filename}",
        "message": "File uploaded successfully."
    }

@router.post("/forecast", response_model=ForecastResponse)
async def forecast(request: ForecastRequest):
    """
    Main entry point for the AI Agent Crew.
    The Orchestrator Agent will be triggered here.
    """
    # ---------------------------------------------------------
    # TODO: Connect to src.agents.orchestrator here.
    # We will pass the request.prompt, request.dataset_id,
    # or request.ticker to the Orchestrator.
    # For now, return a mock response to test the API & UI wiring.
    # ---------------------------------------------------------
    
    return ForecastResponse(
        task=request.prompt,
        status="success",
        report="Mock Report: The orchestrator received the task. Agents are wired up.",
        insights="The dataset looks good. Prediction complete."
    )
