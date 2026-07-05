from typing import TypedDict, List, Optional
from langchain_core.documents import Document
from models import JobDescription


class AgentState(TypedDict):
    user_input: str

    # Which node should execute
    intent: str

    job_description: Optional[JobDescription]

    retrieved_candidates: List[Document]

    shortlisted_candidates: List[Document]

    confirmed: bool

    response: str