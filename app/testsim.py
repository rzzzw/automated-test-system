import random
from datetime import datetime

def voltage_test():
    return random.choice(["Pass", "Fail"])

def current_test():
    return random.choice(["Pass", "Fail"])

def temperature_test():
    return random.choice(["Pass", "Fail"])

def functional_test():
    return random.choice(["Pass", "Fail"])

def visual_inspection():
    return random.choice(["Pass", "Fail"])

TEST_FUNCTIONS = {
    "Voltage Test": voltage_test,
    "Current Test": current_test,
    "Temperature Test": temperature_test,
    "Functional Test": functional_test,
    "Visual Inspection": visual_inspection
}

def run_tests_for_batch(batch_number, tester_id, enabled_tests, num_products=None):
    # If num_products is not specified, randomly choose between 5 and 10
    if num_products is None:
        num_products = random.randint(5, 10)

    results = []
    for i in range(num_products):
        product_serial_number = f"{batch_number}-P{i+1:03d}"
        for test_name in enabled_tests:
            test_func = TEST_FUNCTIONS.get(test_name)
            if test_func:
                results.append({
                    "batch_number": batch_number,
                    "product_serial_number": product_serial_number,
                    "tester_id": tester_id,
                    "test_name": test_name,
                    "result": test_func(),
                    "timestamp": datetime.now().isoformat()
                })
    return results