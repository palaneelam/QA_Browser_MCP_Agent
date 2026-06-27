import sys
from pathlib import Path
from datetime import datetime
from fastmcp import FastMCP
from playwright.sync_api import sync_playwright

CURRENT_FILE = Path(__file__).resolve()
VERSION_DIR = CURRENT_FILE.parent.parent

sys.path.insert(0, str(VERSION_DIR))

from github_models_client import call_github_models_json
from prompts import exploratory_search_prompt

mcp = FastMCP("ToolShop AI Exploratory Testing MCP Server")

BASE_DIR = VERSION_DIR
SCREENSHOT_DIR = BASE_DIR / "screenshots"
REPORT_DIR = BASE_DIR / "reports"

SCREENSHOT_DIR.mkdir(exist_ok=True)
REPORT_DIR.mkdir(exist_ok=True)

TOOLSHOP_URL = "https://practicesoftwaretesting.com"


def open_toolshop(page):
    page.set_default_timeout(60000)
    page.set_default_navigation_timeout(60000)

    page.goto(
        TOOLSHOP_URL,
        wait_until="domcontentloaded",
        timeout=60000
    )

    page.wait_for_timeout(5000)


def capture_screenshot(page, file_name):
    file_path = SCREENSHOT_DIR / file_name
    page.screenshot(path=str(file_path), full_page=True)
    return str(file_path)


def create_html_report(results, ai_test_ideas, report_name):
    total = len(results)
    passed = len([r for r in results if r["status"] == "PASS"])
    failed = total - passed
    pass_percentage = round((passed / total) * 100, 2) if total else 0

    ai_rows = ""
    for idea in ai_test_ideas:
        ai_rows += f"""
        <tr>
            <td>{idea.get("Test_ID")}</td>
            <td>{idea.get("Scenario")}</td>
            <td>{idea.get("Search_Query")}</td>
            <td>{idea.get("Expected_Behavior")}</td>
            <td>{idea.get("Risk")}</td>
        </tr>
        """

    result_rows = ""
    for result in results:
        screenshot_html = ""

        if result.get("screenshot"):
            screenshot_path = Path(result["screenshot"]).relative_to(BASE_DIR)
            screenshot_html = f'<a href="../{screenshot_path}" target="_blank">View Screenshot</a>'

        result_rows += f"""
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
        <title>ToolShop AI Exploratory Test Report</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                margin: 30px;
                background-color: #f7f9fc;
            }}
            h1, h2 {{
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
            .pass {{ color: green; font-weight: bold; }}
            .fail {{ color: red; font-weight: bold; }}
            table {{
                width: 100%;
                border-collapse: collapse;
                background: white;
                margin-bottom: 30px;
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
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
        </style>
    </head>
    <body>

        <h1>ToolShop AI Exploratory Testing Report</h1>

        <p><b>Application:</b> ToolShop</p>
        <p><b>URL:</b> {TOOLSHOP_URL}</p>
        <p><b>Execution Time:</b> {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>

        <div class="summary">
            <div class="card"><h2>{total}</h2><p>Total Tests</p></div>
            <div class="card"><h2 class="pass">{passed}</h2><p>Passed</p></div>
            <div class="card"><h2 class="fail">{failed}</h2><p>Failed</p></div>
            <div class="card"><h2>{pass_percentage}%</h2><p>Pass Rate</p></div>
        </div>

        <h2>AI Generated Exploratory Test Ideas</h2>
        <table>
            <tr>
                <th>Test ID</th>
                <th>Scenario</th>
                <th>Search Query</th>
                <th>Expected Behavior</th>
                <th>Risk</th>
            </tr>
            {ai_rows}
        </table>

        <h2>Execution Results</h2>
        <table>
            <tr>
                <th>Test Case</th>
                <th>Scenario</th>
                <th>Status</th>
                <th>Expected</th>
                <th>Actual</th>
                <th>Evidence</th>
            </tr>
            {result_rows}
        </table>

    </body>
    </html>
    """

    report_path = REPORT_DIR / report_name
    report_path.write_text(html, encoding="utf-8")
    return str(report_path)


@mcp.tool()
def run_ai_exploratory_search_tests(user_goal: str = "Explore ToolShop search functionality",report_name: str = "ai_exploratory_search_report.html"):
    ai_response = call_github_models_json(exploratory_search_prompt(user_goal),user_goal)

    test_ideas = ai_response.get("test_ideas", [])
    results = []

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, slow_mo=600)
        page = browser.new_page()

        for index, idea in enumerate(test_ideas, start=1):
            test_id = idea.get("Test_ID", f"AI-EXP-{index:03}")
            query = idea.get("Search_Query", "")
            scenario = idea.get("Scenario", "Exploratory search test")
            expected = idea.get("Expected_Behavior", "Application should behave correctly")

            open_toolshop(page)

            page.locator('[data-test="search-query"]').fill(query)
            page.locator('[data-test="search-submit"]').click()
            page.wait_for_timeout(3000)

            body_text = page.locator("body").inner_text()

            screenshot = capture_screenshot(
                page,
                f"{test_id}_screenshot.png"
            )

            status = "PASS" if len(body_text.strip()) > 0 else "FAIL"

            if query and query.lower() in ["hammer", "pliers", "saw"]:
                status = "PASS" if query.lower() in body_text.lower() else "FAIL"

            results.append({
                "test_case": test_id,
                "scenario": scenario,
                "status": status,
                "expected": expected,
                "actual": body_text[:300],
                "screenshot": screenshot
            })

        browser.close()

    report_path = create_html_report(
        results,
        test_ideas,
        report_name
    )

    return {
        "status": "completed",
        "total_tests": len(results),
        "passed": len([r for r in results if r["status"] == "PASS"]),
        "failed": len([r for r in results if r["status"] == "FAIL"]),
        "report_path": report_path,
        "ai_test_ideas": test_ideas,
        "results": results
    }


if __name__ == "__main__":
    mcp.run()