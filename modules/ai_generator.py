import json
import re
from typing import Any, Dict, Optional

from google import genai
from google.genai import types

from config import get_gemini_api_key

LLM_MODELS = (
    "gemini-3.5-flash-lite",
    "gemini-3.1-flash-lite",
    "gemini-2.5-flash",
    "gemini-2.0-flash",
)


def get_gemini_client() -> Optional[Any]:
    api_key = get_gemini_api_key()
    if not api_key:
        return None
    try:
        return genai.Client(api_key=api_key)
    except Exception:
        return None


def _clean_json(raw: str) -> str:
    match = re.search(r"```(?:json)?\s*(.*?)\s*```", (raw or "").strip(), re.DOTALL)
    return match.group(1).strip() if match else (raw or "").strip()


def _call_llm_json(prompt: str, temperature: float = 0.6) -> Optional[Dict[str, Any]]:
    client = get_gemini_client()
    if client is None:
        return None

    for model_name in LLM_MODELS:
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    temperature=temperature,
                ),
            )
            if getattr(response, "text", None):
                return json.loads(_clean_json(response.text))
        except Exception:
            continue
    return None


def generate_question(subject: str, topic: str, target_role: str, company: str) -> Dict[str, Any]:
    prompt = f"""You are an expert technical interviewer for top tech companies.
Target Role: {target_role}
Target Company: {company}
Subject: {subject}
Topic: {topic}

Generate a challenging, unique interview question (theoretical, coding logic, or scenario-based)
benchmarked for the Target Role and Company.

Format strictly as JSON:
{{
  "question_text": "The detailed question",
  "question_type": "coding" | "theory" | "scenario",
  "ideal_answer_outline": "Key points, complexity, and edge cases expected"
}}"""

    parsed = _call_llm_json(prompt, temperature=0.7)
    if parsed and "question_text" in parsed:
        return parsed

    return {
        "question_text": f"[{company} • {target_role}] Explain the core design trade-offs, time/space complexity, and common edge cases in {topic} ({subject}).",
        "question_type": "scenario",
        "ideal_answer_outline": f"Cover fundamentals of {topic}, algorithmic complexity, failure handling, and real-world scaling.",
    }


def evaluate_answer(question_text: str, user_answer: str, ideal_answer_outline: str) -> Dict[str, Any]:
    prompt = f"""Evaluate a candidate's answer to an interview question.
Question: {question_text}
Ideal Expected Points: {ideal_answer_outline}
Candidate's Answer: {user_answer}

Format strictly as JSON:
{{
  "score_out_of_10": <number>,
  "feedback": "Detailed constructive feedback",
  "recommendations": "Concrete areas to improve"
}}"""

    parsed = _call_llm_json(prompt, temperature=0.3)
    if parsed and "score_out_of_10" in parsed:
        return parsed

    word_count = len((user_answer or "").split())
    fallback_score = min(8, max(3, word_count // 12 + 3)) if word_count > 5 else 2
    return {
        "score_out_of_10": fallback_score,
        "feedback": "Offline evaluation mode: Your response structure was recorded. Add GEMINI_API_KEY in Streamlit Secrets for deep AI rubric grading.",
        "recommendations": f"Ensure your answer explicitly covers: {ideal_answer_outline}",
    }
