from pydantic import BaseModel, Field


class SQLGenerationOutput(BaseModel):
    sql: str = Field(
        ...,
        description="A single read-only SQL SELECT query."
    )