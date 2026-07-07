from typing import Any, List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from shared.database import get_db
from schemas.glossary import GlossaryTerm, GlossaryTermCreate
from services import glossary_service

router = APIRouter()

@router.get("/", response_model=List[GlossaryTerm])
def read_terms(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)) -> Any:
    return glossary_service.get_terms(db, skip=skip, limit=limit)

@router.post("/", response_model=GlossaryTerm)
def create_term(term_in: GlossaryTermCreate, db: Session = Depends(get_db)) -> Any:
    return glossary_service.create_term(db, term_in=term_in)
