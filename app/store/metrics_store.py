from fastapi import APIRouter
from app.store.redis_metrics_store import get_metrics

router = APIRouter(prefix="/metrics", tags=["Analytics"])

@router.get("/")
def metrics():
    return get_metrics()
