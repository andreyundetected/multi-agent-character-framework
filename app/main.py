from providers.openai_provider import OpenAIProvider
from core.engine import CharacterEngine
from core.character_manager import CharacterManager
from config import CHARACTERS_DIRECTORY



def create_engine() -> CharacterEngine:
    character_manager = CharacterManager(
        CHARACTERS_DIRECTORY
    )

    provider = OpenAIProvider()

    return CharacterEngine(
        character_manager=character_manager,
        provider=provider,
    )
