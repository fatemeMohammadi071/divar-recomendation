from pydantic import BaseModel, Field, ConfigDict, field_validator, model_validator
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
    
    model_config = ConfigDict(extra="forbid")

    title: str | None = Field(default=None, min_length=1, max_length=50)
    text: str | None = Field(default=None, min_length=1, max_length=1000)
    kind: Literal["title", "body"] | None = None

    @field_validator("title", "text", mode="before")
    @classmethod
    def strip_whitespace(cls, value):
        if value is None:
            raise ValueError("This field cannot be null")

        if isinstance(value, str):
            return value.strip()

        return value

    @field_validator("kind", mode="before")
    @classmethod
    def reject_null_kind(cls, value):
        if value is None:
            raise ValueError("kind cannot be null")
        return value

    @model_validator(mode="after")
    def check_at_least_one_field(self):
        if not self.model_fields_set:
            raise ValueError("At least one field must be provided")

        return self


class PublicPrompt(BaseModel):
    """Only fields visible in the API."""

    id: int = Field(gt=0)
    title: str = Field(min_length=1, max_length=50)
    text: str = Field(min_length=1, max_length=1000)
    kind: Literal["title", "body"]
