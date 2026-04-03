from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers import auth, records, summary

# Create the database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Finance Tracking API",
    description="A Python-powered finance tracking system backend.",
    version="1.0.0"
)

# Allow CORS for potential frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Finance Tracking API"}

# Include routers
app.include_router(auth.router)
app.include_router(records.router)
app.include_router(summary.router)
