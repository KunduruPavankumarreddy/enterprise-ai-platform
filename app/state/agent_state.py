from typing import List, Optional, TypedDict

from app.models.planner import PlannerOutput
from app.models.response import ResponseOutput
from app.models.reviewer import ReviewerOutput


class AgentState(TypedDict):
    """
    Shared state passed between all agents.
    """

    # User input
    query: str

    # Planner
    plan: Optional[PlannerOutput]

    # Research
    research_result: Optional[dict]

    # Database
    sql_query: Optional[str]
    sql_result: Optional[dict]

    # Code
    generated_code: Optional[str]
    code_result: Optional[dict]

    # Reviewer
    review: Optional[ReviewerOutput]

    # Final Response
    response: Optional[ResponseOutput]

    # Metadata
    messages: List[str]
    
    current_step: int
    
    completed_agents: List[str]

    errors: List[str]