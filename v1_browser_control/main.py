import asyncio
import sys
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent

sys.path.insert(0, str(CURRENT_DIR))
sys.path.insert(0, str(PROJECT_ROOT))

from mcp_client import (
    show_available_tools,
    open_toolshop_and_capture_screenshot_from_mcp,
    get_toolshop_homepage_info_from_mcp,
    verify_toolshop_homepage_loads_from_mcp
)


async def main():
    while True:
        print("\n")
        print("=" * 60)
        print("QA Browser MCP Agent - Version 1")
        print("=" * 60)

        print("1. Show Available MCP Tools")
        print("2. Open Toolshop and Capture Screenshot")
        print("3. Get Toolshop Homepage Info")
        print("4. Verify Toolshop Homepage Loads")
        print("0. Exit")

        choice = input("\nSelect Option: ")

        if choice == "1":
            await show_available_tools()

        elif choice == "2":
            file_name = input(
                "\nEnter screenshot file name "
                "(example: toolshop_homepage.png): "
            )

            result = await open_toolshop_and_capture_screenshot_from_mcp(
                file_name
            )

            print(result)

        elif choice == "3":
            result = await get_toolshop_homepage_info_from_mcp()
            print(result)

        elif choice == "4":
            result = await verify_toolshop_homepage_loads_from_mcp()
            print(result)

        elif choice == "0":
            print("\nExiting Browser MCP Agent.")
            break

        else:
            print("\nInvalid option.")


if __name__ == "__main__":
    asyncio.run(main())