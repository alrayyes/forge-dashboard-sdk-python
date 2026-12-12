from enum import StrEnum

class ListServerEventsType(StrEnum):
    AUTOMATION = "automation"
    FORGE_CALL = "forge_call"
    MCP_CALL = "mcp_call"
    REQUEST = "request"
    STREAM = "stream"
    WEBHOOK = "webhook"

    def __str__(self) -> str:
        return str(self.value)
