from typing import Any, List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from shared.database import get_db
from schemas.lineage import DataLineage, DataLineageCreate
from services import lineage_service

router = APIRouter()

@router.get("/{dataset_id}", response_model=List[DataLineage])
def read_dataset_lineage(dataset_id: int, db: Session = Depends(get_db)) -> Any:
    return lineage_service.get_lineage(db, dataset_id=dataset_id)

@router.post("/", response_model=DataLineage)
def create_lineage(lineage_in: DataLineageCreate, db: Session = Depends(get_db)) -> Any:
    return lineage_service.create_lineage_edge(db, lineage_in=lineage_in)
