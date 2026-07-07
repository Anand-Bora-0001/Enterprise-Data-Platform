from sqlalchemy.orm import Session
from models.lineage import DataLineage
from schemas.lineage import DataLineageCreate
from typing import List

def get_lineage(db: Session, dataset_id: int) -> List[DataLineage]:
    # Returns both upstream and downstream lineage
    return db.query(DataLineage).filter(
        (DataLineage.source_dataset_id == dataset_id) | 
        (DataLineage.target_dataset_id == dataset_id)
    ).all()

def create_lineage_edge(db: Session, lineage_in: DataLineageCreate) -> DataLineage:
    db_obj = DataLineage(**lineage_in.model_dump())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj
