from typing import Any, List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from shared.database import get_db
from schemas.reporting import Report, ReportCreate
from services import reporting_service

router = APIRouter()

@router.post("/", response_model=Report)
def create_dashboard_report(report_in: ReportCreate, db: Session = Depends(get_db)) -> Any:
    return reporting_service.create_report(db, report_in=report_in)

@router.get("/{user_id}", response_model=List[Report])
def read_dashboard_reports(user_id: int, db: Session = Depends(get_db)) -> Any:
    return reporting_service.get_reports(db, user_id=user_id)
