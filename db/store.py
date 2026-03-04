from typing import Dict
from db.models import Job

JOB_STORE : Dict[str,Job] = {}

def save_job(job: Job):
    JOB_STORE[job.id] = job

def get_job(id: str) -> Job | None:
    return JOB_STORE.get(id)

def update_job(id: str, status = None, result = None, logs = None):
    job = JOB_STORE.get(id)
    if not job:
        return "No Job Found"
    if status:
        job.status = status
    if result:
        job.result = result
        
def add_logs(id: str, logs: str):
    job = JOB_STORE.get(id)
    if not job:
        return "No Job Found"
    job.logs.append(logs)
    return job
