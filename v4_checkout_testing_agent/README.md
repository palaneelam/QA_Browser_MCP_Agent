# Version 4: Checkout Testing Agent

## Purpose

Validate checkout readiness.

## Run

```powershell
python .\v4_checkout_testing_agent\main.py
```

## Inputs

```text
Product: saw
Report name: checkout_test_report.html
```

## Output

```text
v4_checkout_testing_agent/reports/checkout_test_report.html
v4_checkout_testing_agent/screenshots/
```

## Tests

- Homepage loads
- Product search
- Product details
- Add to cart
- Cart page
- Proceed to checkout button
- Checkout entry page
