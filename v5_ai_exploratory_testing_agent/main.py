import asyncio
import sys
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent

sys.path.insert(0, str(CURRENT_DIR))
sys.path.insert(0, str(PROJECT_ROOT))

from mcp_client import (
    show_available_tools,
    run_ai_exploratory_tests_from_mcp
)


async def main():
    while True:
        print("\n")
        print("=" * 80)
        print("QA Browser MCP Agent - Version 5: AI Exploratory Testing Agent")
        print("=" * 80)

        print("1. Show Available MCP Tools")
        print("2. Run AI Exploratory Search Testing")
        print("0. Exit")

        choice = input("\nSelect Option: ")

        if choice == "1":
            await show_available_tools()

        elif choice == "2":
            user_goal = input(
                "\nEnter exploratory testing goal "
                "(default: Explore ToolShop search functionality): "
            ) or "Explore ToolShop search functionality"

            report_name = input(
                "Enter report file name "
                "(default: ai_exploratory_search_report.html): "
            ) or "ai_exploratory_search_report.html"

            print("\nRunning AI Exploratory Testing Agent...")

            result = await run_ai_exploratory_tests_from_mcp(
                user_goal,
                report_name
            )

            print("\nExecution Completed")
            print(f"Total Tests: {result.get('total_tests')}")
            print(f"Passed: {result.get('passed')}")
            print(f"Failed: {result.get('failed')}")
            print(f"Report: {result.get('report_path')}")

        elif choice == "0":
            print("\nExiting Version 5.")
            break

        else:
            print("\nInvalid option.")


if __name__ == "__main__":
    asyncio.run(main())