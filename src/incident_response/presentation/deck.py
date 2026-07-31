from pathlib import Path

from pptx import Presentation
from pptx.util import Inches, Pt


def generate_presentation(
    output_path: str = "docs/demo/incident_response_deck.pptx",
) -> str:
    prs = Presentation()

    title_slide = prs.slides.add_slide(prs.slide_layouts[0])
    title_slide.shapes.title.text = "Multi-Agent Incident Response"
    title_slide.placeholders[1].text = "CrewAI + LangGraph + HITL"

    content_slide = prs.slides.add_slide(prs.slide_layouts[1])
    content_slide.shapes.title.text = "Why this architecture"
    body = content_slide.shapes.placeholders[1].text_frame
    body.text = "- CrewAI provides specialized agent roles\n- LangGraph orchestrates the incident flow\n- HITL keeps critical actions safe and auditable"

    workflow_slide = prs.slides.add_slide(prs.slide_layouts[1])
    workflow_slide.shapes.title.text = "Response workflow"
    body = workflow_slide.shapes.placeholders[1].text_frame
    body.text = "1. Triage\n2. Investigation\n3. Containment\n4. Human review\n5. Communications"

    summary_slide = prs.slides.add_slide(prs.slide_layouts[1])
    summary_slide.shapes.title.text = "Demo outcome"
    body = summary_slide.shapes.placeholders[1].text_frame
    body.text = "The system demonstrates how multi-agent collaboration can speed response while keeping approval in the loop."

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    prs.save(output)
    return str(output)
