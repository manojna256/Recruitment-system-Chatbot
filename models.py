from typing import List
from pydantic import BaseModel, Field


class JobDescription(BaseModel):
    """
    Structured Job Description extracted from the raw JD.
    """

    role: str = Field(description="Job role/title")
    experience: str = Field(description="Required experience")
    skills: List[str] = Field(description="Required technical skills")
    preferred_skills: List[str] = Field(default_factory=list)
    education: str = Field(default="")
    location: str = Field(default="")


class CandidateSummary(BaseModel):
    """
    Information extracted from a candidate resume.
    """

    name: str
    experience: str
    skills: List[str]
    education: str
    strengths: List[str]