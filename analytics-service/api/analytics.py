from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from shared.database import get_db
from schemas.analytics import SavedQuery, SavedQueryCreate, QueryExecutionBase, QueryResult
from services import analytics_service

router = APIRouter()

@router.post("/saved", response_model=SavedQuery)
def create_saved_query(query_in: SavedQueryCreate, db: Session = Depends(get_db)) -> Any:
    return analytics_service.save_query(db, query_in=query_in)

@router.get("/saved/{user_id}", response_model=List[SavedQuery])
def read_saved_queries(user_id: int, db: Session = Depends(get_db)) -> Any:
    return analytics_service.get_saved_queries(db, user_id=user_id)

@router.post("/execute", response_model=QueryResult)
def execute_sql_query(query_in: QueryExecutionBase, db: Session = Depends(get_db)) -> Any:
    try:
        return analytics_service.execute_query(db, query_in=query_in)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
