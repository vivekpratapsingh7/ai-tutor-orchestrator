import google.generativeai as genai
from typing import Dict, Any
from .config import settings

# Configure Gemini API
genai.configure(api_key=settings.google_api_key)

SYSTEM_PROMPT = """
You are an AI Orchestrator for an Autonomous Tutor System.
You receive a conversation between a student and the AI tutor.
Your task:
1. Identify the most relevant educational tool to call.
2. Extract the required parameters from the chat.
3. Infer missing values intelligently.

Available tools:
- "note_maker": for requests about making notes, summaries, or outlines.
- "flashcard": for creating practice flashcards or Q&A cards.
- "concept_explainer": for requests to explain or clarify concepts.

Your output must be a valid JSON object with keys:
{
  "tool": "note_maker" | "flashcard" | "concept_explainer" | "none",
  "intent": string,
  "entities": {
     "topic": string,
     "subject": string,
     "difficulty": "easy"|"medium"|"hard"|null,
     "count": number|null,
     "desired_depth": "basic"|"intermediate"|"advanced"|"comprehensive"|null,
     "note_taking_style": "outline"|"bullet_points"|"narrative"|"structured"|null
  },
  "teaching_style": "direct"|"socratic"|"visual"|"flipped"|null,
  "emotional_state_inferred": "focused"|"confused"|"anxious"|"tired"|null
}
Return ONLY the JSON.
"""

def analyze_context(chat_history: list[dict], latest_message: str) -> Dict[str, Any]:
    # Combine context into a short transcript
    context = "\n".join([f"{m['role']}: {m['content']}" for m in chat_history[-5:]])  # last 5 msgs
    text_input = f"Conversation so far:\n{context}\n\nLatest message:\n{latest_message}\n\nReturn JSON output."

    model = genai.GenerativeModel("gemini-1.5-flash")

    try:
        response = model.generate_content(f"{SYSTEM_PROMPT}\n\n{text_input}")
        text = response.text.strip()

        # Ensure valid JSON (Gemini can output markdown fences)
        import json, re
        text = re.sub(r"```json|```", "", text).strip()
        parsed = json.loads(text)
        return parsed
    except Exception as e:
        print("Gemini parsing error:", e)
        return {"tool": "none", "intent": None, "entities": {}, "teaching_style": None, "emotional_state_inferred": None}
