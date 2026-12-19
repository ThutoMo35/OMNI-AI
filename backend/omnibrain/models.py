from pydantic import BaseModel, Field


class ProblemCreate(BaseModel):
    title: str = Field(min_length=3, max_length=160)
    description: str = Field(min_length=10, max_length=10_000)
    domain: str = Field(min_length=2, max_length=80)


class ResearchPlan(BaseModel):
    stages: list[str]


class ProblemRecord(BaseModel):
    id: str
    title: str
    description: str
    domain: str
    status: str
    research_plan: ResearchPlan
