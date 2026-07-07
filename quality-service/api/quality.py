from typing import Any, List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from shared.database import get_db
from schemas.quality import ValidationRule, ValidationRuleCreate, QualityMetric, QualityMetricCreate
from services import quality_service

router = APIRouter()

@router.post("/rules", response_model=ValidationRule)
def create_validation_rule(rule_in: ValidationRuleCreate, db: Session = Depends(get_db)) -> Any:
    return quality_service.create_rule(db, rule_in=rule_in)

@router.get("/rules/{dataset_id}", response_model=List[ValidationRule])
def read_validation_rules(dataset_id: int, db: Session = Depends(get_db)) -> Any:
    return quality_service.get_rules(db, dataset_id=dataset_id)

@router.post("/metrics", response_model=QualityMetric)
def record_quality_metric(metric_in: QualityMetricCreate, db: Session = Depends(get_db)) -> Any:
    return quality_service.log_metric(db, metric_in=metric_in)

@router.get("/metrics/{dataset_id}", response_model=List[QualityMetric])
def read_quality_metrics(dataset_id: int, db: Session = Depends(get_db)) -> Any:
    return quality_service.get_metrics(db, dataset_id=dataset_id)
