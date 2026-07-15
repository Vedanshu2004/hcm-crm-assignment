
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from . import models
from .database import engine, SessionLocal
from .routers import hcp, interactions, chat

# create tables if they don't exist yet
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI-First HCP CRM")

# allow the React frontend (running on a different port) to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(hcp.router)
app.include_router(interactions.router)
app.include_router(chat.router)


@app.on_event("startup")
def seed_sample_data():
    """Add a couple of sample HCPs on first run, so the app is ready to demo."""
    db = SessionLocal()
    try:
        if db.query(models.HCP).count() == 0:
            sample_hcps = [
                models.HCP(name="Dr. Smith", specialty="Oncology", hospital="City Hospital"),
                models.HCP(name="Dr. Sharma", specialty="Cardiology", hospital="Apollo Clinic"),
                models.HCP(name="Dr. Mehta", specialty="Endocrinology", hospital="Fortis Hospital"),
            ]
            db.add_all(sample_hcps)
            db.commit()
    finally:
        db.close()


@app.get("/")
def root():
    return {"message": "AI-First HCP CRM backend is running"}
