"""An MCP server that lets Claude Code read the help-desk tickets (chapter 16).

Claude Code starts this script and talks to it over standard input and output.
The server can only read tickets. It can't change or delete them.
"""
import sys
from pathlib import Path

# Let this script import the app package from the folder above.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from mcp.server.mcpserver import MCPServer  # noqa: E402

from app import tickets  # noqa: E402

server = MCPServer("helpdesk-tickets")


@server.tool()
def list_open_tickets() -> list[dict]:
    """List every open help-desk ticket, oldest first."""
    return tickets.list_open(tickets.connect())


@server.tool()
def get_ticket(ticket_id: str) -> dict:
    """Return one ticket by its ID, such as GH-1041."""
    ticket = tickets.get_ticket(tickets.connect(), ticket_id)
    if ticket is None:
        raise ValueError(f"No ticket with ID {ticket_id}")
    return ticket


if __name__ == "__main__":
    server.run()
