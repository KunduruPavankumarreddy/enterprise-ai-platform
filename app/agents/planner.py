from app.agents.base import BaseAgent
from app.models.planner import PlannerOutput
from app.prompts.planner import PLANNER_PROMPT


class PlannerAgent(BaseAgent):
    """
    Planner Agent responsible for analyzing the user's request
    and generating an execution plan.
    """

    def __init__(self):
        super().__init__()

    def run(self, query: str) -> PlannerOutput:
        """
        Analyze the user query and return a structured execution plan.
        """

        # Store the current user message
        self.memory.add_user_message(query)

        # Get conversation history
        history_text = self.memory.get_conversation()
        # Build planner prompt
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

        # Generate structured planner output
        plan = self.llm.generate_structured(
            prompt=prompt,
            response_model=PlannerOutput,
        )

        # Save planner summary to memory
        self.memory.add_assistant_message(
            f"Planner Intent: {plan.intent}"
        )

        return plan