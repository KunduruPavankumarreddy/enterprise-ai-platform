from app.models.planner import (
    PlannerOutput,
    Tool,
    AgentName,
)

plan = PlannerOutput(
    task="Analyze monthly sales",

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
)

print(plan.model_dump())