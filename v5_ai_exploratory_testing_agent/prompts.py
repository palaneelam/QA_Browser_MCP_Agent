def exploratory_search_prompt(user_goal):
    return f"""
You are a Senior Exploratory QA Engineer.

Application:
https://practicesoftwaretesting.com

User Goal:
{user_goal}

Create exploratory browser tests based specifically on the user goal.

Return ONLY valid JSON in this format:

{{
  "test_ideas": [
    {{
      "Test_ID": "AI-EXP-001",
      "Scenario": "Clear scenario name",
      "Search_Query": "search input to execute",
      "Expected_Behavior": "expected behavior",
      "Risk": "testing risk"
    }}
  ]
}}

Rules:
- Generate exactly 6 test ideas.
- Make tests different depending on the user goal.
- If the user asks for security testing, include SQL injection, XSS, and special input.
- If the user asks for usability testing, include typo, partial search, case sensitivity, and blank search.
- If the user asks for boundary testing, include long input, spaces, minimum text, maximum-like input.
- If the user asks for functional testing, include valid, invalid, blank, partial, and category-like searches.
- Use executable Search_Query values.
- Do not always return hammer, xyznotfound, blank, special character, and long text.
"""