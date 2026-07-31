from typing import Any, Dict, List

from langgraph.graph import END, StateGraph

from .config import get_config
from .workflow import IncidentState


def build_graph():
    workflow = StateGraph(IncidentState)

    workflow.add_node(
        "triage",
        lambda state: {
            **state,
            "severity": "high"
            if "ransomware" in state.get("alert", "").lower()
            else "medium",
            "triage_summary": f"Alert classified as {('high' if 'ransomware' in state.get('alert', '').lower() else 'medium')} severity and queued for investigation.",
            "steps": [*state.get("steps", []), "triage"],
        },
    )
    workflow.add_node(
        "investigation",
        lambda state: {
            **state,
            "investigation_summary": "Evidence suggests suspicious account activity and unusual mailbox access patterns.",
            "steps": [*state.get("steps", []), "investigation"],
        },
    )
    workflow.add_node(
        "containment",
        lambda state: {
            **state,
            "containment_recommendation": "Disable the affected account, reset credentials, and isolate the mailbox pending review.",
            "human_review_required": True,
            "steps": [*state.get("steps", []), "containment"],
        },
    )
    workflow.add_node(
        "human_review",
        lambda state: {
            **state,
            "human_decision": "approved",
            "steps": [*state.get("steps", []), "human-review"],
        },
    )
    workflow.add_node(
        "communications",
        lambda state: {
            **state,
            "communications_update": "Stakeholders have been notified and containment actions are underway.",
            "steps": [*state.get("steps", []), "communications"],
        },
    )

    workflow.set_entry_point("triage")
    workflow.add_edge("triage", "investigation")
    workflow.add_edge("investigation", "containment")
    workflow.add_edge("containment", "human_review")
    workflow.add_edge("human_review", "communications")
    workflow.add_edge("communications", END)

    return workflow.compile()


def execute_graph_workflow(alert: str) -> Dict[str, Any]:
    config = get_config()
    graph = build_graph()
    result = graph.invoke({"alert": alert, "steps": []})
    return {
        "alert": result.get("alert", alert),
        "severity": result.get("severity", "medium"),
        "triage_summary": result.get("triage_summary", ""),
        "investigation_summary": result.get("investigation_summary", ""),
        "containment_recommendation": result.get("containment_recommendation", ""),
        "human_review_required": result.get("human_review_required", True),
        "human_decision": result.get("human_decision", "approved"),
        "communications_update": result.get("communications_update", ""),
        "steps": result.get("steps", []),
        "graph_mode": "langgraph",
        "runtime_config": config,
    }
