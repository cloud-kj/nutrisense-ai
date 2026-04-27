# app/services/gemini_service.py
import os
import json
import google.generativeai as genai
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

# Configure Gemini API
# Assumes GOOGLE_API_KEY is present in the environment
if "GOOGLE_API_KEY" in os.environ:
    genai.configure(api_key=os.environ["GOOGLE_API_KEY"])

MODEL_NAME = "gemini-1.5-flash"

def _clean_json_response(text: str) -> str:
    """Helper to remove markdown json blocks if present in the response"""
    text = text.strip()
    if text.startswith("```json"):
        text = text[7:]
    if text.startswith("```"):
        text = text[3:]
    if text.endswith("```"):
        text = text[:-3]
    return text.strip()

async def analyze_meal(meal_text: str) -> dict:
    """Analyzes a meal and estimates calories, macros, and health score."""
    prompt = f"""Analyze this meal: "{meal_text}"
Respond ONLY in valid JSON with these exact keys:
{{
"calories_estimate": <integer>,
"protein_g": <integer>,
"carbs_g": <integer>,
"fat_g": <integer>,
"health_score": <integer 1-10>,
"tip": "<one actionable improvement tip under 20 words>"
}}"""
    try:
        model = genai.GenerativeModel(MODEL_NAME)
        # Using synchronous generate_content because generate_content_async can 
        # sometimes have event loop quirks in older google-generativeai, 
        # but generate_content_async is supported. We'll use the async version for performance
        response = await model.generate_content_async(prompt)
        clean_json = _clean_json_response(response.text)
        return json.loads(clean_json)
    except Exception as e:
        raise ValueError(f"Failed to parse Gemini response: {str(e)}")

async def suggest_healthy_swap(food_item: str) -> dict:
    """Suggests 3 healthier alternatives for an Indian diet context."""
    prompt = f"""Suggest 3 healthier alternatives to "{food_item}" for an Indian diet context.
Respond ONLY in valid JSON:
{{
"swaps": [
{{"food": "<name>", "reason": "<why healthier, under 15 words>"}},
{{"food": "<name>", "reason": "<why healthier, under 15 words>"}},
{{"food": "<name>", "reason": "<why healthier, under 15 words>"}}
]
}}"""
    try:
        model = genai.GenerativeModel(MODEL_NAME)
        response = await model.generate_content_async(prompt)
        clean_json = _clean_json_response(response.text)
        return json.loads(clean_json)
    except Exception as e:
        raise ValueError(f"Failed to parse Gemini response: {str(e)}")

async def analyze_daily_pattern(meal_list: str) -> dict:
    """Identifies eating patterns and suggests action."""
    prompt = f"""Here are today's meals: {meal_list}
Identify ONE eating pattern and give ONE specific improvement suggestion.
Respond ONLY in JSON:
{{"pattern": "<observed pattern>", "suggestion": "<actionable tip under 25 words>"}}"""
    try:
        model = genai.GenerativeModel(MODEL_NAME)
        response = await model.generate_content_async(prompt)
        clean_json = _clean_json_response(response.text)
        return json.loads(clean_json)
    except Exception as e:
        raise ValueError(f"Failed to parse Gemini response: {str(e)}")
