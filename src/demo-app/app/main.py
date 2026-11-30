from fastapi import FastAPI
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST, Counter, Gauge
from fastapi.responses import Response
import time
import threading

app = FastAPI(title="Demo Fault App")

FAULT_TRIGGERED = Counter("demo_app_faults_total", "Total faults triggered", ["fault_type"])
MEMORY_USAGE = Gauge("demo_app_memory_usage_bytes", "Simulated memory usage")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)

@app.post("/fault/crash")
def trigger_crash():
    FAULT_TRIGGERED.labels(fault_type="crash").inc()
    return {"status": "crash simulated, service will be killed soon"}

@app.post("/fault/memory-leak")
def trigger_memory_leak():
    FAULT_TRIGGERED.labels(fault_type="memory_leak").inc()
    for _ in range(10):
        MEMORY_USAGE.set(MEMORY_USAGE._value.get() + 100000000)
        time.sleep(0.1)
    return {"status": "memory leak simulated"}

@app.post("/fault/db-lock")
def trigger_db_lock():
    FAULT_TRIGGERED.labels(fault_type="db_lock").inc()
    def block():
        time.sleep(15)
    threading.Thread(target=block, daemon=True).start()
    return {"status": "db lock simulated (15 seconds)"}
