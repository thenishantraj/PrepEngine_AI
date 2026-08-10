import os
import json
from google import genai
from google.genai import types
from config import GEMINI_API_KEY

def get_gemini_client():
    if not GEMINI_API_KEY:
        raise ValueError("GEMINI_API_KEY is not set in environment variables.")
    return genai.Client(api_key=GEMINI_API_KEY)

def generate_question(subject, topic, target_role, company):
    client = get_gemini_client()
    
    prompt = f"""
    You are an expert technical interviewer for top tech companies.
    Target Role: {target_role}
    Target Company: {company} (e.g., FAANG, Indian MNCs like TCS/Infosys, Startups, GATE level)
    Subject: {subject}
    Topic: {topic}
    
    Generate a highly challenging, completely UNIQUE interview question (either theoretical, coding logic, or scenario-based).
    DO NOT repeat standard questions. Ensure it is benchmarked accurately for the Target Role and Target Company.
    Use web search grounding to include recent trends, exact patterns asked by the company, or real-world constraints.
    
    Format the response strictly as JSON:
    {{
        "question_text": "The actual detailed question",
        "question_type": "coding" | "theory" | "scenario",
        "ideal_answer_outline": "Detailed key points, logic, or edge cases expected in the answer"
    }}
    """
    
    try:
        response = client.models.generate_content(
            model='gemini-3.1-flash-lite',
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=0.8,
                tools=[types.Tool(google_search=types.GoogleSearch())]
            ),
        )
        return json.loads(response.text)
    except Exception as e:
        print(f"Error parsing Gemini response: {e}")
        return {
            "question_text": "Could not generate question due to an error.",
            "question_type": "theory",
            "ideal_answer_outline": "N/A"
        }

def evaluate_answer(question_text, user_answer, ideal_answer_outline):
    client = get_gemini_client()
    
    prompt = f"""
    You are evaluating a candidate's answer to an interview question.
    
    Question: {question_text}
    Ideal Expected Points: {ideal_answer_outline}
    Candidate's Answer: {user_answer}
    
    Evaluate the logic, completeness, and edge cases (if it's code).
    Format strictly as JSON:
    {{
        "score_out_of_10": <number>,
        "feedback": "Detailed constructive feedback",
        "recommendations": "Areas to improve"
    }}
    """
    
    try:
        response = client.models.generate_content(
            model='gemini-3.1-flash-lite',
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=0.4
            ),
        )
        return json.loads(response.text)
    except Exception as e:
        return {
            "score_out_of_10": 0,
            "feedback": "Error evaluating answer.",
            "recommendations": ""
        }
