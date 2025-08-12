from fastapi import FastAPI, Depends, HTTPException, Query, APIRouter
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel
from typing import Dict, List
from collections import defaultdict

# from app.testsim import run_tests_for_batch  #, run_tests
# from app.testsim import run_tests_for_product
from app.testsim import run_single_product_test
from app import models, crud, database, schemas
# from app.models import TestResult
from app.schemas import TestResultBase

import random

# Initialize FastAPI
app = FastAPI()

# Create database tables
models.Base.metadata.create_all(bind=database.engine)

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# # DB dependency
# def get_db():
#     db = database.SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# Assume 3 testers in the system
AVAILABLE_TESTERS = ["tester1", "tester2", "tester3"]
TEST_CELLS_PER_TESTER = 4

# Store test configs by batch number
batch_config_map = {}

# ------------------------
# Schemas
# ------------------------
class TestConfig(BaseModel):
    batch_number: str
    tester_id: str
    num_products: int # NEW: number of products to test in this batch
    # cell_id: str  # Can be included as metadata
    # test_program: str
    enabled_tests: List[str]


class RunBatchRequest(BaseModel):
    batch_number: str


# ------------------------
# Routes
# ------------------------
@app.get("/")
def read_root():
    return {"message": "Automated Test System"}

@app.post("/test-config")
def set_test_config(config: TestConfig):
    if config.tester_id not in AVAILABLE_TESTERS:
        raise HTTPException(status_code=400, detail="Invalid tester selected")

    batch_config_map[config.batch_number] = config
    print(f"[CONFIG SET] Batch {config.batch_number} by {config.tester_id}")
    return {"message": "Configuration received"}

@app.post("/run-tests/")
def run_tests_individual(
    # product_serial_number: str,
    batch_number: str,
    tester_id: str,
    db: Session = Depends(database.get_db)
):
    config = batch_config_map.get(batch_number)
    if not config:
        raise HTTPException(status_code=404, detail="No config found for batch")

    enabled_tests = config.enabled_tests
    num_existing = crud.count_test_results(db, batch_number)
    product_serial_number = f"{batch_number}-PROD{num_existing + 1:04}"

    cell_id = f"cell-{random.randint(1, TEST_CELLS_PER_TESTER)}"

    print(f"[RUN] {product_serial_number} | Batch: {batch_number} | Tester: {tester_id} | Cell: {cell_id}")

    results = run_single_product_test(enabled_tests)

    overall_status = "PASS" if all(r["status"] == "PASS" for r in results.values()) else "FAIL"

    crud.save_test_results(
        db=db,
        batch_number=batch_number,
        product_serial_number=product_serial_number,
        tester_id=tester_id,
        cell_id=cell_id,
        results=results,
        overall_status=overall_status
    )

    return {
        "product_serial_number": product_serial_number,
        "cell_id": cell_id,
        "overall_status": overall_status,
        "results": results
    }

@app.post("/run-tests/batch")
def run_tests_batch(request: RunBatchRequest, db: Session = Depends(database.get_db)):
    batch_number = request.batch_number
    config = batch_config_map.get(batch_number)
    if not config:
        raise HTTPException(status_code=404, detail="Batch config not found")

    tester_id = config.tester_id
    enabled_tests = config.enabled_tests
    num_products = config.num_products

    batch_results = []

    for i in range(1, num_products + 1):
        product_serial_number = f"{batch_number}-PROD{i:04}"
        cell_id = f"cell-{random.randint(1, TEST_CELLS_PER_TESTER)}"
        print(f"[RUN BATCH] {product_serial_number} on {cell_id}")

        # results = run_tests_for_product(product_serial_number, enabled_tests)
        results = run_single_product_test(enabled_tests)
        print("[DEBUG] run_single_product_test output:", results)

        # for k, v in results.items():
        #     print(f"[DEBUG] key: {k}, value: {v}")
        # print("[DEBUG] flow_result:", results['test_results'], "[DEBUG] overall_result:", results['overall_status'])
        # overall_status = "PASS" if all(r["status"] == "PASS" for r in results.values()) else "FAIL"

        crud.save_test_results(
            db=db,
            batch_number=batch_number,
            product_serial_number=product_serial_number,
            tester_id=tester_id,
            cell_id=cell_id,
            results=results['test_results'],
            overall_status=results['overall_status']
        )

        batch_results.append({
            "batch_number": batch_number,
            "product_serial_number": product_serial_number,
            "tester_id": tester_id,
            "cell_id": cell_id,
            "overall_status": results['overall_status'],
            "results": results['test_results']
        })

    return batch_results

@app.get("/results/", response_model=List[TestResultBase])
def get_results(
    tester_id: Optional[str] = Query(None),
    db: Session = Depends(database.get_db)
):
    return crud.get_test_results(db, tester_id)

# Simulating in-memory store for demo
batch_results: Dict[str, List[dict]] = {}

@app.get("/get_batch_results/{batch_id}")
def get_batch_results(batch_id: str):
    return batch_results.get(batch_id, [])

@app.post("/update_product_result/{batch_id}")
def update_product_result(batch_id: str, product_data: dict):
    if batch_id not in batch_results:
        batch_results[batch_id] = []
    batch_results[batch_id].append(product_data)
    return {"status": "updated"}


