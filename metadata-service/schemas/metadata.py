from typing import Optional, List, Any, Dict
from pydantic import BaseModel

class TechnicalMetadataBase(BaseModel):
    dataset_id: int
    schema_version: Optional[str] = "1.0"
    file_format: Optional[str] = None
    size_bytes: Optional[int] = 0
    record_count: Optional[int] = 0
    columns_info: Optional[List[Dict[str, Any]]] = []

class TechnicalMetadataCreate(TechnicalMetadataBase):
    pass

class TechnicalMetadata(TechnicalMetadataBase):
    id: int
    class Config:
        from_attributes = True

class BusinessMetadataBase(BaseModel):
    dataset_id: int
    business_description: Optional[str] = None
    data_steward_id: Optional[int] = None
    compliance_tags: Optional[List[str]] = []

class BusinessMetadataCreate(BusinessMetadataBase):
    pass

class BusinessMetadata(BusinessMetadataBase):
    id: int
    class Config:
        from_attributes = True
