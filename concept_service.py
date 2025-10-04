# concept_service.py
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class UserInfo(BaseModel):
    user_id: str; name: str; grade_level: str
    learning_style_summary: str; emotional_state_summary: str; mastery_level_summary: str

class ChatMessage(BaseModel):
    role: str; content: str

class ConceptRequest(BaseModel):
    user_info: UserInfo
    chat_history: List[ChatMessage]
    concept_to_explain: str
    current_topic: str
    desired_depth: str

@app.post("/concept")
def concept(req: ConceptRequest):
    return {
        "explanation": f"Simple explanation of {req.concept_to_explain}",
        "examples": [f"An example of {req.concept_to_explain}"],
        "related_concepts": [],
        "visual_aids": [],
        "practice_questions": [f"Explain {req.concept_to_explain} in your words"],
        "source_references": []
    }

@app.get("/health")
def health(): return {"status":"ok"}
