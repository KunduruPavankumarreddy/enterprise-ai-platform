from app.services.llm import LLMService


class BaseAgent:
    """
    Base class for all AI agents.

    Provides a shared LLM service and common functionality that
    every agent can reuse.
    """

    def __init__(self):
        self.llm = LLMService()

    def generate(self, prompt: str) -> str:
        """
        Generate a response from the configured LLM.
        """
        return self.llm.generate(prompt)