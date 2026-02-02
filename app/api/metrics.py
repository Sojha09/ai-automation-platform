from fastapi import APIRouter
from app.store.redis_metrics_store import get_metrics

router = APIRouter(prefix="/metrics", tags=["Metrics"])

@router.get("/")
def get_metrics_api():
    return get_metrics()
