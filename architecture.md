# Architecture Overview

## Objective
The system is designed to support a realistic incident response workflow in which multiple specialized agents work together to detect, analyze, contain, and communicate about cyber incidents.

## Why CrewAI
CrewAI is a strong fit because it makes it easy to model distinct agent roles such as:
- Triage Agent: classifies alerts and prioritizes severity.
- Investigation Agent: examines evidence and reconstructs the timeline.
- Containment Agent: recommends and applies containment actions.
- Communications Agent: prepares updates for stakeholders.

CrewAI helps structure these responsibilities as collaborative roles with clear goals, backstories, and task delegation. This is useful for incident response because each role needs specialized reasoning while still contributing to a shared outcome.

## Why LangGraph
LangGraph is used to coordinate the incident response workflow as an explicit state machine. It allows the system to:
- Move through a deterministic sequence of phases.
- Add branching logic for low, medium, and high severity incidents.
- Persist state between agents and review steps.
- Support future integration with external tools, alert feeds, or playbooks.

The graph model is important because incident response is not just a single prompt; it is a controlled flow with checks, approvals, escalation, and retries.

## Why Human-in-the-Loop (HITL)
HITL is included because incident response decisions can directly affect risk, compliance, and business continuity. The workflow pauses for human review before high-impact actions such as isolating systems, disabling accounts, or sending customer notices.

This creates a safer and more trustworthy system by ensuring that:
- Critical actions require explicit approval.
- Analysts can override agent recommendations.
- Auditability is preserved.

## Proposed Runtime Flow
1. An alert enters the system.
2. The Triage Agent evaluates severity and creates an initial incident summary.
3. The Investigation Agent gathers contextual evidence.
4. The Containment Agent proposes mitigation actions.
5. The Human Supervisor approves or rejects the response plan.
6. The Communications Agent generates an incident update for stakeholders.

## Summary
CrewAI provides role-based collaboration, LangGraph provides workflow control, and HITL provides safety and governance. Together they form a practical architecture for an intelligent incident response assistant.
