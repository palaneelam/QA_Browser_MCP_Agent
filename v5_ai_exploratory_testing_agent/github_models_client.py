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


def fallback_test_ideas(user_goal):
    goal = user_goal.lower()

    if "security" in goal or "xss" in goal or "sql" in goal:
        return {
            "test_ideas": [
                {"Test_ID": "AI-SEC-001", "Scenario": "SQL injection search", "Search_Query": "' OR '1'='1", "Expected_Behavior": "Application should not expose errors or unexpected results", "Risk": "SQL injection weakness"},
                {"Test_ID": "AI-SEC-002", "Scenario": "XSS script search", "Search_Query": "<script>alert(1)</script>", "Expected_Behavior": "Input should be handled safely", "Risk": "XSS vulnerability"},
                {"Test_ID": "AI-SEC-003", "Scenario": "HTML injection search", "Search_Query": "<h1>test</h1>", "Expected_Behavior": "HTML should not render as markup", "Risk": "HTML injection"},
                {"Test_ID": "AI-SEC-004", "Scenario": "Special symbols search", "Search_Query": "@#$%^&*", "Expected_Behavior": "Application should not crash", "Risk": "Input validation gap"},
                {"Test_ID": "AI-SEC-005", "Scenario": "Encoded input search", "Search_Query": "%3Cscript%3E", "Expected_Behavior": "Encoded payload should be handled safely", "Risk": "Encoding bypass"},
                {"Test_ID": "AI-SEC-006", "Scenario": "Path traversal-like input", "Search_Query": "../../admin", "Expected_Behavior": "Application should handle safely", "Risk": "Unexpected routing behavior"}
            ]
        }

    if "usability" in goal or "user" in goal:
        return {
            "test_ideas": [
                {"Test_ID": "AI-USAB-001", "Scenario": "Partial product name search", "Search_Query": "ham", "Expected_Behavior": "Relevant product suggestions/results should appear", "Risk": "Poor search discoverability"},
                {"Test_ID": "AI-USAB-002", "Scenario": "Typo search", "Search_Query": "hamer", "Expected_Behavior": "Application should handle typo gracefully", "Risk": "User frustration"},
                {"Test_ID": "AI-USAB-003", "Scenario": "Case insensitive search", "Search_Query": "HAMMER", "Expected_Behavior": "Results should match regardless of case", "Risk": "Search inconsistency"},
                {"Test_ID": "AI-USAB-004", "Scenario": "Blank search", "Search_Query": "", "Expected_Behavior": "Clear behavior should be shown", "Risk": "Confusing user experience"},
                {"Test_ID": "AI-USAB-005", "Scenario": "Search with leading/trailing spaces", "Search_Query": "  hammer  ", "Expected_Behavior": "Spaces should be trimmed or handled", "Risk": "Usability issue"},
                {"Test_ID": "AI-USAB-006", "Scenario": "Common product category search", "Search_Query": "tool", "Expected_Behavior": "Relevant products should appear", "Risk": "Low search relevance"}
            ]
        }

    if "boundary" in goal or "edge" in goal:
        return {
            "test_ideas": [
                {"Test_ID": "AI-BND-001", "Scenario": "Single character search", "Search_Query": "h", "Expected_Behavior": "Application should handle minimum input", "Risk": "Unexpected result volume"},
                {"Test_ID": "AI-BND-002", "Scenario": "Two character search", "Search_Query": "ha", "Expected_Behavior": "Application should return meaningful results", "Risk": "Search threshold issue"},
                {"Test_ID": "AI-BND-003", "Scenario": "Very long search", "Search_Query": "hammer" * 20, "Expected_Behavior": "Application should not crash", "Risk": "Input length issue"},
                {"Test_ID": "AI-BND-004", "Scenario": "Only spaces search", "Search_Query": "     ", "Expected_Behavior": "Application should handle spaces safely", "Risk": "Blank validation gap"},
                {"Test_ID": "AI-BND-005", "Scenario": "Numeric search", "Search_Query": "12345", "Expected_Behavior": "Application should handle numeric input", "Risk": "Unexpected filtering behavior"},
                {"Test_ID": "AI-BND-006", "Scenario": "Mixed alphanumeric search", "Search_Query": "hammer123", "Expected_Behavior": "Application should handle mixed input", "Risk": "Search parsing issue"}
            ]
        }

    return {
        "test_ideas": [
            {"Test_ID": "AI-FUNC-001", "Scenario": "Search valid product", "Search_Query": "hammer", "Expected_Behavior": "Relevant products should appear", "Risk": "Product not searchable"},
            {"Test_ID": "AI-FUNC-002", "Scenario": "Search another valid product", "Search_Query": "saw", "Expected_Behavior": "Relevant products should appear", "Risk": "Search inconsistency"},
            {"Test_ID": "AI-FUNC-003", "Scenario": "Search invalid product", "Search_Query": "xyznotfound", "Expected_Behavior": "No crash and graceful handling", "Risk": "Poor no-result behavior"},
            {"Test_ID": "AI-FUNC-004", "Scenario": "Partial search", "Search_Query": "pli", "Expected_Behavior": "Partial match should be handled", "Risk": "Weak search relevance"},
            {"Test_ID": "AI-FUNC-005", "Scenario": "Case variation search", "Search_Query": "HAMMER", "Expected_Behavior": "Case should not affect search", "Risk": "Case sensitivity bug"},
            {"Test_ID": "AI-FUNC-006", "Scenario": "Blank search", "Search_Query": "", "Expected_Behavior": "Application should handle blank input", "Risk": "Validation gap"}
        ]
    }


def call_github_models_json(prompt, user_goal=""):
    if not GITHUB_TOKEN:
        print("GITHUB_TOKEN not found. Running with goal-based fallback test ideas.")
        return fallback_test_ideas(user_goal)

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
        print("Running with goal-based fallback test ideas.")
        return fallback_test_ideas(user_goal)