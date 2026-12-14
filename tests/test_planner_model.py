
from app.models.planner import PlannerOutput, Tool, AgentName


def test_planner_output_model():

    plan = PlannerOutput(
        intent="Sales analysis",
        task="Analyze monthly sales",
        reasoning="Requires SQL data retrieval and Python computation.",
        required_tools=[
            Tool.SQL,
            Tool.PYTHON,
        ],
        execution_order=[
            AgentName.DATABASE,
            AgentName.CODE,
            AgentName.REVIEW,
            AgentName.RESPONSE,
        ],
        requires_human=False,
        confidence=0.95,
    )

    assert plan.intent == "Sales analysis"
    assert plan.task == "Analyze monthly sales"
    assert plan.confidence == 0.95
    assert AgentName.DATABASE in plan.execution_order
    assert Tool.SQL in plan.required_tools
