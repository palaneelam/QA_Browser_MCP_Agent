# Architecture

## Core MCP Flow

```text
User
 ↓
main.py
 ↓
mcp_client.py
 ↓
PythonStdioTransport
 ↓
mcp_servers/browser_server.py
 ↓
Playwright
 ↓
Chrome Browser
 ↓
ToolShop Website
```

## AI Flow for V5 and V6

```text
User Goal
 ↓
GitHub Models API
 ↓
AI Test Ideas / AI Test Plan
 ↓
Browser MCP Tool
 ↓
Playwright Execution
 ↓
Screenshots
 ↓
HTML Report
```

## Why Single-Flow Tools Are Used

Browser automation needs state. In STDIO MCP, each tool call may start a new server process. Because of that, separate tools like `open_browser()` and `navigate()` may lose state.

The stable design is:

```text
run_search_functionality_tests()
run_cart_functionality_tests()
run_checkout_functionality_tests()
run_ai_exploratory_search_tests()
run_autonomous_browser_qa()
```
