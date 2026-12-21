"""Đánh giá service trên bộ test có đáp án, ghi kết quả ra metrics.json."""
import json
import sys
import time

from fastapi.testclient import TestClient

from app.main import app

THRESHOLD_ACCURACY = 0.7  # ngưỡng tập luyện, chỉnh lại khi có model thật

client = TestClient(app)
samples = json.load(open("data/test_set.json", encoding="utf-8"))

correct, latencies = 0, []
for s in samples:
    t0 = time.perf_counter()
    r = client.post("/predict", json={"text": s["text"]})
    latencies.append((time.perf_counter() - t0) * 1000)
    if r.status_code == 200 and r.json().get("label") == s["label"]:
        correct += 1

latencies.sort()
metrics = {
    "samples": len(samples),
    "accuracy": round(correct / len(samples), 4),
    "latency_avg_ms": round(sum(latencies) / len(latencies), 3),
    "latency_p95_ms": round(latencies[int(0.95 * (len(latencies) - 1))], 3),
}
json.dump(metrics, open("metrics.json", "w"), indent=2)
print(json.dumps(metrics, indent=2))

if metrics["accuracy"] < THRESHOLD_ACCURACY:
    print(f"FAIL: accuracy {metrics['accuracy']} < {THRESHOLD_ACCURACY}")
    sys.exit(1)
print("PASS")
