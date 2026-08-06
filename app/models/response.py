from pydantic import BaseModel, Field


class ResponseOutput(BaseModel):
    """
    Final response returned to the user.
    """

    answer: str = Field(
        ...,
        description="Final answer returned to the user."
    )

    sources: list[str] = Field(
        default_factory=list,
        description="Sources used to generate the response."
    )

    confidence: float = Field(
        default=1.0,
        ge=0.0,
        le=1.0,
        description="Overall confidence score."
    )