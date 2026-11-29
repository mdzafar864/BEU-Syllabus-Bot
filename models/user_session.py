"""In-memory, thread-safe per-user conversation state."""

import threading
from typing import Dict, Optional, Any


class UserSession:
    """Store per-user selections (branch, semester, step) safely."""

    def __init__(self):
        """Create an empty session store protected by a lock."""
        self.data: Dict[int, Dict] = {}
        self.lock = threading.Lock()

    def get(self, user_id: int) -> Optional[Dict]:
        """Return the session dict for a user, or None."""
        with self.lock:
            return self.data.get(user_id)

    def set(self, user_id: int, key: str, value: Any):
        """Set one key in the user's session."""
        with self.lock:
            if user_id not in self.data:
                self.data[user_id] = {}
            self.data[user_id][key] = value

    def clear(self, user_id: int):
        """Delete the user's session, if any."""
        with self.lock:
            if user_id in self.data:
                del self.data[user_id]

    def get_branch(self, user_id: int) -> Optional[str]:
        """Return the user's selected branch, or None."""
        session = self.get(user_id)
        return session.get('selected_branch') if session else None

    def get_step(self, user_id: int) -> Optional[str]:
        """Return the user's current step in the flow, or None."""
        session = self.get(user_id)
        return session.get('step') if session else None
