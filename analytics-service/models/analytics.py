from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean
import sys
import os
from datetime import datetime

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from shared.database import Base

class SavedQuery(Base):
    __tablename__ = "saved_queries"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    description = Column(String)
    query_sql = Column(String, nullable=False)
    owner_id = Column(Integer, nullable=False) # Refers to User ID

class QueryHistory(Base):
    __tablename__ = "query_history"
    id = Column(Integer, primary_key=True, index=True)
    query_sql = Column(String, nullable=False)
    user_id = Column(Integer, nullable=False) # Refers to User ID
    execution_time = Column(DateTime, default=datetime.utcnow)
    duration_ms = Column(Integer, nullable=False)
    status = Column(String, nullable=False) # SUCCESS or FAILED
    error_message = Column(String)
