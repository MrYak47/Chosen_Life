"""The routing to connect sessions in the backend """
import uuid
from typing import Optional
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, Cookie, Response, BackgroundTasks
from sqlalchemy.orm import Session
from sqlalchemy.exc import DatabaseError

from db.database import get_db, SESSIONLOCAL
from models.story import Story, StoryNode
from models.job import StoryJob
from schemas.story import CreateStryReq, CompleteStoryNodeRes, CompleteStryRes, StoryOptScma
from schemas.job import StoryJobRes
from core.story_gen import StoryGen



router = APIRouter(
    prefix= "/stories",
    tags=["stories"]
)

def get_session_id(session_id: Optional[str] = Cookie(None)):
    """Starts the session to identify with the users' browser"""
    if not session_id:
        session_id = str(uuid.uuid4())
    return session_id



@router.post("/create", response_model=StoryJobRes)
def create_story(
    request: CreateStryReq,
    background_task: BackgroundTasks,
    response: Response,
    session_id: str = Depends(get_session_id),
    db: Session = Depends(get_db)
):
    """This function is to create the chosen theme for the job"""
    response.set_cookie(key="session_id", value=session_id, httponly=True)

    job_id = str(uuid.uuid4())

    job = StoryJob(
        job_id= job_id,
        session_id= session_id,
        theme= request.theme,
        status="pending",
        created_at=datetime.now(),
        completed_at=datetime.now()
    )
    db.add(job)
    db.commit()

    background_task.add_task(
        generate_story_task,
        job_id = job_id,
        theme = request.theme,
        session_id= session_id
    )


    return job

def generate_story_task(job_id:str, theme: str, session_id: str):
    """This generates the story."""
    db= SESSIONLOCAL()

    try:
        job = db.query(StoryJob).filter(StoryJob.job_id == job_id).first()

        if not job:
            return
        
        
        try:
            job.status ="processing"
            db.commit()

            story = StoryGen.gen_story(db, session_id, theme)
            
            job.story_id = story.id
            job.status = "complete"
            job.completed_at = datetime.now()
            db.commit()

        except DatabaseError as e:
            job.status = "failed"
            job.completed_at = datetime.now()
            job.error = str(e)
            db.commit()


    finally:
        db.close()

@router.get("/{story_id}/complete", response_model=CompleteStryRes)
def get_complete_story(story_id: int, db: Session= Depends(get_db)):
    """Retrieve the story from the Database"""
    story= db.query(Story).filter(Story.id == story_id).first()

    if not story:
        raise HTTPException(status_code=404, detail="Story not found")

    return story

def build_complete_storytree(db: Session, story: Story) -> CompleteStryRes:
    """Turn the story from db into a readable format"""
    # Fetch all nodes for this story
    nodes = db.query(StoryNode).filter(StoryNode.story_id == story.id).all()

    # Find root node
    root_node = next((node for node in nodes if node.is_root), None)

    # Build all_nodes dict: convert each StoryNode to CompleteStoryNodeRes
    all_nodes = {}
    for node in nodes:
        options = [
            StoryOptScma(**opt) if isinstance(opt, dict) else opt
            for opt in (node.options or [])
        ]
        all_nodes[node.id] = CompleteStoryNodeRes(
            id=node.id,
            content=node.content,
            is_ending=node.is_ending,
            is_winning_ending=node.is_winning,
            options=options
        )

    # Build root_node response
    root_node_res = all_nodes.get(root_node.id) if root_node else None

    return CompleteStryRes(
        id=story.id,
        title=story.title,
        session_id=story.session_id,
        created_at=story.created_at,
        root_node=root_node_res,
        all_nodes=all_nodes
    )











