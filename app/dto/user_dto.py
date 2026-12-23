from dataclasses import dataclass

@dataclass
class UserCreateDTO:
    username: str
    password: str
