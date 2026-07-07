from typing import Optional, List
from pydantic import BaseModel
from datetime import datetime

class TagBase(BaseModel):
    name: str

class TagCreate(TagBase):
    pass

class Tag(TagBase):
    id: int
    class Config:
        from_attributes = True

class DomainBase(BaseModel):
    name: str
    description: Optional[str] = None

class DomainCreate(DomainBase):
    pass

class Domain(DomainBase):
    id: int
    class Config:
        from_attributes = True

class DatasetBase(BaseModel):
    name: str
    description: Optional[str] = None
    domain_id: Optional[int] = None
    owner_id: int
    classification: str = "Public"

class DatasetCreate(DatasetBase):
    tag_ids: Optional[List[int]] = []

class Dataset(DatasetBase):
    id: int
    health_score: float
    created_at: datetime
    updated_at: datetime
    domain: Optional[Domain] = None
    tags: List[Tag] = []

    class Config:
        from_attributes = True
