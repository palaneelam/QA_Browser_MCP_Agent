import asyncio
import sys
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent

sys.path.insert(0, str(CURRENT_DIR))
sys.path.insert(0, str(PROJECT_ROOT))

from mcp_client import (
    show_available_tools,
    run_cart_tests_from_mcp
)


async def main():
    while True:
        print("\n")
        print("=" * 70)
        print("QA Browser MCP Agent - Version 3: Cart Testing Agent")
        print("=" * 70)

        print("1. Show Available MCP Tools")
        print("2. Run Cart Functionality Tests")
        print("0. Exit")

        choice = input("\nSelect Option: ")

        if choice == "1":
            await show_available_tools()

        elif choice == "2":
            product_name = input(
                "\nEnter product name "
                "(default: hammer): "
            ) or "hammer"

            report_name = input(
                "Enter report file name "
                "(default: cart_test_report.html): "
            ) or "cart_test_report.html"

            print("\nRunning ToolShop Cart Functionality Tests...")

            result = await run_cart_tests_from_mcp(
                product_name,
                report_name
            )

            print("\nExecution Completed")
            print(f"Total Tests: {result.get('total_tests')}")
            print(f"Passed: {result.get('passed')}")
            print(f"Failed: {result.get('failed')}")
            print(f"Report: {result.get('report_path')}")

        elif choice == "0":
            print("\nExiting Version 3.")
            break

        else:
            print("\nInvalid option.")


if __name__ == "__main__":
    asyncio.run(main())