from app.agents.base import BaseAgent
from app.models.response import ResponseOutput
from app.prompts.response import RESPONSE_PROMPT


class ResponseAgent(BaseAgent):
    """
    Generates the final user-facing response.
    """

    def __init__(self):
        super().__init__()

    def run(self, content: str) -> ResponseOutput:

        prompt = f"""
{RESPONSE_PROMPT}

Information from previous agents:

{content}
"""

        return self.llm.generate_structured(
            prompt=prompt,
            response_model=ResponseOutput,
        )