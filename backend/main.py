from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agent import WeatherAgent
import uvicorn
import os

# Initialize App
app = FastAPI(title="Weather AI Assistant")

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development; strict in prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Agent
agent = WeatherAgent()

# Request/Response Models
class QueryRequest(BaseModel):
    message: str

class QueryResponse(BaseModel):
    response: str

@app.get("/")
def read_root():
    return {"message": "Welcome to the Weather AI Assistant API. Use /chat to interact."}

@app.post("/chat", response_model=QueryResponse)
def chat_endpoint(request: QueryRequest):
    """
    Endpoint to process user queries.
    """
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")
    
    try:
        if not os.getenv("OPENROUTER_API_KEY"):
            return QueryResponse(response="Server Error: API Key missing. Please configure OPENROUTER_API_KEY in .env file.")
            
        result = agent.process_query(request.message)
        return QueryResponse(response=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8001, reload=True)
