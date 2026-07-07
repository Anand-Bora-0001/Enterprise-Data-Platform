from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.datasets import router as datasets_router
from api.lineage import router as lineage_router

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from shared.database import engine, Base
from models import catalog

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Catalog Service", openapi_url="/api/v1/catalog/openapi.json")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(datasets_router, prefix="/api/v1/datasets", tags=["datasets"])
app.include_router(lineage_router, prefix="/api/v1/lineage", tags=["lineage"])

@app.get("/")
def root():
    return {"message": "Welcome to the Catalog Service"}
