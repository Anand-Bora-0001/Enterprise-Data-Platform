from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.analytics import router as analytics_router

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from shared.database import engine, Base
from models import analytics

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Analytics Service", openapi_url="/api/v1/analytics/openapi.json")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(analytics_router, prefix="/api/v1/analytics", tags=["analytics"])

@app.get("/")
def root():
    return {"message": "Welcome to the Analytics Service"}
