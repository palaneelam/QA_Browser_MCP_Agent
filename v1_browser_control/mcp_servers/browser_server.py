from fastmcp import FastMCP
from pathlib import Path
from playwright.sync_api import sync_playwright

mcp = FastMCP("QA Browser MCP Server")

BASE_DIR = Path(__file__).resolve().parent.parent
SCREENSHOT_DIR = BASE_DIR / "screenshots"
SCREENSHOT_DIR.mkdir(exist_ok=True)

TOOLSHOP_URL = "https://practicesoftwaretesting.com"


@mcp.tool()
def open_toolshop_and_capture_screenshot(
    file_name: str = "toolshop_homepage.png"
):
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=False,
            slow_mo=500
        )

        page = browser.new_page()

        page.goto(
            TOOLSHOP_URL,
            wait_until="networkidle"
        )

        file_path = SCREENSHOT_DIR / file_name

        page.screenshot(
            path=str(file_path),
            full_page=True
        )

        result = {
            "status": "success",
            "message": "Toolshop opened and screenshot captured",
            "url": page.url,
            "title": page.title(),
            "screenshot": str(file_path)
        }

        browser.close()

        return result


@mcp.tool()
def get_toolshop_homepage_info():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=True
        )

        page = browser.new_page()

        page.goto(
            TOOLSHOP_URL,
            wait_until="networkidle"
        )

        result = {
            "status": "success",
            "url": page.url,
            "title": page.title(),
            "page_text_preview": page.locator("body").inner_text()[:1000]
        }

        browser.close()

        return result


@mcp.tool()
def verify_toolshop_homepage_loads():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=True
        )

        page = browser.new_page()

        page.goto(
            TOOLSHOP_URL,
            wait_until="networkidle"
        )

        title = page.title()
        url = page.url
        body_text = page.locator("body").inner_text()

        checks = {
            "url_contains_practicesoftwaretesting": "practicesoftwaretesting" in url,
            "page_has_visible_text": len(body_text.strip()) > 0,
            "title_available": len(title.strip()) > 0
        }

        result = {
            "status": "success",
            "url": url,
            "title": title,
            "checks": checks
        }

        browser.close()

        return result


if __name__ == "__main__":
    mcp.run()