from sqlalchemy.orm import Session
from models.quality import ValidationRule, QualityMetric
from schemas.quality import ValidationRuleCreate, QualityMetricCreate
from typing import List

def create_rule(db: Session, rule_in: ValidationRuleCreate) -> ValidationRule:
    db_obj = ValidationRule(**rule_in.model_dump())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def get_rules(db: Session, dataset_id: int) -> List[ValidationRule]:
    return db.query(ValidationRule).filter(ValidationRule.dataset_id == dataset_id).all()

def log_metric(db: Session, metric_in: QualityMetricCreate) -> QualityMetric:
    db_obj = QualityMetric(**metric_in.model_dump())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def get_metrics(db: Session, dataset_id: int) -> List[QualityMetric]:
    return db.query(QualityMetric).filter(QualityMetric.dataset_id == dataset_id).all()
