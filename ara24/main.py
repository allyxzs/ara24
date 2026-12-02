from datetime import datetime, timezone
from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy import select
from sqlalchemy.orm import Session
from ara24.config import settings
from ara24.db import Base, engine, get_db
from ara24.models import Post
from ara24.schemas import DraftRequest, PostCreate, PostRead
from ara24.services.content import generate_draft

Base.metadata.create_all(bind=engine)
app = FastAPI(title="ARA 24 Core API", version="0.1.0", description="Núcleo de agendamento e distribuição multiplataforma.")
app.mount("/static", StaticFiles(directory="static"), name="static")

def authorize(x_api_key: str | None = Header(default=None)):
    if settings.app_env == "production" and (not x_api_key or x_api_key != settings.api_key or settings.api_key == "change-me"):
        raise HTTPException(401, "API key inválida ou não configurada")

@app.get("/", include_in_schema=False)
def dashboard():
    return FileResponse("static/index.html")

@app.get("/api/health")
def health():
    return {"status": "ok", "service": "ara24-api", "demo_mode": settings.demo_mode}

@app.get("/api/posts", response_model=list[PostRead], dependencies=[Depends(authorize)])
def list_posts(db: Session = Depends(get_db)):
    return list(db.scalars(select(Post).order_by(Post.scheduled_at.desc()).limit(100)).all())

@app.post("/api/posts", response_model=PostRead, status_code=201, dependencies=[Depends(authorize)])
def create_post(payload: PostCreate, db: Session = Depends(get_db)):
    scheduled = payload.scheduled_at
    if scheduled.tzinfo is None:
        raise HTTPException(422, "scheduled_at precisa incluir fuso horário, por exemplo -03:00 ou Z")
    post = Post(platform=payload.platform, content=payload.content, media_url=str(payload.media_url) if payload.media_url else None, scheduled_at=scheduled.astimezone(timezone.utc), status="scheduled", demo=settings.demo_mode)
    db.add(post); db.commit(); db.refresh(post)
    return post

@app.post("/api/drafts", dependencies=[Depends(authorize)])
def draft(payload: DraftRequest):
    return generate_draft(payload.goal, payload.platform, payload.tone)
