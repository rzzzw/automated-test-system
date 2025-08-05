from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base

class TestResult(Base):
    __tablename__ = 'test_results'

    id = Column(Integer, primary_key=True, index=True)
    device_id = Column(String)
    test_name = Column(String)
    result = Column(String)
    timestamp = Column(String)
