from sqlalchemy.orm import Session
from app import models

def save_test_results(db: Session, results: list):
    for result in results:
        db_result = models.TestResult(**result)
        db.add(db_result)
    db.commit()

def get_test_results(db: Session, device_id: str = None):
    if device_id:
        return db.query(models.TestResult).filter(models.TestResult.device_id == device_id).all()
    return db.query(models.TestResult).all()