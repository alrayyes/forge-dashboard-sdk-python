from enum import StrEnum

class GitHubAppFallbackSource(StrEnum):
    SERVER = "server"

    def __str__(self) -> str:
        return str(self.value)
