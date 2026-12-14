
from unittest.mock import MagicMock, call

import pytest

from app.agents.planner import PlannerAgent
from app.models.planner import PlannerOutput, AgentName, Tool


def create_valid_plan():
    return PlannerOutput(
        intent="Calculate average",
        task="Calculate average of numbers",
        reasoning="Requires Python calculation.",
        required_tools=[Tool.PYTHON],
        execution_order=[
            AgentName.CODE,
            AgentName.REVIEW,
            AgentName.RESPONSE,
        ],
        requires_human=False,
        confidence=0.95,
    )


def create_invalid_plan():
    return PlannerOutput (
        intent="Calculate average",
        task="Calculate average of numbers",
        reasoning="Requires SQL.",
        required_tools=[],
        execution_order=[
            AgentName.DATABASE,
            AgentName.REVIEW,
            AgentName.RESPONSE,
        ],
        requires_human=False,
        confidence=0.95,
    )


def create_agent():
    agent = PlannerAgent()
    agent.memory = MagicMock()
    agent.llm = MagicMock()
    return agent


def test_retry_succeeds_after_invalid_plan():
    agent = create_agent()

    agent.llm.generate_structured.side_effect = [
        create_invalid_plan(),
        create_valid_plan(),
    ]

    result = agent.run("Calculate the average of 10, 20, and 30.")

    assert result.execution_order[0] == AgentName.CODE
    assert agent.llm.generate_structured.call_count == 2
    agent.memory.add_user_message.assert_called_once()


def test_valid_plan_succeeds_first_attempt():
    agent = create_agent()
    agent.llm.generate_structured.return_value = create_valid_plan()

    result = agent.run("Calculate the average of 10, 20, and 30.")

    assert result.execution_order[0] == AgentName.CODE
    assert agent.llm.generate_structured.call_count == 1


def test_retry_fails_after_max_attempts():
    agent = create_agent()
    agent.llm.generate_structured.return_value = create_invalid_plan()

    with pytest.raises(ValueError, match="failed after 3 attempts"):
        agent.run("Calculate the average of 10, 20, and 30.")

    assert agent.llm.generate_structured.call_count == 3
    agent.memory.add_user_message.assert_called_once()

