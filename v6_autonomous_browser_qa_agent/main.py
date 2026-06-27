import asyncio
import sys
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent

sys.path.insert(0, str(CURRENT_DIR))
sys.path.insert(0, str(PROJECT_ROOT))

from mcp_client import (
    show_available_tools,
    run_autonomous_browser_qa_from_mcp
)


async def main():
    while True:
        print("\n")
        print("=" * 80)
        print("QA Browser MCP Agent - Version 6: Autonomous Browser QA Agent")
        print("=" * 80)

        print("1. Show Available MCP Tools")
        print("2. Run Autonomous Browser QA")
        print("0. Exit")

        choice = input("\nSelect Option: ")

        if choice == "1":
            await show_available_tools()

        elif choice == "2":
            user_goal = input(
                "\nDescribe what you want the QA Agent to test "
                "(default: Test ToolShop search functionality like a senior QA engineer): "
            ) or "Test ToolShop search functionality like a senior QA engineer"

            report_name = input(
                "Enter report file name "
                "(default: autonomous_browser_qa_report.html): "
            ) or "autonomous_browser_qa_report.html"

            print("\nRunning Autonomous Browser QA Agent...")

            result = await run_autonomous_browser_qa_from_mcp(
                user_goal,
                report_name
            )

            print("\nExecution Completed")
            print(f"Total Tests: {result.get('total_tests')}")
            print(f"Passed: {result.get('passed')}")
            print(f"Failed: {result.get('failed')}")
            print(f"Report: {result.get('report_path')}")

        elif choice == "0":
            print("\nExiting Version 6.")
            break

        else:
            print("\nInvalid option.")


if __name__ == "__main__":
    asyncio.run(main())