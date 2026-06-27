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
    server_path = get_server_path()

    return PythonStdioTransport(
        script_path=str(server_path),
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


async def open_toolshop_and_capture_screenshot_from_mcp(file_name):
    return await call_mcp_tool(
        "open_toolshop_and_capture_screenshot",
        {
            "file_name": file_name
        }
    )


async def get_toolshop_homepage_info_from_mcp():
    return await call_mcp_tool(
        "get_toolshop_homepage_info"
    )


async def verify_toolshop_homepage_loads_from_mcp():
    return await call_mcp_tool(
        "verify_toolshop_homepage_loads"
    )