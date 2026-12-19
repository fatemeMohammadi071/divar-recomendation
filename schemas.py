from pydantic import BaseModel, Field, ConfigDict, field_validator
from typing import Literal

class CreatePrompt(BaseModel):
    """Required inputs for a new prompt."""
    
    model_config = ConfigDict(extra="forbid")

    title: str = Field(min_length=1, max_length=50)
    text: str = Field(min_length=1, max_length=1000)
    kind: Literal["title", "body"]

    @field_validator("title", "text", mode="before")
    @classmethod
    def strip_whitespace(cls, value):
        if isinstance(value, str):
            return value.strip()
        return value


class EditPrompt(BaseModel):
    """Only the fields the client wants to change."""


class PublicPrompt(BaseModel):
    """Only fields visible in the API."""

    id: int = Field(gt=0)
    title: str = Field(min_length=1, max_length=50)
    text: str = Field(min_length=1, max_length=1000)
    kind: Literal["title", "body"]
