from typing import Optional
from pydantic import BaseModel
from datetime import datetime

class SavedQueryBase(BaseModel):
    name: str
    description: Optional[str] = None
    query_sql: str
    owner_id: int

class SavedQueryCreate(SavedQueryBase):
    pass

class SavedQuery(SavedQueryBase):
    id: int
    class Config:
        from_attributes = True

class QueryExecutionBase(BaseModel):
    query_sql: str
    user_id: int

class QueryHistory(QueryExecutionBase):
    id: int
    execution_time: datetime
    duration_ms: int
    status: str
    error_message: Optional[str] = None
    class Config:
        from_attributes = True

class QueryResult(BaseModel):
    columns: list[str]
    rows: list[dict]
    execution_time_ms: int
