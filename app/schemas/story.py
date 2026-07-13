from pydantic import BaseModel


class StoryRequest(BaseModel):
    character_id: str


class StoryResponse(BaseModel):
    story: str