from datetime import datetime
from typing import Literal
from pydantic import BaseModel, Field, HttpUrl

Platform = Literal["instagram", "x", "whatsapp", "tiktok"]
class PostCreate(BaseModel):
    platform: Platform
    content: str = Field(min_length=1, max_length=5000)
    scheduled_at: datetime
    media_url: HttpUrl | None = None
class PostRead(BaseModel):
    id: int
    platform: str
    content: str
    media_url: str | None
    scheduled_at: datetime
    status: str
    demo: bool
    result: dict
    created_at: datetime
    model_config = {"from_attributes": True}
class DraftRequest(BaseModel):
    goal: str = Field(min_length=3, max_length=500)
    platform: Platform
    tone: str = Field(default="claro e natural", max_length=80)
