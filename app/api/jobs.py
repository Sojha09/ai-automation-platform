from fastapi import APIRouter, HTTPException
from app.store.redis_job_store import get_job

import os

router = APIRouter(prefix="/jobs", tags=["Jobs"])


@router.get("/{job_id}")
def get_job_status(job_id: str):
    job = get_job(job_id)
    if not job:
      raise HTTPException(status_code=404, detail="Job not found")
    return job



@router.get("/{job_id}/content")
def get_job_content(job_id: str):
    job = get_job(job_id)

    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    if job.get("status") != "completed":
        raise HTTPException(
            status_code=400,
            detail=f"Job not completed yet (status: {job.get('status')})"
        )

    file_path = job.get("storage_path")

    if not file_path or not os.path.exists(file_path):
        raise HTTPException(
            status_code=404,
            detail="Generated content file not found"
        )

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    return {
        "job_id": job_id,
        "content": content
    }
