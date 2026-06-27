import os
import json
import re
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")


def clean_json_response(text):
    text = text.strip()

    if text.startswith("```json"):
        text = text.replace("```json", "").replace("```", "").strip()
    elif text.startswith("```"):
        text = text.replace("```", "").strip()

    match = re.search(r"\{.*\}", text, re.DOTALL)
    return match.group(0) if match else text


def fallback_autonomous_plan(user_goal):
    return {
        "test_plan": [
            {
                "Test_ID": "AUTO-QA-001",
                "Area": "Search",
                "Scenario": "Search existing product",
                "Action_Type": "search",
                "Input": "hammer",
                "Expected_Behavior": "Relevant products should appear",
                "Risk": "Product search may fail"
            },
            {
                "Test_ID": "AUTO-QA-002",
                "Area": "Search",
                "Scenario": "Search another valid product",
                "Action_Type": "search",
                "Input": "saw",
                "Expected_Behavior": "Relevant products should appear",
                "Risk": "Search may be inconsistent"
            },
            {
                "Test_ID": "AUTO-QA-003",
                "Area": "Negative",
                "Scenario": "Search invalid product",
                "Action_Type": "search",
                "Input": "xyznotfound",
                "Expected_Behavior": "No-result search should be handled gracefully",
                "Risk": "Poor no-result handling"
            },
            {
                "Test_ID": "AUTO-QA-004",
                "Area": "Boundary",
                "Scenario": "Blank search",
                "Action_Type": "blank_search",
                "Input": "",
                "Expected_Behavior": "Application should not crash",
                "Risk": "Blank input may trigger unexpected behavior"
            },
            {
                "Test_ID": "AUTO-QA-005",
                "Area": "Security",
                "Scenario": "XSS input search",
                "Action_Type": "security_search",
                "Input": "<script>alert(1)</script>",
                "Expected_Behavior": "Input should be handled safely",
                "Risk": "XSS vulnerability"
            },
            {
                "Test_ID": "AUTO-QA-006",
                "Area": "Security",
                "Scenario": "SQL-like input search",
                "Action_Type": "security_search",
                "Input": "' OR '1'='1",
                "Expected_Behavior": "Application should not expose errors",
                "Risk": "Injection weakness"
            },
            {
                "Test_ID": "AUTO-QA-007",
                "Area": "Boundary",
                "Scenario": "Very long search input",
                "Action_Type": "boundary_search",
                "Input": "hammerhammerhammerhammerhammerhammerhammerhammerhammerhammer",
                "Expected_Behavior": "Application should handle long input",
                "Risk": "Input length issue"
            },
            {
                "Test_ID": "AUTO-QA-008",
                "Area": "Usability",
                "Scenario": "Search with leading and trailing spaces",
                "Action_Type": "search",
                "Input": "  hammer  ",
                "Expected_Behavior": "Search should trim or handle spaces",
                "Risk": "Poor user experience"
            }
        ],
        "qa_strategy": [
            {
                "Area": "Functional Coverage",
                "Recommendation": "Validate valid, invalid, blank, and partial searches."
            },
            {
                "Area": "Security Coverage",
                "Recommendation": "Validate XSS and injection-like inputs are handled safely."
            },
            {
                "Area": "Usability Coverage",
                "Recommendation": "Validate user-friendly behavior for typos, spaces, and no-result searches."
            }
        ]
    }


def call_github_models_json(prompt, user_goal=""):
    if not GITHUB_TOKEN:
        print("GITHUB_TOKEN not found. Running with fallback autonomous QA plan.")
        return fallback_autonomous_plan(user_goal)

    try:
        client = OpenAI(
            base_url="https://models.inference.ai.azure.com",
            api_key=GITHUB_TOKEN
        )

        response = client.chat.completions.create(
            model="gpt-4.1",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            response_format={"type": "json_object"}
        )

        raw_text = response.choices[0].message.content
        return json.loads(clean_json_response(raw_text))

    except Exception as e:
        print(f"GitHub Models call failed: {e}")
        print("Running with fallback autonomous QA plan.")
        return fallback_autonomous_plan(user_goal)