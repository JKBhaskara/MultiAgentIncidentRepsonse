from typing import Any, Dict

from .agents import create_agents
from .config import get_config
from .graph import execute_graph_workflow
from .hitl import prompt_human_approval
from .presentation.deck import generate_presentation


def build_incident_workflow(alert: str) -> Dict[str, Any]:
    """Create an advanced incident response workflow using agents and LangGraph."""
    config = get_config()
    agents = create_agents()
    state: Dict[str, Any] = {"alert": alert, "steps": []}
    for agent in agents:
        state = agent.run(state)
    state = prompt_human_approval(state)
    result = execute_graph_workflow(alert)
    result.update(
        {
            "agent_roles": [agent.agent.role for agent in agents],
            "human_decision": state.get("human_decision", "approved"),
            "steps": result.get("steps", []) + state.get("steps", []),
            "runtime_config": config,
        }
    )
    return result


def run_demo() -> Dict[str, Any]:
    sample_alert = (
        "Suspicious login activity detected from a new device in the finance mailbox."
    )
    result = build_incident_workflow(sample_alert)
    presentation_path = generate_presentation()
    result["presentation_path"] = presentation_path
    return result
