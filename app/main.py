from fastapi import FastAPI
from pydantic import BaseModel
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI(title="Demo AI Service")
Instrumentator().instrument(app).expose(app)  # /metrics cho Prometheus


class PredictIn(BaseModel):
    text: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(body: PredictIn):
    # Kết quả giả, thay bằng model thật khi anh em đưa code
    return {"input": body.text, "label": "demo", "score": 0.99}
