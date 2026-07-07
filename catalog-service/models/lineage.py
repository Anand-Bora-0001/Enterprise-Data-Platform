from sqlalchemy import Column, Integer, String, ForeignKey
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from shared.database import Base

class DataLineage(Base):
    __tablename__ = "data_lineage"
    id = Column(Integer, primary_key=True, index=True)
    source_dataset_id = Column(Integer, ForeignKey("datasets.id"), nullable=False)
    target_dataset_id = Column(Integer, ForeignKey("datasets.id"), nullable=False)
    transformation_logic = Column(String) # e.g., SQL query or ETL script reference
    job_id = Column(String) # Airflow DAG or ETL job ID
