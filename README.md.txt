@'
# ReqPilot

ReqPilot is an AI requirements and workflow analyzer for turning messy business requests into structured system proposals.

## What it does

ReqPilot ingests an unstructured source document such as a business request, SOP, meeting note, RFP, or project brief and produces:

- Stakeholders
- Pain points
- Functional requirements
- Nonfunctional requirements
- Risk flags
- Open questions
- Draft acceptance criteria
- Simple Mermaid workflow diagram
- Markdown export

## Why it matters

This project demonstrates systems analyst skills: workflow analysis, requirement extraction, risk identification, stakeholder clarification, and structured communication.

It also demonstrates early IT management skills: scope framing, process improvement, feasibility thinking, and human-in-the-loop AI review.

## Tech stack

- Python
- Streamlit
- Pydantic
- pdfplumber
- python-docx
- pandas
- Mermaid

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py