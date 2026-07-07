from sqlalchemy.orm import Session
from models.analytics import SavedQuery, QueryHistory
from schemas.analytics import SavedQueryCreate, QueryExecutionBase, QueryResult
from typing import List
import time

def save_query(db: Session, query_in: SavedQueryCreate) -> SavedQuery:
    db_obj = SavedQuery(**query_in.model_dump())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def get_saved_queries(db: Session, user_id: int) -> List[SavedQuery]:
    return db.query(SavedQuery).filter(SavedQuery.owner_id == user_id).all()

def execute_query(db: Session, query_in: QueryExecutionBase) -> QueryResult:
    start_time = time.time()
    try:
        # VERY basic mock implementation - DO NOT execute arbitrary SQL on prod DB like this.
        # This should connect to a read-replica or DuckDB instance in a real scenario.
        result_proxy = db.execute(query_in.query_sql)
        columns = result_proxy.keys()
        rows = [dict(zip(columns, row)) for row in result_proxy.fetchall()]
        
        duration_ms = int((time.time() - start_time) * 1000)
        
        # Log History
        hist = QueryHistory(
            query_sql=query_in.query_sql,
            user_id=query_in.user_id,
            duration_ms=duration_ms,
            status="SUCCESS"
        )
        db.add(hist)
        db.commit()
        
        return QueryResult(columns=list(columns), rows=rows, execution_time_ms=duration_ms)
        
    except Exception as e:
        duration_ms = int((time.time() - start_time) * 1000)
        hist = QueryHistory(
            query_sql=query_in.query_sql,
            user_id=query_in.user_id,
            duration_ms=duration_ms,
            status="FAILED",
            error_message=str(e)
        )
        db.add(hist)
        db.commit()
        raise e
