from enum import StrEnum

class ListServerEventsType(StrEnum):
    AUTOMATION = "automation"
    DEGRADED = "degraded"
    FORGE_CALL = "forge_call"
    MCP_CALL = "mcp_call"
    REQUEST = "request"
    STREAM = "stream"
    SYSTEM = "system"
    WEBHOOK = "webhook"

    def __str__(self) -> str:
        return str(self.value)
