from typing import Optional, Dict, Any
from pydantic import BaseModel
from datetime import datetime

class ReportBase(BaseModel):
    name: str
    description: Optional[str] = None
    configuration: Dict[str, Any]
    owner_id: int

class ReportCreate(ReportBase):
    pass

class Report(ReportBase):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True
