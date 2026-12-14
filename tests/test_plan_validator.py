
import pytest

from app.models.planner import PlannerOutput, AgentName, Tool
from app.validators.plan_validator import PlanValidator


validator = PlanValidator()


def create_plan(agents, tools):
    return PlannerOutput(
        intent="Testing",
        task="Test execution plan",
        reasoning="Testing validator rules",
        required_tools=tools,
        execution_order=agents,
        requires_human=False,
        confidence=0.95,
    )


def test_valid_research_plan():
    plan = create_plan(
        [
            AgentName.RESEARCH,
            AgentName.REVIEW,
            AgentName.RESPONSE,
        ],
        [Tool.WEB_SEARCH],
    )

    assert validator.validate(plan, "Research the latest AI engineering trends") is None


def test_valid_combined_plan():
    plan = create_plan(
        [
            AgentName.RESEARCH,
            AgentName.CODE,
            AgentName.REVIEW,
            AgentName.RESPONSE,
        ],
        [Tool.WEB_SEARCH, Tool.PYTHON],
    )

    assert validator.validate(plan, "Research AI trends and calculate the average adoption rate.") is None


def test_reject_missing_tool():
    plan = create_plan(
        [
            AgentName.RESEARCH,
            AgentName.REVIEW,
            AgentName.RESPONSE,
        ],
        [],
    )

    with pytest.raises(ValueError):
        validator.validate(plan, "Research the latest AI engineering trends")


def test_reject_duplicate_agents():
    plan = create_plan(
        [
            AgentName.RESEARCH,
            AgentName.RESEARCH,
            AgentName.REVIEW,
            AgentName.RESPONSE,
        ],
        [Tool.WEB_SEARCH],
    )

    with pytest.raises(ValueError):
        validator.validate(plan, "Research the latest AI engineering trends")


def test_reject_missing_review():
    plan = create_plan(
        [AgentName.RESEARCH, AgentName.RESPONSE],
        [Tool.WEB_SEARCH],
    )

    with pytest.raises(ValueError):
        validator.validate(plan, "Research the latest AI engineering trends")

def test_reject_unnecessary_code_for_research():
    plan = create_plan(
        [
            AgentName.RESEARCH,
            AgentName.CODE,
            AgentName.REVIEW,
            AgentName.RESPONSE,
        ],
        [Tool.WEB_SEARCH, Tool.PYTHON],
    )

    with pytest.raises(ValueError, match="Code agent selected"):
        validator.validate(
            plan,
            "Research the latest AI engineering trends and summarize five trends."
        )