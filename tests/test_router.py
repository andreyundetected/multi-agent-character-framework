from app.core.character import Character
from app.core.registry import CharacterRegistry
from app.core.router import CharacterRouter

class FakeRegistry:
    def __init__(self, characters):
        self._characters = characters

    def all(self):
        return self._characters

def test_router_matches_aliases_in_order():
    characters = [
        Character(
            name="butler",
            caste="module",
            aliases=["Sebastian", "butler"],
            prompt="",
        ),
        Character(
            name="chunga",
            caste="personality",
            aliases=["Chunga"],
            prompt="",
        ),
    ]

    router = CharacterRouter(
        FakeRegistry(characters)
    )

    result = router.route(
        "Chunga, ask Sebastian something."
    )

    assert [item.name for item in result] == [
        "chunga",
        "butler",
    ]
