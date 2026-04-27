# app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.services.db_service import init_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize database on startup
    await init_db()
    yield

app = FastAPI(
    title="NutriSense AI",
    description="A smart food choice assistant.",
    version="1.0.0",
    lifespan=lifespan
)

# Enable CORS for local development and potential Cloud Run domain
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Should be tightened in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Welcome to NutriSense AI API"}

from app.routes import meals, suggestions

app.include_router(meals.router)
app.include_router(suggestions.router)
