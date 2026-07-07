from typing import Optional
from pydantic import BaseModel

class DataLineageBase(BaseModel):
    source_dataset_id: int
    target_dataset_id: int
    transformation_logic: Optional[str] = None
    job_id: Optional[str] = None

class DataLineageCreate(DataLineageBase):
    pass

class DataLineage(DataLineageBase):
    id: int
    class Config:
        from_attributes = True
