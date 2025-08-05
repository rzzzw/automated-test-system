from fastapi import FastAPI
from app.testsim import run_tests

from fastapi import Depends
from sqlalchemy.orm import Session
from app import models, crud, database

from typing import List, Optional
from fastapi import Query
from app.models import TestResult

from app.schemas import TestResultResponse


app = FastAPI()
models.Base.metadata.create_all(bind=database.engine)

# DB dependency
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"message": "Automated Test System"}

@app.post("/run-tests/")
def run_device_tests(device_id: str, db: Session = Depends(get_db)):
    results = run_tests(device_id)
    crud.save_test_results(db, results)
    return {"device_id": device_id, "results": results}

@app.get("/results/", response_model=List[TestResultResponse])
def get_results(
    device_id: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    return crud.get_test_results(db, device_id)