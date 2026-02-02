import redis, json

redis_client = redis.Redis(
    host="redis",   # ✅ docker service name
    port=6379,
    db=1,
    decode_responses=True
)

def set_job(job_id: str, data: dict):
    redis_client.set(job_id, json.dumps(data))

def get_job(job_id: str):
    data = redis_client.get(job_id)
    return json.loads(data) if data else None

def update_job(job_id: str, updates: dict):
    job = get_job(job_id)
    if not job:
        return
    job.update(updates)
    set_job(job_id, job)
