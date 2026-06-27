# Troubleshooting Guide

## 1. Browser opens but next option says browser is not open

Cause: MCP STDIO starts a new server process for each call.

Fix: Use single-flow tools:

```text
run_search_functionality_tests()
run_cart_functionality_tests()
run_checkout_functionality_tests()
```

## 2. Unknown tool

Example:

```text
ToolError: Unknown tool: run_cart_functionality_tests
```

Cause: You are running the wrong version or the server does not expose that tool.

Fix:

```powershell
python .\v3_cart_testing_agent\main.py
```

Then choose:

```text
1. Show Available MCP Tools
```

## 3. MCP connection closed

Cause: MCP server crashed during startup.

Fix: Run server directly:

```powershell
python .\v5_ai_exploratory_testing_agent\mcp_servers\browser_server.py
```

## 4. Missing GitHub token

Example:

```text
openai.OpenAIError: Missing credentials
```

Fix: Create `.env` in project root:

```env
GITHUB_TOKEN=your_github_models_token_here
```

## 5. V5 gives the same result for every goal

Cause: Fallback test ideas are being used.

Fix: Configure `GITHUB_TOKEN` or use updated goal-based fallback logic with words like:

```text
security
usability
boundary
functional
```

## 6. GitHub Models rate limit

Example:

```text
RateLimitReached
```

Fix: Wait for quota reset or use fallback mode.

## 7. Page.goto timeout

Example:

```text
Page.goto: Timeout 30000ms exceeded
```

Fix:

```python
page.goto(
    TOOLSHOP_URL,
    wait_until="domcontentloaded",
    timeout=60000
)
page.wait_for_timeout(5000)
```

Also add:

```python
page.set_default_timeout(60000)
page.set_default_navigation_timeout(60000)
```

## 8. Proceed to checkout button not found

Fix with fallback selectors:

```python
checkout_button = page.locator('[data-test="proceed-1"]')

if checkout_button.count() == 0:
    checkout_button = page.get_by_text("Proceed to checkout", exact=False)

if checkout_button.count() == 0:
    checkout_button = page.get_by_role("button", name="Proceed to checkout")

if checkout_button.count() == 0:
    checkout_button = page.get_by_role("link", name="Proceed to checkout")
```

## 9. Screenshots not visible in HTML

Make sure report links are relative:

```html
../screenshots/file_name.png
```

## 10. Playwright browser missing

Fix:

```powershell
playwright install chromium
```

## 11. ModuleNotFoundError

Fix path setup in `main.py`:

```python
import sys
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent

sys.path.insert(0, str(CURRENT_DIR))
sys.path.insert(0, str(PROJECT_ROOT))
```

For server files:

```python
CURRENT_FILE = Path(__file__).resolve()
VERSION_DIR = CURRENT_FILE.parent.parent

sys.path.insert(0, str(VERSION_DIR))
```
