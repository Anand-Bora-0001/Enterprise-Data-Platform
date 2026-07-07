from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.reporting import router as reporting_router

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from shared.database import engine, Base
from models import reporting

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Reporting Service", openapi_url="/api/v1/reporting/openapi.json")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(reporting_router, prefix="/api/v1/reporting", tags=["reporting"])

@app.get("/")
def root():
    return {"message": "Welcome to the Reporting Service"}
