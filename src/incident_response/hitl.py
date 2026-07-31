from typing import Any, Dict


def prompt_human_approval(state: Dict[str, Any]) -> Dict[str, Any]:
    """A simple HITL approval interface for a high-impact action."""
    decision = input("Approve containment action? (yes/no): ").strip().lower()
    if decision == "yes":
        state["human_decision"] = "approved"
    else:
        state["human_decision"] = "rejected"
    state["human_review_required"] = True
    return state
