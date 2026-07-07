from sqlalchemy import Column, Integer, String, Float, ForeignKey, Boolean, DateTime
import sys
import os
from datetime import datetime

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from shared.database import Base

class ValidationRule(Base):
    __tablename__ = "validation_rules"
    id = Column(Integer, primary_key=True, index=True)
    dataset_id = Column(Integer, index=True, nullable=False)
    column_name = Column(String, nullable=False)
    rule_type = Column(String, nullable=False) # e.g. "not_null", "unique", "range", "regex", "freshness"
    parameters = Column(String, nullable=True) # JSON string representation for params (e.g. {"min": 0, "max": 100})
    is_active = Column(Boolean, default=True)

class QualityMetric(Base):
    __tablename__ = "quality_metrics"
    id = Column(Integer, primary_key=True, index=True)
    dataset_id = Column(Integer, index=True, nullable=False)
    rule_id = Column(Integer, ForeignKey("validation_rules.id"), nullable=False)
    execution_time = Column(DateTime, default=datetime.utcnow)
    records_scanned = Column(Integer, nullable=False)
    records_failed = Column(Integer, nullable=False)
    passed = Column(Boolean, nullable=False)
