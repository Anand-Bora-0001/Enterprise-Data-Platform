from typing import Optional
from pydantic import BaseModel
from datetime import datetime

class ValidationRuleBase(BaseModel):
    dataset_id: int
    column_name: str
    rule_type: str
    parameters: Optional[str] = None
    is_active: bool = True

class ValidationRuleCreate(ValidationRuleBase):
    pass

class ValidationRule(ValidationRuleBase):
    id: int
    class Config:
        from_attributes = True

class QualityMetricBase(BaseModel):
    dataset_id: int
    rule_id: int
    records_scanned: int
    records_failed: int
    passed: bool

class QualityMetricCreate(QualityMetricBase):
    pass

class QualityMetric(QualityMetricBase):
    id: int
    execution_time: datetime
    class Config:
        from_attributes = True
