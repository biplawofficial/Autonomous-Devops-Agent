from pydantic import BaseModel
from typing import Optional, List
from uuid import uuid4

class Job(BaseModel):
    id: str
    query: str
    status: str = "Pending"
    result: Optional[str] = None
    logs: List[str] = []

def create_job(query: str) -> Job:
    return Job(
        id=str(uuid4()),
        query = query,
        status = "Pending",
        logs = []
    )