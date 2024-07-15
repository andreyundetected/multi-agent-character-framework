from app.core.character_manager import CharacterManager



def test_character_manager_discovers_character(
    tmp_path,
):
    characters = tmp_path / "characters"
    character = characters / "demo"
    character.mkdir(parents=True)

    (character / "prompt.txt").write_text(
        "<CASTE> personality\n"
        "<NAMES> demo, test\n"
        "<SUMMARIZE_START>\n"
        "Demo character.\n"
        "<SUMMARIZE_END>",
        encoding="utf-8",
    )

    manager = CharacterManager(
        str(characters)
    )

    loaded = manager.load("demo")

    assert loaded.name == "demo"
    assert loaded.caste == "personality"
    assert loaded.aliases == [
        "demo",
        "test",
    ]
