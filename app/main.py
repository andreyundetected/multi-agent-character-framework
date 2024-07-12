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


def main():
    engine = create_engine()

    print("Multi-Agent AI Character Framework")
    print("Type 'exit' to stop.\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == "exit":
            break

        if not user_input:
            continue

        responses = engine.process_user_message(
            user_input
        )

        for response in responses:
            print(
                f"\n{response['character']}: "
                f"{response['response']}\n"
            )


if __name__ == "__main__":
    main()
