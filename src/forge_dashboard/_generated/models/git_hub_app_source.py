from enum import StrEnum

class GitHubAppSource(StrEnum):
    SAVED = "saved"
    SERVER = "server"

    def __str__(self) -> str:
        return str(self.value)
