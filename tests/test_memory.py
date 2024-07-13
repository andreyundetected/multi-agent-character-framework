from app.memory.storage import JsonMemoryStorage
from app.memory.manager import MemoryManager



def test_memory_persists(
    tmp_path,
):
    path = tmp_path / "memory.json"

    first = MemoryManager(
        JsonMemoryStorage(str(path))
    )

    first.add(
        "user",
        "Hello",
    )

    second = MemoryManager(
        JsonMemoryStorage(str(path))
    )

    assert len(second.entries) == 1
    assert second.entries[0].speaker == "user"
    assert second.entries[0].text == "Hello"
