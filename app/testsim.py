import random

# def run_tests_for_product(product_serial_number: str, enabled_tests: list) -> dict:
#     results = {}
#     for test in enabled_tests:
#         value = round(random.uniform(0, 5), 2)
#         if test == "voltage_test":
#             status = "PASS" if 3.0 <= value <= 3.6 else "FAIL"
#         elif test == "current_test":
#             status = "PASS" if 0.4 <= value <= 0.6 else "FAIL"
#         elif test == "resistance_test":
#             status = "PASS" if 9 <= value <= 11 else "FAIL"
#         else:
#             status = "PASS" if value >= 2.5 else "FAIL"
#
#         results[test] = {
#             "value": value,
#             "status": status
#         }
#     return results

def run_single_product_test(test_flow: list) -> dict:
    """
    Simulates running test items on a single product.
    Returns:
        - test_results: Dict of {test_item: "PASS"/"FAIL"}
        - overall_status: "PASS" if all items pass, otherwise "FAIL"
    """
    test_results = {}
    for item in test_flow:
        # Simulate pass/fail with 90% pass rate
        result = "PASS" if random.random() < 0.9 else "FAIL"
        test_results[item] = result

    overall_status = "PASS" if all(r == "PASS" for r in test_results.values()) else "FAIL"
    return {
        "test_results": test_results,
        "overall_status": overall_status
    }