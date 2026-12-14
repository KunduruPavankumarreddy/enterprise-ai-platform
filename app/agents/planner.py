
from app.agents.base import BaseAgent
from app.models.planner import PlannerOutput
from app.prompts.planner import PLANNER_PROMPT
from app.validators.plan_validator import PlanValidator


class PlannerAgent(BaseAgent):
    """
    Planner Agent responsible for analyzing the user's request
    and generating an execution plan.
    """

    MAX_ATTEMPTS = 3

    def __init__(self):
        super().__init__()
        self.validator = PlanValidator()

    def run(self, query: str) -> PlannerOutput:
        """
        Analyze the user query and return a validated execution plan.
        """

        self.memory.add_user_message(query)
        history_text = self.memory.get_conversation()

        prompt = f"""
{PLANNER_PROMPT}

--------------------------------------------------------
Conversation History
--------------------------------------------------------

{history_text}

--------------------------------------------------------
Current User Request
--------------------------------------------------------

{query}
"""

        last_error = None

        for attempt in range(1, self.MAX_ATTEMPTS + 1):

            try:
                plan = self.llm.generate_structured(
                    prompt=prompt,
                    response_model=PlannerOutput,
                )

                self.validator.validate(plan, query)

                self.memory.add_assistant_message(
                    f"Planner Intent: {plan.intent}"
                )

                return plan

            except ValueError as error:
                last_error = error

                prompt += f"""

--------------------------------------------------------
PLAN VALIDATION FEEDBACK
--------------------------------------------------------

Your previous plan was rejected.

Reason: {error}

Generate a corrected plan that satisfies all validation rules.
Do not repeat the same mistake.
"""

        raise ValueError(
            f"Planner failed after {self.MAX_ATTEMPTS} attempts. "
            f"Last validation error: {last_error}"
        )
