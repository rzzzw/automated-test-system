from sqlalchemy.orm import Session
from app import models

def save_test_results(db: Session, results: list):
    for result in results:
        db_result = models.TestResult(**result)
        db.add(db_result)
    db.commit()

def get_test_results(db: Session, tester_id: str = None):
    if tester_id:
        return db.query(models.TestResult).filter(models.TestResult.tester_id == tester_id).all()
    return db.query(models.TestResult).all()