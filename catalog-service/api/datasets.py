from typing import Any, List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from shared.database import get_db
from schemas.catalog import Dataset, DatasetCreate
from services import catalog_service

router = APIRouter()

@router.get("/", response_model=List[Dataset])
def read_datasets(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)) -> Any:
    return catalog_service.get_datasets(db, skip=skip, limit=limit)

@router.post("/", response_model=Dataset)
def create_dataset(dataset_in: DatasetCreate, db: Session = Depends(get_db)) -> Any:
    return catalog_service.create_dataset(db, dataset_in=dataset_in)
