from fastapi import APIRouter, HTTPException

from app.schemas.character import CharacterCreate
from app.services.character_service import (
    create_character,
    get_all_characters,
    get_character_by_id
)
from app.schemas.story import StoryRequest
from app.services.story_service import generate_story

router = APIRouter()


@router.post("/create_character", status_code=201)
def create_character_route(character: CharacterCreate):

    data = character.model_dump()

    result = create_character(data)

    return result



@router.get("/characters")
def get_characters():

    return get_all_characters()


@router.get("/characters/{character_id}")
def get_single_character(character_id: str):

    character = get_character_by_id(character_id)

    if not character:
        raise HTTPException(
            status_code=404,
            detail="Character not found"
        )

    return character[0]




@router.post("/generate_story", status_code=201)
def generate_story_route(payload: StoryRequest):

    character = get_character_by_id(
        payload.character_id
    )

    if not character:
        raise HTTPException(
            status_code=404,
            detail="Character not found"
        )

    character = character[0]

    try:
        story = generate_story(
            name=character["name"],
            details=character["details"]
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Both primary and fallback AI models failed. Please try again later. Error: {e}"
        )

    return {
        "story": story
    }
