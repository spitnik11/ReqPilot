from schemas import AnalysisResult, Requirement, RiskFlag


def analyze_text(text: str) -> AnalysisResult:
    lines = _clean_lines(text)

    stakeholders = _find_stakeholders(lines)
    pain_points = _find_pain_points(lines)
    functional = _find_functional_requirements(lines)
    nonfunctional = _find_nonfunctional_requirements(lines)
    risks = _find_risks(lines)
    questions = _find_open_questions(lines, functional, risks)
    acceptance = _make_acceptance_criteria(functional)
    workflow = _make_workflow(stakeholders, functional)

    return AnalysisResult(
        stakeholders=stakeholders,
        pain_points=pain_points,
        functional_requirements=functional,
        nonfunctional_requirements=nonfunctional,
        open_questions=questions,
        risks=risks,
        acceptance_criteria=acceptance,
        workflow_mermaid=workflow,
    )


def _clean_lines(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if line.strip()]


def _find_stakeholders(lines: list[str]) -> list[str]:
    keywords = ["team", "manager", "customer", "user", "vendor", "department", "staff", "admin"]
    matches = []

    for line in lines:
        lower = line.lower()
        if any(word in lower for word in keywords):
            matches.append(line[:140])

    return _dedupe(matches)[:8]


def _find_pain_points(lines: list[str]) -> list[str]:
    keywords = ["problem", "issue", "delay", "manual", "bottleneck", "error", "inefficient", "difficult"]
    return _dedupe([line[:180] for line in lines if any(k in line.lower() for k in keywords)])[:8]


def _find_functional_requirements(lines: list[str]) -> list[Requirement]:
    keywords = ["must", "should", "needs to", "need to", "required", "allow", "enable", "track", "upload", "export"]
    results = []

    for line in lines:
        lower = line.lower()
        if any(k in lower for k in keywords):
            results.append(
                Requirement(
                    title=_make_title(line),
                    description=line,
                    priority="High" if "must" in lower or "required" in lower else "Medium",
                )
            )

    if not results:
        results.append(
            Requirement(
                title="Capture core business request",
                description="The system should capture the main goal, user need, and expected output from the uploaded document.",
                priority="High",
            )
        )

    return results[:10]


def _find_nonfunctional_requirements(lines: list[str]) -> list[Requirement]:
    keywords = ["secure", "privacy", "fast", "performance", "accessible", "reliable", "audit", "compliance"]
    results = []

    for line in lines:
        lower = line.lower()
        if any(k in lower for k in keywords):
            results.append(
                Requirement(
                    title=_make_title(line),
                    description=line,
                    priority="Medium",
                )
            )

    if not results:
        results.append(
            Requirement(
                title="Protect sensitive information",
                description="The system should avoid exposing sensitive, personal, or confidential information in public demos.",
                priority="High",
            )
        )

    return results[:8]


def _find_risks(lines: list[str]) -> list[RiskFlag]:
    keywords = ["risk", "unclear", "privacy", "security", "deadline", "dependency", "compliance", "missing"]
    results = []

    for line in lines:
        lower = line.lower()
        if any(k in lower for k in keywords):
            results.append(
                RiskFlag(
                    title=_make_title(line),
                    why_it_matters=line,
                    severity="High" if "security" in lower or "privacy" in lower else "Medium",
                )
            )

    if not results:
        results.append(
            RiskFlag(
                title="Incomplete source detail",
                why_it_matters="The document may not contain enough detail to confirm scope, ownership, or success criteria.",
                severity="Medium",
            )
        )

    return results[:8]


def _find_open_questions(lines: list[str], functional: list[Requirement], risks: list[RiskFlag]) -> list[str]:
    questions = [line for line in lines if "?" in line]

    questions.extend([
        "Who is the final decision-maker for this request?",
        "What is the deadline or target implementation window?",
        "What existing workflow or system does this replace or improve?",
        "What data should be excluded from the public demo?",
    ])

    if functional:
        questions.append(f"What is the expected success measure for: {functional[0].title}?")

    if risks:
        questions.append(f"How should the team mitigate this risk: {risks[0].title}?")

    return _dedupe(questions)[:10]


def _make_acceptance_criteria(requirements: list[Requirement]) -> list[str]:
    criteria = []

    for req in requirements[:6]:
        criteria.append(
            f"Given a user uploads a relevant business document, when ReqPilot analyzes it, then it should identify: {req.title}."
        )

    return criteria


def _make_workflow(stakeholders: list[str], requirements: list[Requirement]) -> str:
    stakeholder = "Stakeholder"
    if stakeholders:
        stakeholder = _safe_mermaid_label(stakeholders[0][:40])

    req_label = "Draft requirements"
    if requirements:
        req_label = _safe_mermaid_label(requirements[0].title[:40])

    return f"""flowchart TD
    A[{stakeholder}] --> B[Upload document]
    B --> C[Parse text]
    C --> D[Extract stakeholders and pain points]
    D --> E[{req_label}]
    E --> F[Review risks and open questions]
    F --> G[Export summary]
"""


def _make_title(text: str) -> str:
    cleaned = text.strip().replace(":", "")
    words = cleaned.split()
    return " ".join(words[:8]).capitalize()


def _safe_mermaid_label(text: str) -> str:
    return text.replace("[", "").replace("]", "").replace("(", "").replace(")", "").replace(":", "-")


def _dedupe(items: list[str]) -> list[str]:
    seen = set()
    output = []

    for item in items:
        key = item.lower().strip()
        if key and key not in seen:
            seen.add(key)
            output.append(item)

    return output
