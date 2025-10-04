from typing import Dict, Any
from .schemas import NoteMakerRequest, NoteMakerResponse, FlashcardRequest, FlashcardResponse, ConceptExplainerRequest, ConceptExplainerResponse
from .config import settings
import requests
from jsonschema import validate, ValidationError

# Basic schema validator using pydantic - if request creation succeeded, it's valid.
# Tool call wrappers
def call_note_maker(request: NoteMakerRequest) -> Dict[str,Any]:
    url = settings.tool_note_maker_url
    if not url:
        # local stubbed response
        return _stub_note_response(request)
    resp = requests.post(url, json=request.dict(), timeout=8)
    resp.raise_for_status()
    return resp.json()

def call_flashcard(request: FlashcardRequest) -> Dict[str,Any]:
    url = settings.tool_flashcard_url
    if not url:
        return _stub_flashcard_response(request)
    resp = requests.post(url, json=request.dict(), timeout=8)
    resp.raise_for_status()
    return resp.json()

def call_concept_explainer(request: ConceptExplainerRequest) -> Dict[str,Any]:
    url = settings.tool_concept_url
    if not url:
        return _stub_concept_response(request)
    resp = requests.post(url, json=request.dict(), timeout=8)
    resp.raise_for_status()
    return resp.json()

# Simple stub responses for development/demo
def _stub_note_response(req: NoteMakerRequest) -> Dict[str,Any]:
    return {
        "topic": req.topic,
        "title": f"{req.topic} - Quick Notes",
        "summary": f"Short summary of {req.topic}",
        "note_sections": [
            {"title": "Overview", "content": "Overview content", "key_points": ["kp1","kp2"], "examples": [], "analogies": []}
        ],
        "key_concepts": ["concept1","concept2"],
        "connections_to_prior_learning": [],
        "visual_elements": [],
        "practice_suggestions": ["Try question 1"],
        "source_references": [],
        "note_taking_style": req.note_taking_style
    }

def _stub_flashcard_response(req: FlashcardRequest) -> Dict[str,Any]:
    cards = []
    for i in range(req.count):
        cards.append({
            "title": req.topic,
            "question": f"What is {req.topic} concept {i+1}?",
            "answer": f"Answer {i+1} for {req.topic}",
            "example": None
        })
    return {"flashcards": cards, "topic": req.topic, "adaptation_details": f"difficulty={req.difficulty}", "difficulty": req.difficulty}

def _stub_concept_response(req: ConceptExplainerRequest) -> Dict[str,Any]:
    return {
        "explanation": f"Simple explanation of {req.concept_to_explain}",
        "examples": [f"Example 1 about {req.concept_to_explain}"],
        "related_concepts": [],
        "visual_aids": [],
        "practice_questions": [f"Practice: explain {req.concept_to_explain} in your own words"],
        "source_references": []
    }

# Response normalization helpers (can transform different tool response shapes to a canonical one)
def normalize_note_response(raw: Dict[str,Any]) -> NoteMakerResponse:
    return NoteMakerResponse(**raw)

def normalize_flashcard_response(raw: Dict[str,Any]) -> FlashcardResponse:
    return FlashcardResponse(**raw)

def normalize_concept_response(raw: Dict[str,Any]) -> ConceptExplainerResponse:
    return ConceptExplainerResponse(**raw)
