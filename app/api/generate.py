from fastapi import APIRouter
import uuid

from app.models.schemas import GenerateRequest
from app.services.agent_service import decide_action
from app.tasks.generate_task import generate_content_task
from app.store.redis_job_store import set_job
from app.store.redis_metrics_store import incr


router = APIRouter(prefix="/generate", tags=["AI Generator"])


@router.post("/content")
def generate_content_api(request: GenerateRequest):
    decision = decide_action(request.urgency)

    if decision != "auto_generate":
        return {
            "status": "pending_review",
            "ai_decision": decision
        }

    job_id = str(uuid.uuid4())

    # ✅ METRICS — ONLY HERE
    incr("total_jobs", 1)

    # ✅ STORE JOB IN REDIS
    set_job(job_id, {
        "status": "queued",
        "user": request.user_name,
        "topic": request.topic
    })

    # ✅ SEND TO CELERY
    generate_content_task.delay(
        job_id,
        request.user_name,
        request.topic
    )

    return {
        "status": "queued",
        "job_id": job_id,
        "message": "Content generation started in background"
    }
