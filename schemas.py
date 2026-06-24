from pydantic import BaseModel, Field
from typing import List


class Requirement(BaseModel):
    title: str
    description: str
    priority: str = "Medium"


class RiskFlag(BaseModel):
    title: str
    why_it_matters: str
    severity: str = "Medium"


class AnalysisResult(BaseModel):
    stakeholders: List[str] = Field(default_factory=list)
    pain_points: List[str] = Field(default_factory=list)
    functional_requirements: List[Requirement] = Field(default_factory=list)
    nonfunctional_requirements: List[Requirement] = Field(default_factory=list)
    open_questions: List[str] = Field(default_factory=list)
    risks: List[RiskFlag] = Field(default_factory=list)
    acceptance_criteria: List[str] = Field(default_factory=list)
    workflow_mermaid: str = ""
