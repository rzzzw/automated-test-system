from sqlalchemy.orm import Session
from app import models, schemas
from datetime import datetime

def save_test_results(
    db: Session,
    batch_number: str,
    product_serial_number: str,
    tester_id: str,
    results: dict,
    overall_status: str,
    cell_id: str = "cell_1",  # can replace this with actual dynamic cell ID if needed
):
    db_result = models.TestResult(
        batch_number=batch_number,
        product_serial_number=product_serial_number,
        tester_id=tester_id,
        cell_id=cell_id,
        test_results=results,
        overall_status=overall_status,
        timestamp=datetime.utcnow()
    )
    db.add(db_result)
    db.commit()
    db.refresh(db_result)
    return db_result

def get_test_results(db: Session, tester_id: str = None):
    query = db.query(models.TestResult)
    if tester_id:
        query = query.filter(models.TestResult.tester_id == tester_id)
    return query.order_by(models.TestResult.timestamp.desc()).all()

def count_test_results(db: Session, batch_number: str) -> int:
    """
    Count how many test results exist for a given batch_number.
    Used to generate the next product_serial_number automatically.
    """
    return db.query(models.TestResult).filter(models.TestResult.batch_number == batch_number).count()
