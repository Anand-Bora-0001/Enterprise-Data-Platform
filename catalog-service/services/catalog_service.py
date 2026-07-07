from sqlalchemy.orm import Session
from typing import List, Optional
from models.catalog import Dataset, Tag, Domain
from schemas.catalog import DatasetCreate

def get_datasets(db: Session, skip: int = 0, limit: int = 100) -> List[Dataset]:
    return db.query(Dataset).offset(skip).limit(limit).all()

def create_dataset(db: Session, dataset_in: DatasetCreate) -> Dataset:
    db_obj = Dataset(
        name=dataset_in.name,
        description=dataset_in.description,
        domain_id=dataset_in.domain_id,
        owner_id=dataset_in.owner_id,
        classification=dataset_in.classification
    )
    
    if dataset_in.tag_ids:
        tags = db.query(Tag).filter(Tag.id.in_(dataset_in.tag_ids)).all()
        db_obj.tags = tags

    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj
