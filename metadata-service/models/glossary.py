from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
from models.metadata import Base

glossary_term_relationship = Table(
    "glossary_term_relationships",
    Base.metadata,
    Column("parent_term_id", Integer, ForeignKey("glossary_terms.id")),
    Column("child_term_id", Integer, ForeignKey("glossary_terms.id"))
)

class GlossaryCategory(Base):
    __tablename__ = "glossary_categories"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    description = Column(String)

class GlossaryTerm(Base):
    __tablename__ = "glossary_terms"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    definition = Column(String)
    category_id = Column(Integer, ForeignKey("glossary_categories.id"), nullable=True)
    owner_id = Column(Integer) # Refers to User ID
    status = Column(String, default="Draft") # Draft, Approved, Rejected
    
    category = relationship("GlossaryCategory")
    related_terms = relationship(
        "GlossaryTerm",
        secondary=glossary_term_relationship,
        primaryjoin=id==glossary_term_relationship.c.parent_term_id,
        secondaryjoin=id==glossary_term_relationship.c.child_term_id
    )
