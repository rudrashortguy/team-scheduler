"""
Team availability scheduling
"""

from fastapi import FastAPI
import import datetime
import json
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI(title="team-scheduler", description="Team availability scheduling")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health():
    return {"status": "ok", "project": "team-scheduler"}


@app.get("/api/info")
async def info():
    return {"name": "team-scheduler", "description": "Team availability scheduling"}
