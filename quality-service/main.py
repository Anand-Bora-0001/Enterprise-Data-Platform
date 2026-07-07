from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.quality import router as quality_router

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from shared.database import engine, Base
from models import quality

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Quality Service", openapi_url="/api/v1/quality/openapi.json")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(quality_router, prefix="/api/v1/quality", tags=["quality"])

@app.get("/")
def root():
    return {"message": "Welcome to the Data Quality Service"}
