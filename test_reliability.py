import requests

URL = "http://127.0.0.1:5002/tags/remove"
TOTAL_TESTS = 20

PAYLOAD = {
    "id": "a1",
    "tags": ["winter", "casual", "formal", "outdoor"],
    "tag": "winter"
}

EXPECTED = {
    "id": "a1",
    "tags": ["casual", "formal", "outdoor"]
}


def send_request():
    response = requests.post(URL, json=PAYLOAD, timeout=10)
    response.raise_for_status()
    return response.json()


def run_tests():
    passed = 0
    for _ in range(TOTAL_TESTS):
        if send_request() == EXPECTED:
            passed += 1
    return passed


def print_results(passed):
    print("=== RELIABILITY TEST RESULTS ===")
    print(f"Successful requests: {passed}/{TOTAL_TESTS}")
    print(f"Reliability: {passed / TOTAL_TESTS * 100:.2f}%")
    print("PASS" if passed == TOTAL_TESTS else "FAIL")


if __name__ == "__main__":
    print_results(run_tests())