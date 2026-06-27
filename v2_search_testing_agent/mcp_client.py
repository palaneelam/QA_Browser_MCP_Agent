from pathlib import Path

from fastmcp import Client
from fastmcp.client.transports import PythonStdioTransport


def get_server_path():
    return (
        Path(__file__).resolve().parent
        / "mcp_servers"
        / "browser_server.py"
    )


def create_transport():
    return PythonStdioTransport(
        script_path=str(get_server_path()),
        env={
            "PYTHONIOENCODING": "utf-8",
            "PYTHONUTF8": "1"
        }
    )


async def call_mcp_tool(tool_name, arguments=None):
    transport = create_transport()
    client = Client(transport)

    async with client:
        result = await client.call_tool(
            tool_name,
            arguments or {}
        )

        if hasattr(result, "data"):
            return result.data

        if hasattr(result, "structured_content"):
            return result.structured_content

        return result


async def show_available_tools():
    transport = create_transport()
    client = Client(transport)

    async with client:
        tools = await client.list_tools()

        print("\nAvailable MCP Tools:")
        for tool in tools:
            print(f"- {tool.name}")


async def run_search_tests_from_mcp(existing_product,invalid_product,report_name):
    return await call_mcp_tool(
        "run_search_functionality_tests",
        {
            "existing_product": existing_product,
            "invalid_product": invalid_product,
            "report_name": report_name
        }
    )