from typing import Dict, Any
from threading import Lock
from .schemas import UserInfo, ChatMessage

class SessionState:
    def __init__(self):
        self.lock = Lock()
        # map session_id -> state dict
        self._store: Dict[str, Dict[str, Any]] = {}

    def create_session(self, session_id: str, user_info: UserInfo | dict):
        with self.lock:
            if session_id not in self._store:
                self._store[session_id] = {
                    "user_info": user_info,
                    "chat_history": [],
                    "preferences": {},
                    "last_tool": None
                }
        return self._store[session_id]

    def append_message(self, session_id: str, message: ChatMessage):
        with self.lock:
            self._store.setdefault(session_id, {"chat_history": [], "user_info": None})
            self._store[session_id]["chat_history"].append(message.dict())

    def get(self, session_id: str):
        return self._store.get(session_id, None)

    def update_pref(self, session_id: str, key: str, value):
        with self.lock:
            self._store.setdefault(session_id, {"preferences": {}})
            self._store[session_id]["preferences"][key] = value

state_manager = SessionState()
