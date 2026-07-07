from sqlalchemy.orm import Session
from models.metadata import TechnicalMetadata, BusinessMetadata
from schemas.metadata import TechnicalMetadataCreate, BusinessMetadataCreate
from typing import Optional

def get_technical_metadata(db: Session, dataset_id: int) -> Optional[TechnicalMetadata]:
    return db.query(TechnicalMetadata).filter(TechnicalMetadata.dataset_id == dataset_id).first()

def create_technical_metadata(db: Session, metadata_in: TechnicalMetadataCreate) -> TechnicalMetadata:
    db_obj = TechnicalMetadata(**metadata_in.model_dump())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def get_business_metadata(db: Session, dataset_id: int) -> Optional[BusinessMetadata]:
    return db.query(BusinessMetadata).filter(BusinessMetadata.dataset_id == dataset_id).first()

def create_business_metadata(db: Session, metadata_in: BusinessMetadataCreate) -> BusinessMetadata:
    db_obj = BusinessMetadata(**metadata_in.model_dump())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj
