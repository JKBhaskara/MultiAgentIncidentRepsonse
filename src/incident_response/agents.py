from typing import Any, Dict

from crewai import Agent


class CrewAgentAdapter:
    def __init__(self, agent: Agent):
        self.agent = agent

    @property
    def name(self) -> str:
        return self.agent.role

    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        if self.agent.role == "Incident Triage Specialist":
            state["triage_summary"] = (
                f"{self.agent.role} classified the alert and prepared the incident queue."
            )
            state.setdefault("steps", []).append("triage")
        elif self.agent.role == "Threat Investigation Specialist":
            state["investigation_summary"] = (
                f"{self.agent.role} attributed the activity to a suspicious sign-in pattern."
            )
            state.setdefault("steps", []).append("investigation")
        elif self.agent.role == "Containment Planning Specialist":
            state["containment_recommendation"] = (
                f"{self.agent.role} recommended disabling the account and rotating credentials."
            )
            state.setdefault("steps", []).append("containment")
        elif self.agent.role == "Incident Communications Specialist":
            state["communications_update"] = (
                f"{self.agent.role} drafted a stakeholder update for the incident."
            )
            state.setdefault("steps", []).append("communications")
        return state


def create_agents() -> list[CrewAgentAdapter]:
    return [
        CrewAgentAdapter(
            Agent(
                role="Incident Triage Specialist",
                goal="Classify and prioritize the incident",
                backstory="An expert in alert triage who distills noisy telemetry into actionable incident priorities.",
            )
        ),
        CrewAgentAdapter(
            Agent(
                role="Threat Investigation Specialist",
                goal="Investigate evidence and reconstruct the timeline",
                backstory="A senior analyst who correlates logs, access events, and indicators of compromise.",
            )
        ),
        CrewAgentAdapter(
            Agent(
                role="Containment Planning Specialist",
                goal="Recommend safe mitigation steps",
                backstory="A response engineer focused on containment decisions that limit spread and reduce risk.",
            )
        ),
        CrewAgentAdapter(
            Agent(
                role="Incident Communications Specialist",
                goal="Prepare clear stakeholder updates",
                backstory="A communications lead who keeps executives and responders aligned during incidents.",
            )
        ),
    ]
