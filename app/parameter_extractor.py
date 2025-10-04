from .schemas import NoteMakerRequest, FlashcardRequest, ConceptExplainerRequest, ChatMessage, UserInfo
from typing import Dict, Any, List

DEFAULTS = {
    "num_questions": 5,
    "flashcard_count": 5,
    "note_style": "outline"
}

def build_note_maker_request(user_info: UserInfo, chat_history: List[dict], entities: Dict[str,Any]) -> NoteMakerRequest:
    topic = entities.get("topic") or "General"
    subject = entities.get("subject") or "General"
    style = entities.get("note_taking_style") or DEFAULTS["note_style"]
    include_examples = entities.get("include_examples", True)
    include_analogies = entities.get("include_analogies", False)
    return NoteMakerRequest(
        user_info=user_info,
        chat_history=[ChatMessage(**m) for m in chat_history],
        topic=topic,
        subject=subject,
        note_taking_style=style,
        include_examples=include_examples,
        include_analogies=include_analogies
    )

def build_flashcard_request(user_info: UserInfo, chat_history: List[dict], entities: Dict[str,Any]) -> FlashcardRequest:
    topic = entities.get("topic") or "General"
    count = entities.get("count") or DEFAULTS["flashcard_count"]
    difficulty = entities.get("difficulty") or "easy"
    subject = entities.get("subject") or "General"
    include_examples = entities.get("include_examples", True)
    return FlashcardRequest(
        user_info=user_info,
        topic=topic,
        count=int(count),
        difficulty=difficulty,
        include_examples=include_examples,
        subject=subject
    )

def build_concept_explainer_request(user_info: UserInfo, chat_history: List[dict], entities: Dict[str,Any]) -> ConceptExplainerRequest:
    concept = entities.get("concept_to_explain") or entities.get("topic") or "Concept"
    current_topic = entities.get("current_topic") or entities.get("subject") or "General"
    desired_depth = entities.get("desired_depth") or "basic"
    return ConceptExplainerRequest(
        user_info=user_info,
        chat_history=[ChatMessage(**m) for m in chat_history],
        concept_to_explain=concept,
        current_topic=current_topic,
        desired_depth=desired_depth
    )
