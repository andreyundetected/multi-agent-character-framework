

class CharacterRuntime:
    def __init__(
        self,
        memory: MemoryManager,
        registry: CharacterRegistry,
        router: CharacterRouter,
        executor: CharacterExecutor,
    ):
        self.memory = memory
        self.registry = registry
        self.router = router
        self.executor = executor

    def handle_user_message(
        self,
        text: str,
    ) -> list[CharacterResponse]:
        self.memory.add(
            "user",
            text,
        )

        self.registry.refresh()

        characters = self.router.route(
            text
        )

        responses = []

        for character in characters:
            response = self.executor.execute(
                character
            )

            responses.append(response)

            self.registry.refresh()

        return responses
