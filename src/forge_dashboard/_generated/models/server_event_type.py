from enum import StrEnum

class ServerEventType(StrEnum):
    FORGE_CALL = "forge_call"
    MCP_CALL = "mcp_call"
    REQUEST = "request"
    STREAM = "stream"

    def __str__(self) -> str:
        return str(self.value)
