import os
import logging

# Suppress TensorFlow and OneDNN warnings
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'  # Suppress TF info and warnings

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from contextlib import asynccontextmanager
from rag_engine import initialize_rag
from agent import run_marketing_agent
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Define Request Model
class AgentRequest(BaseModel):
    query: str

# Lifespan context manager for startup/shutdown events
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Initialize RAG
    print("Initializing Marketing Agent...")
    initialize_rag()
    yield
    # Shutdown: Clean up if needed
    print("Shutting down Marketing Agent...")

app = FastAPI(title="Marketing Research Agent API", lifespan=lifespan)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Marketing Research Agent API. Use POST /run-agent to query."}

@app.post("/run-agent")
def run_agent_endpoint(request: AgentRequest):
    """
    Endpoint to run the marketing agent.
    """
    if not request.query:
        raise HTTPException(status_code=400, detail="Query cannot be empty")
    
    try:
        result = run_marketing_agent(request.query)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
