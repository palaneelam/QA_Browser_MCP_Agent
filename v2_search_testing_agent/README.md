# Version 2: Search Testing Agent

## Purpose

Run search functionality tests and generate a professional HTML report.

## Run

```powershell
python .\v2_search_testing_agent\main.py
```

## Inputs

```text
Existing product: hammer
Invalid product: xyznotfound
Report name: search_test_report.html
```

## Output

```text
v2_search_testing_agent/reports/search_test_report.html
v2_search_testing_agent/screenshots/
```

## Tests

- Existing product search
- Invalid product search
- Blank search
- Special character search
