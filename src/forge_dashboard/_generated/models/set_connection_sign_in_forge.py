from enum import StrEnum

class SetConnectionSignInForge(StrEnum):
    FORGEJO = "forgejo"
    GITHUB = "github"

    def __str__(self) -> str:
        return str(self.value)
