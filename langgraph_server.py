from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Local LangGraph Demo Server")


class Payload(BaseModel):
    message: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/invoke")
def invoke(payload: Payload):
    return {
        "status": "ok",
        "message": payload.message,
        "response": "Local LangGraph server received the incident request.",
    }
