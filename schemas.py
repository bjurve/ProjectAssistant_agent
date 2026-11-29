from pydantic import BaseModel, Field


class chatRequest(BaseModel):
    message: str = Field(min_length=1, max_length= 2000)


class chatResponse(BaseModel):
    response: str 