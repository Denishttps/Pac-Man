

MAX_NAME_LENGTH = 10

def clean_name(name: str) -> str:
    """Normalize spaces and raise ValueError if the name is invalid."""
    words = name.split()
    name = " ".join(words)
    if not name:
        raise ValueError("Player name must not be empty")
    if len(name) > MAX_NAME_LENGTH:
        raise ValueError(
            f"Name is longer than {MAX_NAME_LENGTH} characters"
        )
    if not all(word.isascii() and word.isalnum() for word in words):
        raise ValueError("Use only English letters, digits and spaces")
    return name
