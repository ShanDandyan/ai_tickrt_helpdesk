import json
from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

BASE = Path(__file__).parent

def train():
    df = pd.read_csv(BASE / "data" / "tickets.csv")
    model = Pipeline([
        ("tfidf", TfidfVectorizer(
            lowercase=True,
            ngram_range=(1, 2),
            sublinear_tf=True
        )),
        ("classifier", LogisticRegression(max_iter=2000))
    ])
    model.fit(df["ticket"], df["intent"])
    return model

MODEL = train()

with open(BASE / "knowledge_base.json", encoding="utf-8") as f:
    KNOWLEDGE_BASE = json.load(f)

def predict_ticket(ticket: str, threshold: float = 0.55):
    probabilities = MODEL.predict_proba([ticket])[0]
    classes = MODEL.classes_
    best = probabilities.argmax()
    intent = classes[best]
    confidence = float(probabilities[best])

    if confidence < threshold:
        return {
            "ticket": ticket,
            "status": "human_review",
            "category": "Unknown",
            "intent": "unknown",
            "confidence": round(confidence, 3),
            "answer": "I’m not confident enough to answer this automatically. Please route this ticket to a support agent."
        }

    info = KNOWLEDGE_BASE[intent]
    return {
        "ticket": ticket,
        "status": "auto_answered",
        "category": info["category"],
        "intent": intent,
        "confidence": round(confidence, 3),
        "answer": info["answer"]
    }
