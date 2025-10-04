from pydantic import BaseModel, Field
from typing import List, Optional, Literal, Any

# Shared user info
class UserInfo(BaseModel):
    user_id: str
    name: str
    grade_level: str
    learning_style_summary: str
    emotional_state_summary: str
    mastery_level_summary: str

class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str

# Note Maker input model
class NoteMakerRequest(BaseModel):
    user_info: UserInfo
    chat_history: List[ChatMessage]
    topic: str
    subject: str
    note_taking_style: Literal["outline","bullet_points","narrative","structured"]
    include_examples: Optional[bool] = True
    include_analogies: Optional[bool] = False

class NoteSection(BaseModel):
    title: str
    content: str
    key_points: List[str] = []
    examples: List[str] = []
    analogies: List[str] = []

class NoteMakerResponse(BaseModel):
    topic: str
    title: str
    summary: str
    note_sections: List[NoteSection] = []
    key_concepts: List[str] = []
    connections_to_prior_learning: List[str] = []
    visual_elements: List[Any] = []
    practice_suggestions: List[str] = []
    source_references: List[str] = []
    note_taking_style: str

# Flashcard input/response
class FlashcardRequest(BaseModel):
    user_info: UserInfo
    topic: str
    count: int = Field(..., ge=1, le=20)
    difficulty: Literal["easy","medium","hard"]
    include_examples: Optional[bool] = True
    subject: str

class FlashcardItem(BaseModel):
    title: Optional[str]
    question: str
    answer: str
    example: Optional[str] = None

class FlashcardResponse(BaseModel):
    flashcards: List[FlashcardItem]
    topic: str
    adaptation_details: Optional[str] = None
    difficulty: str

# Concept explainer
class ConceptExplainerRequest(BaseModel):
    user_info: UserInfo
    chat_history: List[ChatMessage]
    concept_to_explain: str
    current_topic: str
    desired_depth: Literal["basic","intermediate","advanced","comprehensive"]

class ConceptExplainerResponse(BaseModel):
    explanation: str
    examples: List[str] = []
    related_concepts: List[str] = []
    visual_aids: List[str] = []
    practice_questions: List[str] = []
    source_references: List[str] = []
