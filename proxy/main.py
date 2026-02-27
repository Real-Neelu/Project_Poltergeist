from fastapi import FastAPI, Request
import httpx
import os

app = FastAPI()

GNN_URL = "http://gnn:8001/score"
GHOST_URL = "http://ghost:8002"
REAL_BACKEND_URL = "http://ghost:8002"  # For demo, ghost acts as real

@app.api_route("/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def proxy(path: str, request: Request):
    body = await request.body()

    async with httpx.AsyncClient() as client:
        # Get anomaly score
        try:
            gnn_response = await client.post(GNN_URL, content=body)
            score = gnn_response.json().get("score", 0)
        except:
            score = 0

        # Decide routing
        target_url = REAL_BACKEND_URL
        if score > 0.7:
            target_url = GHOST_URL

        response = await client.request(
            request.method,
            f"{target_url}/{path}",
            content=body
        )

    return response.json()