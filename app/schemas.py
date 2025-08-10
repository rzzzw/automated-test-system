from pydantic import BaseModel
from datetime import datetime
from typing import Dict, Any

class TestResultBase(BaseModel):
    batch_number: str
    product_serial_number: str
    tester_id: str
    cell_id: str
    test_results: Dict[str, str]  # e.g., {"voltage_test": "PASS", "current_test": "FAIL"}
    overall_status: str  # "PASS" or "FAIL"

class TestResultCreate(TestResultBase):
    pass  # same as base when creating

class TestResult(TestResultBase):
    id: int
    timestamp: datetime

    class Config:
        orm_mode = True  # 👈 tells Pydantic to work with SQLAlchemy models