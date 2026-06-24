from schemas import AnalysisResult


def to_markdown(result: AnalysisResult) -> str:
    lines = ["# ReqPilot Analysis Summary", ""]

    lines.append("## Stakeholders")
    lines.extend([f"- {item}" for item in result.stakeholders] or ["- Not identified"])
    lines.append("")

    lines.append("## Pain Points")
    lines.extend([f"- {item}" for item in result.pain_points] or ["- Not identified"])
    lines.append("")

    lines.append("## Functional Requirements")
    for req in result.functional_requirements:
        lines.append(f"- **{req.title}** ({req.priority}): {req.description}")
    lines.append("")

    lines.append("## Nonfunctional Requirements")
    for req in result.nonfunctional_requirements:
        lines.append(f"- **{req.title}** ({req.priority}): {req.description}")
    lines.append("")

    lines.append("## Risks")
    for risk in result.risks:
        lines.append(f"- **{risk.title}** ({risk.severity}): {risk.why_it_matters}")
    lines.append("")

    lines.append("## Open Questions")
    lines.extend([f"- {item}" for item in result.open_questions])
    lines.append("")

    lines.append("## Acceptance Criteria")
    lines.extend([f"- {item}" for item in result.acceptance_criteria])
    lines.append("")

    lines.append("## Workflow Diagram")
    lines.append("```mermaid")
    lines.append(result.workflow_mermaid)
    lines.append("```")

    return "\n".join(lines)
