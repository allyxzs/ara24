from celery import Celery
from sqlalchemy import select
from ara24.config import settings
from ara24.db import SessionLocal
from ara24.models import Post
from ara24.connectors import get_connector
from ara24.connectors.base import NotConfigured

celery_app = Celery("ara24", broker=settings.redis_url, backend=settings.redis_url)
celery_app.conf.update(timezone="UTC", enable_utc=True, task_serializer="json", result_serializer="json", accept_content=["json"], beat_schedule={"dispatch-due-posts": {"task": "ara24.dispatch_due_posts", "schedule": 15.0}})

@celery_app.task(name="ara24.dispatch_due_posts")
def dispatch_due_posts():
    from datetime import datetime, timezone
    db = SessionLocal()
    try:
        due = db.scalars(select(Post).where(Post.status == "scheduled", Post.scheduled_at <= datetime.now(timezone.utc)).limit(50)).all()
        processed = 0
        for post in due:
            try:
                result = get_connector(post.platform).publish(post.content, post.media_url)
                post.status = "simulated" if result.status == "simulated" else "sent"
                post.result = {"external_id": result.external_id, **result.details}
            except NotConfigured as exc:
                post.status = "blocked"
                post.result = {"error": str(exc)}
            except Exception as exc:
                post.status = "failed"
                post.result = {"error": str(exc)[:500]}
            processed += 1
        db.commit()
        return {"processed": processed}
    finally:
        db.close()
