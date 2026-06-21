import os
import asyncio
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv

# Load env variables from root or backend directory
load_dotenv()

from backend.agents_debate import run_debate_generator

app = FastAPI(title="Historical Debate API")

# Enable CORS for local testing
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/api/debate/stream")
async def stream_debate():
    async def event_generator():
        async for item in run_debate_generator():
            yield f"data: {item}\n\n"
            await asyncio.sleep(0.01)
    
    return StreamingResponse(event_generator(), media_type="text/event-stream")

# Mount the static frontend directory
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
frontend_dir = os.path.join(project_root, "frontend")

# Make sure frontend folder exists
os.makedirs(frontend_dir, exist_ok=True)
os.makedirs(os.path.join(frontend_dir, "assets"), exist_ok=True)

app.mount("/", StaticFiles(directory=frontend_dir, html=True), name="frontend")
