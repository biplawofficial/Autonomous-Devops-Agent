from pydantic import BaseModel
from fastapi import FastAPI 

from db.models import create_job
from db.store import get_job, save_job
from workers.worker import worker_loop
from core.queue import job_queue

import asyncio
app = FastAPI()

class command(BaseModel):
    query: str

@app.on_event("startup")
async def start_worker():
    asyncio.create_task(worker_loop())


@app.post("/command")
async def create_command(cmd: command):
    job = create_job(cmd.query)
    save_job(job)

    await job_queue.put((job.id, cmd.query))

    return {
        "id": job.id,
        "status": job.status
    }

@app.get("/job/{id}")
def get_job_status(id: str):
    job = get_job(id)
    if not job:
        return f"error: Job does not exist with id: {id}"
    return job