from pydantic import BaseModel
from datetime import datetime

class TestResultResponse(BaseModel):
    id: int
    device_id: str
    test_name: str
    result: str
    timestamp: datetime

    class Config:
        orm_mode = True  # 👈 tells Pydantic to work with SQLAlchemy models