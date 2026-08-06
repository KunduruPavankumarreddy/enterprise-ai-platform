import json
from typing import Type, TypeVar

from ollama import chat
from pydantic import BaseModel, ValidationError

from app.config.settings import settings

T = TypeVar("T", bound=BaseModel)


class LLMService:
    """
    Service responsible for communicating with the LLM.
    """

    def __init__(self):
        self.model = settings.LLM_MODEL

    def generate(self, prompt: str) -> str:
        """
        Generate a plain text response.
        """

        response = chat(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        )

        return response.message.content

    def generate_structured(
        self,
        prompt: str,
        response_model: Type[T],
    ) -> T:
        """
        Generate and validate a structured response.
        """

        response = self.generate(prompt)

        try:
            data = json.loads(response)
            return response_model.model_validate(data)

        except json.JSONDecodeError as e:
            raise ValueError(
                f"LLM returned invalid JSON.\n\n{response}"
            ) from e

        except ValidationError as e:
            raise ValueError(
                f"Response validation failed.\n\n{e}"
            ) from e