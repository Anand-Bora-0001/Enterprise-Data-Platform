from sqlalchemy.orm import Session
from models.glossary import GlossaryTerm, GlossaryCategory
from schemas.glossary import GlossaryTermCreate
from typing import List

def get_terms(db: Session, skip: int = 0, limit: int = 100) -> List[GlossaryTerm]:
    return db.query(GlossaryTerm).offset(skip).limit(limit).all()

def create_term(db: Session, term_in: GlossaryTermCreate) -> GlossaryTerm:
    db_obj = GlossaryTerm(**term_in.model_dump())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj
