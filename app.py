from fastapi import FastAPI
from pydantic import BaseModel
from model import predict_ticket

app = FastAPI(title="AI Ticket Helpdesk", version="1.0")

class Ticket(BaseModel):
    ticket: str
    threshold: float = 0.55

@app.get("/")
def root():
    return {"service": "AI Ticket Helpdesk", "status": "running"}

@app.post("/predict")
def predict(item: Ticket):
    return predict_ticket(item.ticket, item.threshold)
