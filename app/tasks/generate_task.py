import time
from app.celery_app import celery_app
from app.services.ai_service import generate_content
from app.services.storage_service import save_content
from app.metrics.tracker import track_metrics
from app.store.redis_job_store import update_job
from app.store.redis_metrics_store import incr


@celery_app.task(
    name="app.tasks.generate_content_task",
    bind=True,
    autoretry_for=(Exception,),
    retry_kwargs={"max_retries": 3, "countdown": 5},
)
def generate_content_task(self, job_id: str, user_name: str, topic: str):
    print("🔥 CELERY TASK STARTED", job_id, user_name, topic)

    start_time = time.time()

    # mark job running
    update_job(job_id, {"status": "running"})

    try:
        # AI generation
        ai_result = generate_content(
            user_name=user_name,
            topic=topic,
            content_type="video"
        )

        content_text = ai_result["content"]

        safe_user = user_name.replace(" ", "_")
        safe_topic = topic.replace(" ", "_")
        filename = f"{safe_user}_{safe_topic}_{job_id}.txt"

        path = save_content(filename, content_text)

        # metrics
        build_time, cost = track_metrics(start_time)

        # job completed
        update_job(job_id, {
            "status": "completed",
            "storage_path": path,
            "build_time": build_time,
            "cost": cost
        })

        # ✅ METRICS UPDATE — ONLY HERE
        incr("completed_jobs", 1)
        incr("total_build_time", build_time)

        return {"job_id": job_id, "status": "completed"}

    except Exception as e:
        update_job(job_id, {
            "status": "failed",
            "error": str(e)
        })

        incr("failed_jobs", 1)
        raise
