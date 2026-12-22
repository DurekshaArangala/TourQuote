
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.db.database import init_db, SessionLocal
from app.db.seed import seed_database

from app.api.agency_routes import router as agency_router
from app.api.quote_routes import router as quote_router
from app.api.qa_routes import router as qa_router

@asynccontextmanager
async def lifespan(app: FastAPI):

    init_db()

    db = SessionLocal()

    try:
        seed_database(db)
    finally:
        db.close()

    yield

app = FastAPI(
    title="TourQuote",
    description="Multi-Agency Tour Quote and Q&A Assistant",
    version="1.0.0",
    lifespan=lifespan
)

# Register API routes
app.include_router(agency_router)
app.include_router(quote_router)
app.include_router(qa_router)

@app.get("/")
def home():

    return {
        "message": "Welcome to TourQuote",
        "status": "running"
    }

@app.get("/health")
def health():

    return {
        "status": "healthy"
    }