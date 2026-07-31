# Multi-Agent Incident Response System

## 1. Project Summary
This document describes a multi-agent incident response system that uses CrewAI for role-based agent collaboration, LangGraph for workflow orchestration, and human-in-the-loop approval for safety-critical actions.

## 2. System Goals
- Detect and classify incoming incident alerts.
- Coordinate investigation and containment work across specialized agents.
- Keep a human supervisor in the loop for high-impact decisions.
- Produce concise stakeholder updates and evidence summaries.

## 3. Architecture Highlights
- A front door receives incident alerts.
- A triage agent ranks severity and routes the incident.
- Investigation and containment agents propose actions.
- A human reviewer approves or rejects each sensitive decision.
- A communications agent creates a status summary.

## 4. Why This Design Fits the Problem
Cybersecurity incident response is a multi-step, high-risk workflow. A single model is not enough; the system needs modular reasoning, explicit state transitions, and control points for human judgment. The selected architecture reflects those requirements.

## 5. Demo Narrative
A simulated phishing-related breach triggers the workflow. The triage agent classifies it as medium severity. The investigation agent identifies suspicious mailbox activity. The containment agent suggests disabling the account and resetting credentials. The human reviewer approves the action. A communications update is published.

## 6. Deliverables in This Workspace
- Architecture documentation in architecture.md
- Starter Python implementation in src/incident_response
- Demo screenplay and visuals in docs/
