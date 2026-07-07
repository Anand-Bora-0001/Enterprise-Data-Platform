from typing import Any
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from shared.database import get_db
from schemas.metadata import TechnicalMetadata, TechnicalMetadataCreate, BusinessMetadata, BusinessMetadataCreate
from services import metadata_service

router = APIRouter()

@router.post("/technical", response_model=TechnicalMetadata)
def create_tech_metadata(metadata_in: TechnicalMetadataCreate, db: Session = Depends(get_db)) -> Any:
    return metadata_service.create_technical_metadata(db, metadata_in=metadata_in)

@router.get("/technical/{dataset_id}", response_model=TechnicalMetadata)
def get_tech_metadata(dataset_id: int, db: Session = Depends(get_db)) -> Any:
    meta = metadata_service.get_technical_metadata(db, dataset_id=dataset_id)
    if not meta:
        raise HTTPException(status_code=404, detail="Metadata not found")
    return meta

@router.post("/business", response_model=BusinessMetadata)
def create_biz_metadata(metadata_in: BusinessMetadataCreate, db: Session = Depends(get_db)) -> Any:
    return metadata_service.create_business_metadata(db, metadata_in=metadata_in)

@router.get("/business/{dataset_id}", response_model=BusinessMetadata)
def get_biz_metadata(dataset_id: int, db: Session = Depends(get_db)) -> Any:
    meta = metadata_service.get_business_metadata(db, dataset_id=dataset_id)
    if not meta:
        raise HTTPException(status_code=404, detail="Metadata not found")
    return meta
