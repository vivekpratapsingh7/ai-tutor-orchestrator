# flashcard_service.py
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

class UserInfo(BaseModel):
    user_id: str; name: str; grade_level: str
    learning_style_summary: str; emotional_state_summary: str; mastery_level_summary: str

class FlashcardRequest(BaseModel):
    user_info: UserInfo
    topic: str
    count: int
    difficulty: str
    include_examples: bool = True
    subject: str

@app.post("/flashcard")
def flashcard(req: FlashcardRequest):
    cards = []
    for i in range(req.count):
        cards.append({"title": req.topic, "question": f"Q {i+1} about {req.topic}",
                      "answer": f"A {i+1} answer", "example": None})
    return {"flashcards": cards, "topic": req.topic, "adaptation_details": f"difficulty={req.difficulty}", "difficulty": req.difficulty}

@app.get("/health")
def health(): return {"status":"ok"}
