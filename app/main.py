from fastapi import FastAPI
from app.api.generate import router
from app.api import jobs, metrics
from app.store.redis_metrics_store import init_metrics


app = FastAPI(title="AI Automation Platform")

app.include_router(router)
app.include_router(jobs.router)
app.include_router(metrics.router)


@app.get("/")
def root():
    return {"message": "AI Automation Platform is running"}
@app.on_event("startup")
def startup():
    init_metrics()
