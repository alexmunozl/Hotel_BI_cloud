from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.db import Base, engine, SessionLocal
from app.seed import ensure_seed_data
from app.routers import auth, uploads, datasets, reports

app = FastAPI(title="Hotel BI Backend", version="0.4.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)
with SessionLocal() as db:
    ensure_seed_data(db)

app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(uploads.router, prefix="/api/uploads", tags=["uploads"])
app.include_router(datasets.router, prefix="/api/datasets", tags=["datasets"])
app.include_router(reports.router, prefix="/api/reports", tags=["reports"])
