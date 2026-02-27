from fastapi import FastAPI
from model import infer

app = FastAPI()

@app.post("/score")
async def score(payload: dict):
    anomaly_score = infer()
    return {"score": anomaly_score}