import random
from datetime import datetime

def functional_test_1():
    return random.choice(["Pass", "Fail"])

def functional_test_2():
    return random.choice(["Pass", "Fail"])

def run_tests(device_id):
    tests = [functional_test_1, functional_test_2]
    results = []
    for test in tests:
        results.append({
            "device_id": device_id,
            "test_name": test.__name__,
            "result": test(),
            "timestamp": datetime.now().isoformat()
        })
    return results
