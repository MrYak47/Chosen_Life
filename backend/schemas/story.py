"""Schema to set the type of data returned story"""
from typing import List, Optional, Dict
from pydantic import BaseModel
from datetime import datetime



class StoryOptScma(BaseModel):
    """Story Options Schema"""
    text: str
    node_id: Optional[int] = None


class NodeBase(BaseModel):
    """Story Node Base"""
    content: str
    is_ending: bool = False
    is_winning_ending: bool = False


class CompleteStoryNodeRes(NodeBase):
    """Complete Story Node Response"""
    id: int
    options: List[StoryOptScma] = []

    class Config:
        """Schema Config"""
        from_attributes = True


class StoryBase(BaseModel):
    """Story Base"""
    title: str
    session_id: Optional[str] = None

    class Config:
        """Schema Config"""
        from_attributes = True


class CreateStryReq(BaseModel):
    """Create Story Request"""
    theme: str

class CompleteStryRes(StoryBase):
    """Complete Story Response"""
    id: int
    created_at: datetime
    root_node: CompleteStoryNodeRes
    all_nodes: Dict[int, CompleteStoryNodeRes]

    class Config:
        """Schema Config"""
        from_attributes = True





