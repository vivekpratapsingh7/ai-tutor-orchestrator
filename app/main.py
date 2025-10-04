from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from .state_manager import state_manager
from .context_analyzer import analyze_context
from .parameter_extractor import build_note_maker_request, build_flashcard_request, build_concept_explainer_request
from .tool_manager import call_note_maker, call_flashcard, call_concept_explainer, normalize_flashcard_response, normalize_note_response, normalize_concept_response
from .schemas import UserInfo, ChatMessage
from .config import settings

app = FastAPI(title="AI Tutor Orchestrator")

class OrchestratorInput(BaseModel):
    session_id: str
    user_info: Optional[dict] = None
    message: str

@app.post("/orchestrate")
def orchestrate(payload: OrchestratorInput):
    # 1. Ensure session
    session = state_manager.create_session(payload.session_id, payload.user_info or {})
    # 2. Add message to chat history
    msg = ChatMessage(role="user", content=payload.message)
    state_manager.append_message(payload.session_id, msg)

    # 3. Context analysis
    session_state = state_manager.get(payload.session_id)
    chat_history = session_state.get("chat_history", [])
    analysis = analyze_context(chat_history, payload.message)

    tool = analysis.get("tool")
    entities = analysis.get("entities", {})
    teaching_style = analysis.get("teaching_style")

    # 4. Parameter building & adapt to teaching style
    user_info_obj = UserInfo(**session_state.get("user_info")) if session_state.get("user_info") else None
    if not user_info_obj:
        # minimal default user_info for demo
        user_info_obj = UserInfo(
            user_id=payload.session_id,
            name="Student",
            grade_level="Unknown",
            learning_style_summary="Unknown",
            emotional_state_summary="Unknown",
            mastery_level_summary="Level 5 - Competent"
        )

    # route to tool
    if tool == "note_maker":
        req = build_note_maker_request(user_info_obj, chat_history, entities)
        raw = call_note_maker(req)
        resp = normalize_note_response(raw)
        return {"tool": "note_maker", "response": resp.dict()}
    elif tool == "flashcard":
        req = build_flashcard_request(user_info_obj, chat_history, entities)
        raw = call_flashcard(req)
        resp = normalize_flashcard_response(raw)
        return {"tool": "flashcard", "response": resp.dict()}
    elif tool == "concept_explainer":
        req = build_concept_explainer_request(user_info_obj, chat_history, entities)
        raw = call_concept_explainer(req)
        resp = normalize_concept_response(raw)
        return {"tool": "concept_explainer", "response": resp.dict()}
    else:
        # fallback: ask a clarification or respond with safe default
        return {"tool": "none", "message": "I couldn't determine a tool from your message. Could you rephrase or say 'notes on ...' / 'flashcards on ...' / 'explain ...'?"}
