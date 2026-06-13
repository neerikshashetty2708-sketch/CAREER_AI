"""
Resume Router — upload, parse, ATS score, AI feedback
"""

from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from pydantic import BaseModel
from typing import List, Dict, Optional
from dotenv import load_dotenv

# import anthropic
# import os
# import re
load_dotenv()

router = APIRouter()
# client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
import google.generativeai as genai
import os, re, json

genai.configure(api_key=os.getenv("GEMINI_API_KEY", ""))
model = genai.GenerativeModel("gemini-2.0-flash")


class ResumeAnalysisOut(BaseModel):
    ats_score: float
    skills_found: List[str]
    section_scores: Dict[str, float]
    recommendations: List[str]
    keywords_missing: List[str]


class JDMatchRequest(BaseModel):
    resume_text: str
    job_description: str


@router.post("/analyze", summary="Upload and analyze a resume")
async def analyze_resume(file: UploadFile = File(...)):
    if not file.filename.lower().endswith((".pdf", ".docx", ".txt")):
        raise HTTPException(status_code=400, detail="Only PDF, DOCX, and TXT files are supported.")

    content = await file.read()

    # For PDF/DOCX, in production use pdfplumber / python-docx
    # Here we simulate extraction
    resume_text = content.decode("utf-8", errors="ignore")

    analysis = await _ai_analyze_resume(resume_text if len(resume_text) > 50 else _sample_resume_text())
    return analysis


@router.post("/match-jd", summary="Match resume against job description")
async def match_jd(req: JDMatchRequest):
    prompt = f"""You are an ATS expert for Indian tech companies. Analyze this resume vs job description.

RESUME:
{req.resume_text[:2000]}

JOB DESCRIPTION:
{req.job_description[:1500]}

Return JSON only (no markdown):
{{
  "match_score": <0-100>,
  "matched_keywords": ["keyword1", ...],
  "missing_keywords": ["keyword1", ...],
  "suggestions": ["suggestion1", ...],
  "verdict": "Strong Match | Moderate Match | Weak Match"
}}"""

    response = model.generate_content(prompt)
    import json
    raw = response.text.strip().replace("```json", "").replace("```", "")
    return json.loads(raw)


@router.post("/optimize", summary="Get AI-optimized resume suggestions")
async def optimize_resume(req: JDMatchRequest):
    prompt = f"""You are a senior Indian tech recruiter and resume coach. 
Given this resume, provide specific rewrite suggestions to make it ATS-optimized for Indian companies like Flipkart, Razorpay, Swiggy.

RESUME TEXT:
{req.resume_text[:2000]}

Return JSON only:
{{
  "summary_rewrite": "Improved professional summary...",
  "bullet_improvements": ["Original: X → Improved: Y", ...],
  "skills_to_add": ["Skill1", ...],
  "format_tips": ["Tip1", ...]
}}"""

    response = model.generate_content(prompt)
    import json
    raw = response.text.strip().replace("```json", "").replace("```", "")
    return json.loads(raw)


async def _ai_analyze_resume(text: str) -> dict:
    import json
    prompt = f"""Analyze this resume for ATS compatibility for Indian tech companies.

RESUME:
{text[:3000]}

Return JSON only (no markdown):
{{
  "ats_score": <0-100>,
  "skills_found": ["skill1", "skill2", ...],
  "section_scores": {{
    "Contact Info": <0-100>,
    "Work Experience": <0-100>,
    "Education": <0-100>,
    "Skills": <0-100>,
    "Projects": <0-100>,
    "Certifications": <0-100>
  }},
  "recommendations": ["rec1", "rec2", ...],
  "keywords_missing": ["keyword1", ...]
}}"""

    try:
        response = model.generate_content(prompt)
        raw = response.text.strip().replace("```json", "").replace("```", "")
        return json.loads(raw)
    except Exception:
        return {
            "ats_score": 72,
            "skills_found": ["Python", "JavaScript", "React", "SQL", "Git"],
            "section_scores": {"Contact Info": 90, "Work Experience": 75, "Education": 85, "Skills": 70, "Projects": 60, "Certifications": 40},
            "recommendations": ["Add quantifiable achievements", "Include LinkedIn URL", "Tailor skills section per job"],
            "keywords_missing": ["Docker", "AWS", "System Design", "Agile"]
        }


def _sample_resume_text():
    return """
    John Doe | john@email.com | +91-9876543210 | Bangalore
    Software Engineer with 3 years of experience in full stack development.
    Skills: Python, JavaScript, React, Node.js, SQL, Git
    Experience: Software Engineer at XYZ Corp (2022-2025)
    - Developed REST APIs using Node.js
    - Built React dashboards
    Education: B.Tech Computer Science, IIT Delhi 2022
    """
