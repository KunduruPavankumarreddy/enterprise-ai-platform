from app.agents.base import BaseAgent
from app.models.response import ResponseOutput
from app.prompts.response import RESPONSE_PROMPT


class ResponseAgent(BaseAgent):
    """
    Generates the final response for the user.
    """

    def __init__(self):
        super().__init__()

    def run(self, content: str) -> ResponseOutput:

        prompt = f"""
{RESPONSE_PROMPT}

Information from previous agents:

{content}
"""

        response = self.llm.generate_structured(
            prompt=prompt,
            response_model=ResponseOutput,
        )

        # Store the assistant's final response in memory
        self.memory.add_assistant_message(
            response.answer
        )

        return response