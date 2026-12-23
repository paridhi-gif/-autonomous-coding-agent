
import json
from pathlib import Path

import requests
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from agent import generate_code

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(title="Autonomous Coding Agent")

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


class GenerateRequest(BaseModel):
    task: str
    error: str = ""


@app.get("/")
def home():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/benchmark-tasks")
def benchmark_tasks():
    try:
        return json.loads(
            (BASE_DIR / "tasks.json").read_text(encoding="utf-8")
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@app.post("/generate")
def generate(request: GenerateRequest):
    if not request.task.strip():
        raise HTTPException(status_code=400, detail="Please enter a coding task.")

    try:
        code = generate_code(request.task, request.error)
        return {"code": code}

    except requests.RequestException as exc:
        raise HTTPException(status_code=503, detail=str(exc))

    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@app.post("/save-benchmark-results")
def save_benchmark_results(results: dict):
    try:
        output_path = BASE_DIR / "benchmark_results.json"
        output_path.write_text(
            json.dumps(results, indent=4),
            encoding="utf-8"
        )
        return {"message": "Benchmark results saved."}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
