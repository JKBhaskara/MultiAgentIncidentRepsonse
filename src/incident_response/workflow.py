from typing import Any, Dict, List, TypedDict


class IncidentState(TypedDict, total=False):
    alert: str
    severity: str
    triage_summary: str
    investigation_summary: str
    containment_recommendation: str
    human_review_required: bool
    human_decision: str
    communications_update: str
    steps: List[str]


def triage_agent(state: IncidentState) -> IncidentState:
    alert = state.get("alert", "")
    severity = (
        "high"
        if "ransomware" in alert.lower() or "malware" in alert.lower()
        else "medium"
    )
    state["severity"] = severity
    state["triage_summary"] = (
        f"Alert classified as {severity} severity and queued for investigation."
    )
    state.setdefault("steps", []).append("triage")
    return state


def investigation_agent(state: IncidentState) -> IncidentState:
    state["investigation_summary"] = (
        "Evidence suggests suspicious account activity and unusual mailbox access patterns."
    )
    state.setdefault("steps", []).append("investigation")
    return state


def containment_agent(state: IncidentState) -> IncidentState:
    state["containment_recommendation"] = (
        "Disable the affected account, reset credentials, and isolate the mailbox pending review."
    )
    state["human_review_required"] = True
    state.setdefault("steps", []).append("containment")
    return state


def human_review(state: IncidentState) -> IncidentState:
    state["human_decision"] = "approved"
    state.setdefault("steps", []).append("human-review")
    return state


def communications_agent(state: IncidentState) -> IncidentState:
    state["communications_update"] = (
        "Stakeholders have been notified and containment actions are underway."
    )
    state.setdefault("steps", []).append("communications")
    return state


def execute_incident_flow(alert: str) -> Dict[str, Any]:
    state: IncidentState = {"alert": alert, "steps": []}
    state = triage_agent(state)
    state = investigation_agent(state)
    state = containment_agent(state)
    state = human_review(state)
    state = communications_agent(state)
    return {
        "alert": state["alert"],
        "severity": state["severity"],
        "triage_summary": state["triage_summary"],
        "investigation_summary": state["investigation_summary"],
        "containment_recommendation": state["containment_recommendation"],
        "human_review_required": state["human_review_required"],
        "human_decision": state["human_decision"],
        "communications_update": state["communications_update"],
        "steps": state["steps"],
    }
