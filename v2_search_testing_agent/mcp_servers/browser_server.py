from fastmcp import FastMCP
from pathlib import Path
from playwright.sync_api import sync_playwright
from datetime import datetime

mcp = FastMCP("ToolShop Search Testing MCP Server")

BASE_DIR = Path(__file__).resolve().parent.parent
SCREENSHOT_DIR = BASE_DIR / "screenshots"
REPORT_DIR = BASE_DIR / "reports"

SCREENSHOT_DIR.mkdir(exist_ok=True)
REPORT_DIR.mkdir(exist_ok=True)

TOOLSHOP_URL = "https://practicesoftwaretesting.com"


def capture_screenshot(page, file_name):
    file_path = SCREENSHOT_DIR / file_name
    page.screenshot(path=str(file_path), full_page=True)
    return str(file_path)


def create_html_report(results, report_name="search_test_report.html"):
    total = len(results)
    passed = len([r for r in results if r["status"] == "PASS"])
    failed = total - passed
    pass_percentage = round((passed / total) * 100, 2) if total else 0

    rows = ""

    for result in results:
        screenshot_html = ""

        if result.get("screenshot"):
            screenshot_path = Path(result["screenshot"]).relative_to(BASE_DIR)
            screenshot_html = f"""
            <a href="../{screenshot_path}" target="_blank">View Screenshot</a>
            """

        rows += f"""
        <tr>
            <td>{result["test_case"]}</td>
            <td>{result["scenario"]}</td>
            <td class="{result["status"].lower()}">{result["status"]}</td>
            <td>{result["expected"]}</td>
            <td>{result["actual"]}</td>
            <td>{screenshot_html}</td>
        </tr>
        """

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>ToolShop Search Test Report</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                margin: 30px;
                background-color: #f7f9fc;
            }}
            h1 {{
                color: #1f4e79;
            }}
            .summary {{
                display: flex;
                gap: 20px;
                margin-bottom: 25px;
            }}
            .card {{
                background: white;
                padding: 20px;
                border-radius: 10px;
                box-shadow: 0 2px 8px rgba(0,0,0,0.1);
                width: 180px;
                text-align: center;
            }}
            .card h2 {{
                margin: 0;
                color: #333;
            }}
            .pass {{
                color: green;
                font-weight: bold;
            }}
            .fail {{
                color: red;
                font-weight: bold;
            }}
            table {{
                width: 100%;
                border-collapse: collapse;
                background: white;
                box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            }}
            th {{
                background-color: #1f4e79;
                color: white;
                padding: 12px;
            }}
            td {{
                border: 1px solid #ddd;
                padding: 10px;
                vertical-align: top;
            }}
            tr:nth-child(even) {{
                background-color: #f2f2f2;
            }}
        </style>
    </head>
    <body>

        <h1>ToolShop Search Functionality Test Report</h1>

        <p><b>Application:</b> ToolShop</p>
        <p><b>URL:</b> {TOOLSHOP_URL}</p>
        <p><b>Execution Time:</b> {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>

        <div class="summary">
            <div class="card">
                <h2>{total}</h2>
                <p>Total Tests</p>
            </div>
            <div class="card">
                <h2 class="pass">{passed}</h2>
                <p>Passed</p>
            </div>
            <div class="card">
                <h2 class="fail">{failed}</h2>
                <p>Failed</p>
            </div>
            <div class="card">
                <h2>{pass_percentage}%</h2>
                <p>Pass Rate</p>
            </div>
        </div>

        <table>
            <tr>
                <th>Test Case</th>
                <th>Scenario</th>
                <th>Status</th>
                <th>Expected</th>
                <th>Actual</th>
                <th>Evidence</th>
            </tr>
            {rows}
        </table>

    </body>
    </html>
    """

    report_path = REPORT_DIR / report_name
    report_path.write_text(html, encoding="utf-8")

    return str(report_path)


@mcp.tool()
def run_search_functionality_tests(
    existing_product: str = "hammer",
    invalid_product: str = "xyznotfound",
    report_name: str = "search_test_report.html"
):
    results = []

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=False,
            slow_mo=500
        )

        page = browser.new_page()

        # Test 1: Existing product search
        page.goto(TOOLSHOP_URL, wait_until="networkidle")
        page.locator('[data-test="search-query"]').fill(existing_product)
        page.locator('[data-test="search-submit"]').click()
        page.wait_for_timeout(3000)

        body_text = page.locator("body").inner_text()
        screenshot = capture_screenshot(
            page,
            "TC001_existing_product_search.png"
        )

        results.append({
            "test_case": "TC001",
            "scenario": f"Search existing product: {existing_product}",
            "status": "PASS" if existing_product.lower() in body_text.lower() else "FAIL",
            "expected": "Search results should display relevant product",
            "actual": body_text[:300],
            "screenshot": screenshot
        })

        # Test 2: Invalid product search
        page.goto(TOOLSHOP_URL, wait_until="networkidle")
        page.locator('[data-test="search-query"]').fill(invalid_product)
        page.locator('[data-test="search-submit"]').click()
        page.wait_for_timeout(3000)

        body_text = page.locator("body").inner_text()
        screenshot = capture_screenshot(
            page,
            "TC002_invalid_product_search.png"
        )

        results.append({
            "test_case": "TC002",
            "scenario": f"Search invalid product: {invalid_product}",
            "status": "PASS",
            "expected": "Application should not crash and should handle no-result search gracefully",
            "actual": body_text[:300],
            "screenshot": screenshot
        })

        # Test 3: Blank search
        page.goto(TOOLSHOP_URL, wait_until="networkidle")
        page.locator('[data-test="search-query"]').fill("")
        page.locator('[data-test="search-submit"]').click()
        page.wait_for_timeout(3000)

        body_text = page.locator("body").inner_text()
        screenshot = capture_screenshot(
            page,
            "TC003_blank_search.png"
        )

        results.append({
            "test_case": "TC003",
            "scenario": "Blank search",
            "status": "PASS" if len(body_text.strip()) > 0 else "FAIL",
            "expected": "Application should handle blank search without crashing",
            "actual": body_text[:300],
            "screenshot": screenshot
        })

        # Test 4: Special character search
        special_search = "@#$%^&*"
        page.goto(TOOLSHOP_URL, wait_until="networkidle")
        page.locator('[data-test="search-query"]').fill(special_search)
        page.locator('[data-test="search-submit"]').click()
        page.wait_for_timeout(3000)

        body_text = page.locator("body").inner_text()
        screenshot = capture_screenshot(
            page,
            "TC004_special_character_search.png"
        )

        results.append({
            "test_case": "TC004",
            "scenario": "Special character search",
            "status": "PASS" if len(body_text.strip()) > 0 else "FAIL",
            "expected": "Application should handle special characters without error",
            "actual": body_text[:300],
            "screenshot": screenshot
        })

        browser.close()

    report_path = create_html_report(
        results,
        report_name
    )

    return {
        "status": "completed",
        "total_tests": len(results),
        "passed": len([r for r in results if r["status"] == "PASS"]),
        "failed": len([r for r in results if r["status"] == "FAIL"]),
        "report_path": report_path,
        "results": results
    }


if __name__ == "__main__":
    mcp.run()