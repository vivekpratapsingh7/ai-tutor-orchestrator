# note_maker_service.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Any

app = FastAPI()

class UserInfo(BaseModel):
    user_id: str; name: str; grade_level: str
    learning_style_summary: str; emotional_state_summary: str; mastery_level_summary: str

class ChatMessage(BaseModel):
    role: str; content: str

class NoteMakerRequest(BaseModel):
    user_info: UserInfo
    chat_history: List[ChatMessage]
    topic: str
    subject: str
    note_taking_style: str
    include_examples: bool = True
    include_analogies: bool = False

@app.post("/note_maker")
def note_maker(req: NoteMakerRequest):
    # Simple deterministic response that matches your expected schema
    sections = [{"title":"Overview","content":f"Overview of {req.topic}",
                 "key_points":["kp1","kp2"], "examples":[], "analogies": []}]
    return {
        "topic": req.topic,
        "title": f"{req.topic} - Notes",
        "summary": f"Short summary of {req.topic}",
        "note_sections": sections,
        "key_concepts": ["concept1","concept2"],
        "connections_to_prior_learning": [],
        "visual_elements": [],
        "practice_suggestions": ["Try question 1"],
        "source_references": [],
        "note_taking_style": req.note_taking_style
    }

@app.get("/health")
def health(): return {"status":"ok"}
