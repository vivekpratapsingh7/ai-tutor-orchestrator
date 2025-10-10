#  AI Tutor Orchestrator (Phase 1 – Direct API Integration)

This project implements an **Autonomous AI Tutor Orchestrator** — an intelligent middleware that connects a conversational AI tutor with specialized educational tools:

-  **Note Maker Tool** – generates structured notes on a topic  
-  **Flashcard Generator Tool** – creates quiz-style flashcards  
-  **Concept Explainer Tool** – explains difficult concepts in simple language  

This is **Approach 1: Direct API Integration** — the orchestrator communicates directly with the educational tool APIs via standardized JSON schemas.

---

##  Features

 FastAPI-based orchestrator layer  
 LLM (Gemini API) for intent & parameter extraction  
 Three microservices (Note Maker, Flashcard, Concept Explainer)  
 Schema validation via Pydantic  
 `.env` configuration for tool URLs and API keys  
 Supports Postman and pytest testing  

---

##  Project Structure
ai-tutor-orchestrator/
│
├── app/
│ ├── main.py # FastAPI entrypoint (orchestrator API)
│ ├── tool_manager.py # Tool call + retry logic
│ ├── context_analyzer.py # Gemini intent extraction
│ ├── parameter_extractor.py # Builds request payloads per tool
│ ├── state_manager.py # Session/memory manager
│ ├── schemas.py # Pydantic models for I/O schemas
│ └── init.py
│
├── tools/
│ ├── note_maker_service.py
│ ├── flashcard_service.py
│ └── concept_service.py
│
├── tests/
│ └── test_orchestrator.py
│
├── .env
├── requirements.txt
└── README.md


---

## ⚙️ 1. Setup Instructions

### Step 1 – Create a Virtual Environment
python -m venv .venv
source .venv/Scripts/activate   # Windows PowerShell/Git Bash

### step 2 - Install Dependencies
pip install -r requirements.txt

### Step 3 – Configure Environment Variables
Create a .env file in the project root:
# Tool Endpoints
TOOL_NOTE_MAKER_URL=http://localhost:9001/note_maker
TOOL_FLASHCARD_URL=http://localhost:9002/flashcard
TOOL_CONCEPT_URL=http://localhost:9003/concept

# Gemini API Key
GOOGLE_API_KEY=your_gemini_api_key_here


## 2. Running the Services
Step 1 – Run Educational Tools

Each tool is a FastAPI microservice. Start them in separate terminals:

# Terminal 1 – Note Maker
uvicorn tools.note_maker_service:app --port 9001 --reload

# Terminal 2 – Flashcard Generator
uvicorn tools.flashcard_service:app --port 9002 --reload

# Terminal 3 – Concept Explainer
uvicorn tools.concept_service:app --port 9003 --reload

### Step 2 – Run the Orchestrator
uvicorn app.main:app --port 8000 --reload

###  3. Testing via Postman
Endpoint:
POST http://127.0.0.1:8000/orchestrate
Content-Type: application/json

### Example Requests

# Note Maker
{
  "session_id": "student1",
  "user_info": {
    "user_id": "student1",
    "name": "Vivek",
    "grade_level": "10",
    "learning_style_summary": "Prefers outlines and structured notes",
    "emotional_state_summary": "Relaxed and attentive",
    "mastery_level_summary": "Level 7: Proficient"
  },
  "message": "Create detailed notes on the water cycle in environmental science"
}

### Expected Response

{
  "tool": "note_maker",
  "response": {
    "topic": "Water Cycle",
    "summary": "Short summary of Water Cycle"
  }
}