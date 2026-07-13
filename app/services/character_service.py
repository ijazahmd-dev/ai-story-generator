from app.db.supabase_client import supabase


def create_character(data):
    response = (
        supabase
        .table("characters")
        .insert(data)
        .execute()
    )

    return response.data


def get_all_characters():
    response = (
        supabase
        .table("characters")
        .select("*")
        .execute()
    )

    return response.data


def get_character_by_id(character_id):
    response = (
        supabase
        .table("characters")
        .select("*")
        .eq("id", character_id)
        .execute()
    )

    return response.data