

DEFAULT_COMMAND_RULES = """
Commands use this exact syntax:

<character:start>
<character:prompt>
<character:delete>
<character:create name | prompt>

A response may contain at most one command.

If a command is used, it must be the first token of the response.
""".strip()
