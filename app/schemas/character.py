from pydantic import BaseModel
from uuid import UUID


class CharacterCreate(BaseModel):
    name: str
    details: str







class CharacterResponse(BaseModel):
    id: UUID
    name: str
    details: str