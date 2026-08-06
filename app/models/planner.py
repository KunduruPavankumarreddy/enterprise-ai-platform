from enum import Enum
from typing import List

from pydantic import BaseModel, Field


class Tool(str, Enum):
    """
    Supported tools that agents can use.
    """

    SQL = "sql"
    WEB_SEARCH = "web_search"
    PYTHON = "python"


class AgentName(str, Enum):
    """
    Supported agents in the workflow.
    """

    PLANNER = "planner"
    RESEARCH = "research"
    DATABASE = "database"
    CODE = "code"
    REVIEW = "review"
    RESPONSE = "response"


class PlannerOutput(BaseModel):
    """
    Structured output produced by the Planner Agent.
    This model tells the workflow:
    - what the user's intent is
    - what task needs to be completed
    - which tools are required
    - which agents should execute
    - whether human intervention is needed
    - how confident the planner is
    """

    intent: str = Field(
        ...,
        description="Detected user intent (e.g. analytics, coding, research, qa)."
    )

    task: str = Field(
        ...,
        description="High-level task derived from the user's request."
    )

    reasoning: str = Field(
        ...,
        description="Reason for selecting the execution plan."
    )

    required_tools: List[Tool]