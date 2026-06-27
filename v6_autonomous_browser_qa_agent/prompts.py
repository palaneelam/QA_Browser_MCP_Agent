def autonomous_qa_plan_prompt(user_goal):
    return f"""
You are a Senior QA Architect and Autonomous Browser QA Agent.

Application:
https://practicesoftwaretesting.com

User Goal:
{user_goal}

Create an autonomous browser QA test plan.

Return ONLY valid JSON in this format:

{{
  "test_plan": [
    {{
      "Test_ID": "AUTO-QA-001",
      "Area": "Search",
      "Scenario": "Search for valid product",
      "Action_Type": "search",
      "Input": "hammer",
      "Expected_Behavior": "Relevant products should appear",
      "Risk": "Search may not return expected products"
    }}
  ],
  "qa_strategy": [
    {{
      "Area": "Functional",
      "Recommendation": "Validate positive and negative search behavior"
    }}
  ]
}}

Rules:
- Generate exactly 8 executable browser tests.
- Action_Type must be one of: search, blank_search, security_search, boundary_search.
- Focus on functional, negative, boundary, security, and usability testing.
- Use ToolShop-relevant executable inputs.
"""