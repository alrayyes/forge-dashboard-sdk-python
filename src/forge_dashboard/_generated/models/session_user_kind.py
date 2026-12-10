from enum import StrEnum

class SessionUserKind(StrEnum):
    FORGE = "forge"
    PASSKEY = "passkey"

    def __str__(self) -> str:
        return str(self.value)
