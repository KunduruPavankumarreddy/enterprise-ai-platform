
from unittest.mock import Mock

from app.agents.reviewer import ReviewerAgent
from app.models.reviewer import ReviewerOutput


def test_reviewer_approves_valid_result():
    agent = ReviewerAgent()
    agent.llm = Mock()

    expected = ReviewerOutput(
        approved=True,
        feedback="The result is correct and complete.",
        confidence=0.95,
        requires_human=False,
    )

    agent.llm.generate_structured.return_value = expected

    result = agent.run(
        query="Calculate average revenue.",
        context="Execution output: 500.0",
    )

    assert result.approved is True
    assert result.confidence == 0.95
    agent.llm.generate_structured.assert_called_once()


def test_reviewer_rejects_invalid_result():
    agent = ReviewerAgent()
    agent.llm = Mock()

    agent.llm.generate_structured.return_value = ReviewerOutput(
        approved=False,
        feedback="Execution failed.",
        confidence=0.2,
        requires_human=True,
    )

    result = agent.run(
        query="Calculate average revenue.",
        context="Execution status: error",
    )

    assert result.approved is False
    assert result.requires_human is True
