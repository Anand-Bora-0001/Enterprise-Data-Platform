from sqlalchemy import Column, Integer, String, Float, ForeignKey, Table, DateTime
from sqlalchemy.orm import relationship
import sys
import os
from datetime import datetime

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from shared.database import Base

dataset_tag_table = Table(
    "dataset_tag",
    Base.metadata,
    Column("dataset_id", Integer, ForeignKey("datasets.id")),
    Column("tag_id", Integer, ForeignKey("tags.id"))
)

class Domain(Base):
    __tablename__ = "domains"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    description = Column(String)

class Tag(Base):
    __tablename__ = "tags"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)

class Dataset(Base):
    __tablename__ = "datasets"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    description = Column(String)
    domain_id = Column(Integer, ForeignKey("domains.id"), nullable=True)
    owner_id = Column(Integer, nullable=False) # Refers to User ID
    health_score = Column(Float, default=100.0)
    classification = Column(String, default="Public")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    domain = relationship("Domain")
    tags = relationship("Tag", secondary=dataset_tag_table)
