from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel

from app.testsim import run_tests_for_batch  #, run_tests
from app import models, crud, database
# from app.models import TestResult
from app.schemas import TestResultResponse



# Initialize FastAPI
app = FastAPI()
models.Base.metadata.create_all(bind=database.engine)

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# DB dependency
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

batch_config_map = {}

# Schema and endpoint for test config
class TestConfig(BaseModel):
    batch_number: str
    tester_id: str
    cell_id: str  # Can be included as metadata
    test_program: str
    enabled_tests: List[str]


@app.get("/")
def read_root():
    return {"message": "Automated Test System"}

@app.post("/test-config")
def set_test_config(config: TestConfig):
    print(f"[LOG] Received config for batch: {config.batch_number}")
    batch_config_map[config.batch_number] = config
    return {"message": "Configuration received"}

@app.post("/run-tests/")
def run_tests_for_product(product_serial_number: str, batch_number: str, tester_id: str, db: Session = Depends(get_db)):
    config = batch_config_map.get(batch_number)
    if not config:
        raise HTTPException(status_code=404, detail=f"No config found for batch {batch_number}")

    enabled_tests = config["enabled_tests"]

    print(f"[RUNNING TEST] Product: {product_serial_number}, Batch: {batch_number}, tester: {tester_id}")

    results = run_tests(product_serial_number, enabled_tests)

    crud.save_test_results(
        db,
        batch_number=batch_number,
        product_serial_number=product_serial_number,
        tester_id=tester_id,
        results=results
    )

    return {"product_serial_number": product_serial_number, "results": results}

@app.get("/run-tests/{batch_number}")
def run_tests(batch_number: str):
    config = batch_config_map.get(batch_number)
    if not config:
        raise HTTPException(status_code=404, detail="Batch config not found")

    # Simulate test for N products (e.g., 5)
    results = run_tests_for_batch(
        batch_number=batch_number,
        tester_id=config.tester_id,
        enabled_tests=config.enabled_tests,
    )
    return results
@app.get("/results/", response_model=List[TestResultResponse])
def get_results(
    tester_id: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    return crud.get_test_results(db, tester_id)


# @app.post("/test-config")
# def receive_test_config(config: TestConfig):
#     try:
#         results = run_tests_for_batch(
#             batch_number=config.batch_number,
#             tester_id=config.tester_id,
#             enabled_tests=config.enabled_tests
#         )
#         print(f"Received configuration for batch: {config.batch_number}")
#         for r in results:
#             print(r)
#         return {"message": "Configuration received and test run completed", "results": results}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))


