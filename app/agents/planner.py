from app.agents.base import BaseAgent
from app.models.planner import PlannerOutput
from app.prompts.planner import PLANNER_PROMPT


class PlannerAgent(BaseAgent):
    """
    Planner Agent responsible for generating an execution plan.
    """

    def __init__(self):
        super().__init__()

    def run(self, query: str) -> PlannerOutput:

        prompt = f"""
{PLANNER_PROMPT}

--------------------------------------------------------
User Request
--------------------------------------------------------

{query}
"""

        return self.llm.generate_structured(
            prompt=prompt,
            response_model=PlannerOutput,
        )