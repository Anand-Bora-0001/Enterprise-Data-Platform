from sqlalchemy.orm import Session
from models.reporting import Report
from schemas.reporting import ReportCreate
from typing import List

def create_report(db: Session, report_in: ReportCreate) -> Report:
    db_obj = Report(**report_in.model_dump())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def get_reports(db: Session, user_id: int) -> List[Report]:
    return db.query(Report).filter(Report.owner_id == user_id).all()
