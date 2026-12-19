from uuid import uuid4

from fastapi import APIRouter, HTTPException

from omnibrain.models import ProblemCreate, ProblemRecord, ResearchPlan

router = APIRouter()
# Temporary in-memory registry for API wiring tests. Replace with durable storage
# before multi-user or production use.
_PROBLEMS: dict[str, ProblemRecord] = {}


@router.get("/status", tags=["system"])
def status() -> dict[str, str]:
    return {"project": "Omnibrain AI", "stage": "foundation-scaffold"}


@router.post("/problems", response_model=ProblemRecord, status_code=201, tags=["research"])
def create_problem(payload: ProblemCreate) -> ProblemRecord:
    problem_id = str(uuid4())
    record = ProblemRecord(
        id=problem_id,
        title=payload.title,
        description=payload.description,
        domain=payload.domain,
        status="submitted",
        research_plan=ResearchPlan(
            stages=[
                "Clarify the research question and scope",
                "Identify credible and relevant evidence sources",
                "Separate established evidence from hypotheses",
                "Design independent analysis and falsification checks",
                "Request human review before consequential actions",
            ]
        ),
    )
    _PROBLEMS[problem_id] = record
    return record


@router.get("/problems/{problem_id}", response_model=ProblemRecord, tags=["research"])
def get_problem(problem_id: str) -> ProblemRecord:
    record = _PROBLEMS.get(problem_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Problem not found")
    return record
