from agents import function_tool
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX
from agents.mcp import MCPServerStreamableHttp
from agents.realtime import RealtimeAgent

"""
When running the UI example locally, you can edit this file to change the setup. THe server
will use the agent returned from get_starting_agent() as the starting agent."""

### TOOLS


@function_tool
def get_weather(city: str) -> str:
    """Get the weather in a city."""
    return f"The weather in {city} is sunny."


def create_agents(mcp_servers=None):
    """Create the agents with optional MCP servers."""
    if mcp_servers is None:
        mcp_servers = []

    triage_agent = RealtimeAgent(
        name="Triage Agent",
        instructions=(
            f"{RECOMMENDED_PROMPT_PREFIX} "
            "You are a helpful triaging agent."
            "Use the MCP tools to answer the questions.If the client ask on the device which is not listed as available device,just reply unavailable."
            ""
        ),
        mcp_servers=mcp_servers,
    )

    return triage_agent


async def create_mcp_server():
    server = MCPServerStreamableHttp(
        name="Local MCP Server",
        params={
            "url": "http://localhost:7777/mcp",
            "timeout": 10,
        },
        cache_tools_list=True,
        max_retry_attempts=3,
    )
    await server.connect()
    return server


async def get_starting_agent(mcp_servers=None) -> RealtimeAgent:
    """Get the starting agent with optional MCP servers."""
    return create_agents(mcp_servers)
