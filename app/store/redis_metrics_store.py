import redis

redis_client = redis.Redis(
    host="redis",
    port=6379,
    db=2,
    decode_responses=True
)

DEFAULT_METRICS = {
    "total_jobs": 0,
    "completed_jobs": 0,
    "failed_jobs": 0,
    "total_build_time": 0.0
}

def init_metrics():
    for key, value in DEFAULT_METRICS.items():
        redis_client.setnx(key, value)

def incr(key, amount=1):
    redis_client.incrbyfloat(key, amount)

def get_metrics():
    total = int(redis_client.get("total_jobs") or 0)
    completed = int(redis_client.get("completed_jobs") or 0)
    failed = int(redis_client.get("failed_jobs") or 0)
    total_time = float(redis_client.get("total_build_time") or 0)

    avg_time = (total_time / completed) if completed else 0
    success_rate = (completed / total * 100) if total else 0

    return {
        "total_jobs": total,
        "completed_jobs": completed,
        "failed_jobs": failed,
        "avg_build_time_seconds": round(avg_time, 2),
        "success_rate": round(success_rate, 2)
    }
