from app.core.commands import CommandParser



def test_command_parser_with_argument():
    parser = CommandParser()

    commands = parser.parse(
        "<personality_creator:create "
        "detective | <CASTE> personality>"
    )

    assert len(commands) == 1
    assert (
        commands[0].character_name
        == "personality_creator"
    )
    assert commands[0].action == "create"
    assert (
        commands[0].argument
        == "detective | <CASTE> personality"
    )
