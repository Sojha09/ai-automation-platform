from celery import Celery

celery_app = Celery(
    "app",  # ✅ MUST match your project root package
    broker="redis://redis:6379/0",
    backend="redis://redis:6379/0",
)

# ✅ Let Celery discover tasks automatically
celery_app.autodiscover_tasks(["app.tasks"])
