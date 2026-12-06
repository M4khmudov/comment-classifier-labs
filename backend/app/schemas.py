from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, StringConstraints


class UserInput(BaseModel):
    username: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=50)]


class UserOutput(UserInput):
    model_config = ConfigDict(from_attributes=True)

    id: int


class ReviewInput(BaseModel):
    user_id: Annotated[int, Field(gt=0)]
    text: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=1000)]


class ReviewOutput(ReviewInput):
    model_config = ConfigDict(from_attributes=True)

    id: int
    sentiment: Literal["positive", "negative"]
