"""This is the main file for the backend of the Choose Your Own Adventure API. 
    It sets up the FastAPI application and includes middleware for handling CORS
    (Cross-Origin Resource Sharing).
    The API allows users to create their own adventure stories."""

from fastapi import FastAPI # type: ignore
from fastapi.middleware.cors import CORSMiddleware # type: ignore

from core.config import settings
from routers import story, job
from db.database import create_tables

create_tables()

app = FastAPI(

    title="Choose Your Own Advanture API",
    description="AN API where you create your own adventure.",
    version= "1.0.0",
    docs_url="/docs",
    redoc_url="/redocs",

)


app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(story.router, prefix=settings.API_PREFIX)
app.include_router(job.router, prefix=settings.API_PREFIX)

if __name__ == "__main__":
    import uvicorn # type: ignore
    uvicorn.run( "main:app", host="localhost", port=8000, reload=True )





