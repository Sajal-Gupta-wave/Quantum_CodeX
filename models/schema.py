
from typing import Optional, Literal
from pydantic import BaseModel, Field


SpecificationStatus = Literal[
    "found",
    "missing",
    "ambiguous",
    "conflict",
    "confirmed",
    "yet_to_be_confirmed",
    "not_applicable"
]


class Specification(BaseModel):
    field_name: str
    value: Optional[str] = None

    status: SpecificationStatus = "missing"

    source_page: Optional[int] = None
    evidence: Optional[str] = None
    issue: Optional[str] = None
    clarification_question: Optional[str] = None

    critical: bool = True


class TechpackAnalysis(BaseModel):
    specifications: list[Specification] = Field(
        default_factory=list
    )

