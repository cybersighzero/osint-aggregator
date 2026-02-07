import re

def is_valid_username(username: str) -> bool:
    return bool(re.match(r"^[a-zA-Z0-9-]{1,39}$", username))
