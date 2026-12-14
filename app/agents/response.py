
from app.agents.base import BaseAgent
from app.models.response import ResponseOutput
from app.prompts.response import RESPONSE_PROMPT


class ResponseAgent(BaseAgent):
    """
    Generates the final response for the user.
    """

    def run(self, query: str, context: str) -> ResponseOutput:
        prompt = f"""
{RESPONSE_PROMPT}

Original user query:
{query}

Information from previous agents:
{context}
"""

        response = self.llm.generate_structured(
            prompt=prompt,
            response_model=ResponseOutput,
        )

        self.memory.add_assistant_message(response.answer)

        return response
