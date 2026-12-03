import time
import requests

URL = "http://127.0.0.1:5002/tags/add"
TOTAL_TESTS = 100
THRESHOLD_MS = 100

PAYLOAD = {
    "id": "a1",
    "tags": [f"tag{i}" for i in range(100)],
    "tag": "casual"
}

EXPECTED = {
    "id": "a1",
    "tags": PAYLOAD["tags"] + ["casual"]
}


def send_request():
    start = time.perf_counter()
    response = requests.post(URL, json=PAYLOAD, timeout=10)
    elapsed = (time.perf_counter() - start) * 1000
    response.raise_for_status()
    if response.json() != EXPECTED:
        raise ValueError("Incorrect response")
    return elapsed


def run_tests():
    send_request()
    times = []
    for _ in range(TOTAL_TESTS):
        times.append(send_request())
    return times


def print_results(times):
    passed = sum(t <= THRESHOLD_MS for t in times)
    print("=== PERFORMANCE TEST RESULTS ===")
    print(f"Within 100 ms: {passed}/{TOTAL_TESTS}")
    print(f"Average: {sum(times) / len(times):.2f} ms")
    print(f"Fastest: {min(times):.2f} ms")
    print(f"Slowest: {max(times):.2f} ms")
    print("PASS" if passed >= 95 else "FAIL")


if __name__ == "__main__":
    print_results(run_tests())