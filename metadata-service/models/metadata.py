from sqlalchemy import Column, Integer, String, ForeignKey, JSON
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from shared.database import Base

class TechnicalMetadata(Base):
    __tablename__ = "technical_metadata"
    id = Column(Integer, primary_key=True, index=True)
    dataset_id = Column(Integer, index=True, nullable=False) # Refers to Dataset ID
    schema_version = Column(String)
    file_format = Column(String)
    size_bytes = Column(Integer)
    record_count = Column(Integer)
    columns_info = Column(JSON) # Stores schema details

class BusinessMetadata(Base):
    __tablename__ = "business_metadata"
    id = Column(Integer, primary_key=True, index=True)
    dataset_id = Column(Integer, index=True, nullable=False, unique=True) # Refers to Dataset ID
    business_description = Column(String)
    data_steward_id = Column(Integer) # Refers to User ID
    compliance_tags = Column(JSON) # e.g., ["PII", "GDPR"]
