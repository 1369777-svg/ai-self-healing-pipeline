from enum import Enum
from typing import Optional
from pydantic import BaseModel
import time

class Action(str, Enum):
    RESTART_POD = "restart_pod"
    SCALE_UP = "scale_up"
    CLEAR_CACHE = "clear_cache"

ALLOWED_ACTIONS = [Action.RESTART_POD, Action.SCALE_UP, Action.CLEAR_CACHE]

class PolicyDecision(BaseModel):
    allowed: bool
    action: Optional[Action] = None
    reason: str

class PolicyEngine:
    def __init__(self):
        self._last_execution = {}

    def evaluate(self, action_str: str, target: str) -> PolicyDecision:
        try:
            action = Action(action_str)
        except ValueError:
            return PolicyDecision(allowed=False, reason=f"Action '{action_str}' is not in allow-list")

        if action not in ALLOWED_ACTIONS:
            return PolicyDecision(allowed=False, reason="Action not allowed")

        # Rate limit: 1 действие на workload / 60 сек
        now = time.time()
        last_time = self._last_execution.get(target, 0)
        if now - last_time < 60:
            return PolicyDecision(allowed=False, reason="Rate limit exceeded (1 action per 60s)")

        # Здесь можно добавить preconditions (например, проверку availableReplicas)
        self._last_execution[target] = now
        return PolicyDecision(allowed=True, action=action, reason="Policy check passed")
