
from app.agents.base import BaseAgent
from app.models.code import CodeOutput
from app.prompts.code import CODE_GENERATION_PROMPT


class CodeAgent(BaseAgent):
    """
    Agent responsible for generating and executing Python code.
    """

    def run(self, query: str, context: str = ""):
        prompt = CODE_GENERATION_PROMPT.format(
            query=query,
            context=context or "No additional context available."
        )

        generated = self.llm.generate_structured(
            prompt=prompt,
            response_model=CodeOutput,
        )

        result = self.registry.get("python").execute(
            generated.code
        )

        return {
            "code": generated.code,
            "explanation": generated.explanation,
            "execution": result,
        }
