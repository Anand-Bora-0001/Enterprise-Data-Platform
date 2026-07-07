from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.metadata import router as metadata_router
from api.glossary import router as glossary_router

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from shared.database import engine, Base
from models import metadata

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Metadata Service", openapi_url="/api/v1/metadata/openapi.json")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(metadata_router, prefix="/api/v1/metadata", tags=["metadata"])
app.include_router(glossary_router, prefix="/api/v1/glossary", tags=["glossary"])

@app.get("/")
def root():
    return {"message": "Welcome to the Metadata Service"}
