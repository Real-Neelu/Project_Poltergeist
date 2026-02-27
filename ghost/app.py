from fastapi import FastAPI

app = FastAPI()

@app.api_route("/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def ghost(path: str):
    return {
        "status": "ok",
        "environment": "Ghost Sandbox",
        "fake_user": "admin",
        "fake_token": "gh0st-token-xyz",
        "note": "Synthetic deceptive response"
    }