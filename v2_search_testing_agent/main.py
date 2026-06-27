import asyncio
import sys
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent

sys.path.insert(0, str(CURRENT_DIR))
sys.path.insert(0, str(PROJECT_ROOT))

from mcp_client import (
    show_available_tools,
    run_search_tests_from_mcp
)


async def main():
    while True:
        print("\n")
        print("=" * 70)
        print("QA Browser MCP Agent - Version 2: Search Testing Agent")
        print("=" * 70)

        print("1. Show Available MCP Tools")
        print("2. Run Search Functionality Tests")
        print("0. Exit")

        choice = input("\nSelect Option: ")

        if choice == "1":
            await show_available_tools()

        elif choice == "2":
            existing_product = input(
                "\nEnter valid product name "
                "(default: hammer): "
            ) or "hammer"

            invalid_product = input(
                "Enter invalid product name "
                "(default: xyznotfound): "
            ) or "xyznotfound"

            report_name = input(
                "Enter report file name "
                "(default: search_test_report.html): "
            ) or "search_test_report.html"

            print("\nRunning ToolShop Search Functionality Tests...")

            result = await run_search_tests_from_mcp(
                existing_product,
                invalid_product,
                report_name
            )

            print("\nExecution Completed")
            print(f"Total Tests: {result.get('total_tests')}")
            print(f"Passed: {result.get('passed')}")
            print(f"Failed: {result.get('failed')}")
            print(f"Report: {result.get('report_path')}")

        elif choice == "0":
            print("\nExiting Version 2.")
            break

        else:
            print("\nInvalid option.")


if __name__ == "__main__":
    asyncio.run(main())