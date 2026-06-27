# Version 5: AI Exploratory Testing Agent

## Purpose

Use AI to generate exploratory search tests from a natural language goal.

## Run

```powershell
python .\v5_ai_exploratory_testing_agent\main.py
```

## Example Goals

```text
Perform security-oriented exploratory testing on ToolShop search
Explore ToolShop search from a usability perspective
Perform boundary testing on ToolShop search
Test ToolShop search functionality like a functional QA engineer
```

## Output

```text
v5_ai_exploratory_testing_agent/reports/ai_exploratory_search_report.html
v5_ai_exploratory_testing_agent/screenshots/
```

## Note

If all goals return the same results, fallback mode is being used. Configure `GITHUB_TOKEN` or use updated goal-based fallback logic.
