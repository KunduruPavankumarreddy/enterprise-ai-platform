from enum import Enum
from typing import List

from pydantic import BaseModel, Field


class Tool(str, Enum):
    SQL = "sql"
    WEB_SEARCH = "web_search"
    PYTHON = "python"


class AgentName(str, Enum):
    PLANNER = "planner"
    RESEARCH = "research"
    DATABASE = "database"
    CODE = "code"
    REVIEW = "review"
    RESPONSE = "response"


class PlannerOutput(BaseModel):

    intent: str = Field(
        ...,
        description="Detected user intent."
    )

    task: str = Field(
        ...,
        description="High-level task derived from the user's request."
    )

    reasoning: str = Field(
        ...,
        description="Reason for selecting the execsution plan."
    )

    required_tools: List[Tool] = Field(
        ...,
        description="Tools required to complete the task."
    )

    execution_order: List[AgentName] = Field(
        ...,
        description="Agents that should execute, in order."
    )

    requires_human: bool = Field(
        ...,
        description="Whether human intervention is required."
    )

    confidence: float = Field(
        ...,
        ge=0.0,
        le=1.0,
        description="Planner confidence score."
    )