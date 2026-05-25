"""A Schema For the Job Model"""


from typing import Optional
from pydantic import BaseModel
from datetime import datetime


class StoryJobBase(BaseModel):
    """Story Job Base"""
    theme: str


class StoryJobRes(BaseModel):
    """Story Job Response"""
    job_id: str
    status: str
    created_at: datetime
    story_id: Optional[int] = None
    completed_at: Optional[datetime] = None
    error: Optional[str] = None

    class Config:
        """Schema Config"""
        from_attributes = True

class StoryJobCreate(StoryJobBase):
    """Story Job Create"""































