from enum import Enum

from pydantic import BaseModel, Field, field_validator


class TaskStatus(str, Enum):
    todo = "todo"
    done = "done"


class TaskCreate(BaseModel):
    title: str
    priority: int = Field(ge=1, le=5)

    @field_validator("title")
    @classmethod
    def title_validator(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Title cannot be empty")
        return value


class TaskResponse(BaseModel):
    id: int
    title: str
    priority: int
    status: str


class TaskUpdate(BaseModel):
    title: str | None = None
    priority: int | None = Field(default=None, ge=1, le=5)

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str | None) -> str | None:
        if value is None:
            return value

        value = value.strip()
        if not value:
            raise ValueError("Title cannot be empty")

        return value
