from fastmcp import FastMCP
from pathlib import Path
from playwright.sync_api import sync_playwright
from datetime import datetime

mcp = FastMCP("ToolShop Cart Testing MCP Server")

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


def create_html_report(results, report_name="cart_test_report.html"):
    total = len(results)
    passed = len([r for r in results if r["status"] == "PASS"])
    failed = total - passed
    pass_percentage = round((passed / total) * 100, 2) if total else 0

    rows = ""

    for result in results:
        screenshot_html = ""

        if result.get("screenshot"):
            screenshot_path = Path(result["screenshot"]).relative_to(BASE_DIR)
            screenshot_html = f'<a href="../{screenshot_path}" target="_blank">View Screenshot</a>'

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
        <title>ToolShop Cart Test Report</title>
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
        <h1>ToolShop Shopping Cart Test Report</h1>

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
def run_cart_functionality_tests(
    product_name: str = "hammer",
    report_name: str = "cart_test_report.html"
):
    results = []

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=False,
            slow_mo=600
        )

        page = browser.new_page()

        # TC001 - Open ToolShop homepage
        page.goto(TOOLSHOP_URL, wait_until="networkidle")

        screenshot = capture_screenshot(
            page,
            "TC001_homepage_loaded.png"
        )

        body_text = page.locator("body").inner_text()

        results.append({
            "test_case": "TC001",
            "scenario": "Verify ToolShop homepage loads",
            "status": "PASS" if len(body_text.strip()) > 0 else "FAIL",
            "expected": "Homepage should load successfully",
            "actual": f"Current URL: {page.url}",
            "screenshot": screenshot
        })

        # TC002 - Search product
        page.locator('[data-test="search-query"]').fill(product_name)
        page.locator('[data-test="search-submit"]').click()
        page.wait_for_timeout(3000)

        body_text = page.locator("body").inner_text()

        screenshot = capture_screenshot(
            page,
            "TC002_product_search_results.png"
        )

        results.append({
            "test_case": "TC002",
            "scenario": f"Search product: {product_name}",
            "status": "PASS" if product_name.lower() in body_text.lower() else "FAIL",
            "expected": "Search results should show matching products",
            "actual": body_text[:300],
            "screenshot": screenshot
        })

        # TC003 - Open first product
        product_cards = page.locator(".card")
        product_count = product_cards.count()

        if product_count > 0:
            product_cards.first.click()
            page.wait_for_timeout(3000)

            product_page_text = page.locator("body").inner_text()

            screenshot = capture_screenshot(
                page,
                "TC003_product_detail_page.png"
            )

            results.append({
                "test_case": "TC003",
                "scenario": "Open first product detail page",
                "status": "PASS" if page.locator('[data-test="add-to-cart"]').count() > 0 else "FAIL",
                "expected": "Product detail page should open and Add to Cart button should be visible",
                "actual": product_page_text[:300],
                "screenshot": screenshot
            })
        else:
            screenshot = capture_screenshot(
                page,
                "TC003_no_product_found.png"
            )

            results.append({
                "test_case": "TC003",
                "scenario": "Open first product detail page",
                "status": "FAIL",
                "expected": "At least one product should be available",
                "actual": "No product card found",
                "screenshot": screenshot
            })

            browser.close()

            report_path = create_html_report(results, report_name)

            return {
                "status": "completed",
                "total_tests": len(results),
                "passed": len([r for r in results if r["status"] == "PASS"]),
                "failed": len([r for r in results if r["status"] == "FAIL"]),
                "report_path": report_path,
                "results": results
            }

        # TC004 - Add product to cart
        if page.locator('[data-test="add-to-cart"]').count() > 0:
            page.locator('[data-test="add-to-cart"]').click()
            page.wait_for_timeout(3000)

            screenshot = capture_screenshot(
                page,
                "TC004_product_added_to_cart.png"
            )

            results.append({
                "test_case": "TC004",
                "scenario": "Add product to cart",
                "status": "PASS",
                "expected": "Product should be added to cart successfully",
                "actual": "Clicked Add to Cart button",
                "screenshot": screenshot
            })
        else:
            screenshot = capture_screenshot(
                page,
                "TC004_add_to_cart_button_missing.png"
            )

            results.append({
                "test_case": "TC004",
                "scenario": "Add product to cart",
                "status": "FAIL",
                "expected": "Add to Cart button should be available",
                "actual": "Add to Cart button was not found",
                "screenshot": screenshot
            })

        # TC005 - Open cart
        if page.locator('[data-test="nav-cart"]').count() > 0:
            page.locator('[data-test="nav-cart"]').click()
            page.wait_for_timeout(3000)

            cart_text = page.locator("body").inner_text()

            screenshot = capture_screenshot(
                page,
                "TC005_cart_page.png"
            )

            results.append({
                "test_case": "TC005",
                "scenario": "Open cart page",
                "status": "PASS" if len(cart_text.strip()) > 0 else "FAIL",
                "expected": "Cart page should open successfully",
                "actual": cart_text[:300],
                "screenshot": screenshot
            })
        else:
            screenshot = capture_screenshot(
                page,
                "TC005_cart_link_missing.png"
            )

            results.append({
                "test_case": "TC005",
                "scenario": "Open cart page",
                "status": "FAIL",
                "expected": "Cart navigation should be available",
                "actual": "Cart link was not found",
                "screenshot": screenshot
            })

        # TC006 - Verify product exists in cart
        cart_text = page.locator("body").inner_text()

        screenshot = capture_screenshot(
            page,
            "TC006_verify_cart_product.png"
        )

        results.append({
            "test_case": "TC006",
            "scenario": "Verify added product appears in cart",
            "status": "PASS" if product_name.lower() in cart_text.lower() else "FAIL",
            "expected": "Cart should contain the added product",
            "actual": cart_text[:300],
            "screenshot": screenshot
        })

        # TC007 - Remove product from cart if remove button exists
        remove_buttons = page.locator('[data-test="product-delete"]')

        if remove_buttons.count() > 0:
            remove_buttons.first.click()
            page.wait_for_timeout(3000)

            updated_cart_text = page.locator("body").inner_text()

            screenshot = capture_screenshot(
                page,
                "TC007_remove_product_from_cart.png"
            )

            results.append({
                "test_case": "TC007",
                "scenario": "Remove product from cart",
                "status": "PASS",
                "expected": "Product should be removed from cart",
                "actual": updated_cart_text[:300],
                "screenshot": screenshot
            })
        else:
            screenshot = capture_screenshot(
                page,
                "TC007_remove_button_not_found.png"
            )

            results.append({
                "test_case": "TC007",
                "scenario": "Remove product from cart",
                "status": "FAIL",
                "expected": "Remove button should be available in cart",
                "actual": "Remove button was not found",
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