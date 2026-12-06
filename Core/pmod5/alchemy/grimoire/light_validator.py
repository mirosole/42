from .light_spellbook import light_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    allowed: list[str] = light_spell_allowed_ingredients()

    is_valid: bool = any(
        element in ingredients.lower()
        for element in allowed
    )

    if is_valid:
        return f"{ingredients} - VALID"

    return f"{ingredients} - INVALID"
