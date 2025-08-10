from sqlalchemy import Column, Integer, String, DateTime, JSON
from sqlalchemy.sql import func
from .database import Base

class TestResult(Base):
    __tablename__ = 'test_results'

    id = Column(Integer, primary_key=True, index=True)
    batch_number = Column(String, index=True)
    product_serial_number = Column(String, unique=True, index=True)
    tester_id = Column(String)
    cell_id = Column(String)
    test_results = Column(JSON)  # Requires SQLite >= 3.9 or use TEXT with JSON serialization
    overall_status = Column(String)  # PASS / FAIL
    timestamp = Column(DateTime(timezone=True), server_default=func.now())