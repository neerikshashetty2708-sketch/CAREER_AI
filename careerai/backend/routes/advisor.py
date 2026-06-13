# """AI Career Advisor Router — streaming chat with Indian job market context"""
# from fastapi import APIRouter
# from fastapi.responses import StreamingResponse
# from pydantic import BaseModel
# from typing import List, Optional
# import anthropic, os, json

# router = APIRouter()
# client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY", ""))

# SYSTEM_PROMPT = """You are CareerAI, an expert Indian tech job market advisor.
# Specialise in:
# - Salary benchmarking in LPA (Lakhs Per Annum) for Indian roles
# - Indian companies: TCS, Infosys, Wipro, Flipkart, Razorpay, Swiggy, Zomato, Ola, Zepto, CRED, PhonePe, Google India
# - Notice period negotiation (30/60/90 days common in India)
# - ESOP evaluation at Indian startups
# - ATS resume optimization for Naukri, LinkedIn, Cutshort
# - Career transitions in Indian IT landscape
# - Mock interview prep for Indian tech companies
# - Job market trends in Bangalore, Mumbai, Hyderabad, Pune, Delhi NCR
# Be concise, practical, and India-specific. Always use ₹ and LPA format for salaries."""


# class ChatMessage(BaseModel):
#     role: str
#     content: str


# class ChatRequest(BaseModel):
#     messages: List[ChatMessage]


# class RoadmapRequest(BaseModel):
#     current_role: str
#     target_role: str
#     experience_years: float


# class LearningPlanRequest(BaseModel):
#     role: str
#     skill_gaps: List[str]
#     experience: str


# @router.post("/chat", summary="Chat with AI career advisor")
# async def chat(req: ChatRequest):
#     try:
#         msg = client.messages.create(
#             model="claude-sonnet-4-20250514",
#             max_tokens=800,
#             system=SYSTEM_PROMPT,
#             messages=[{"role": m.role, "content": m.content} for m in req.messages]
#         )
#         return {"reply": msg.content[0].text}
#     except Exception as e:
#         return {"reply": f"Service temporarily unavailable: {str(e)}"}


# @router.post("/roadmap", summary="Generate AI career roadmap")
# async def generate_roadmap(req: RoadmapRequest):
#     prompt = f"""Create a career roadmap from {req.current_role} to {req.target_role} for someone with {req.experience_years} years of experience in India.
# Include salary growth in LPA at each stage and Indian company targets.

# Return JSON only:
# [{{"stage":"...", "timeline":"...", "salary_range":"₹X-YL LPA", "skills":["..."], "companies":"...", "milestone":"..."}}]"""
#     try:
#         msg = client.messages.create(model="claude-sonnet-4-20250514", max_tokens=900, messages=[{"role":"user","content":prompt}])
#         raw = msg.content[0].text.strip().replace("```json","").replace("```","")
#         return {"roadmap": json.loads(raw)}
#     except Exception:
#         return {"roadmap": []}


# @router.post("/learning-plan", summary="Generate personalized learning plan")
# async def learning_plan(req: LearningPlanRequest):
#     prompt = f"""Create a 12-week learning plan for a {req.experience} {req.role} in India with skill gaps: {', '.join(req.skill_gaps)}.
# Use Indian resources (NPTEL, Udemy India, YouTube channels). Include LPA impact.

# Return JSON only:
# [{{"week_range":"Week 1-2","focus":"...","resources":"...","goal":"...","lpa_impact":"..."}}]"""
#     try:
#         msg = client.messages.create(model="claude-sonnet-4-20250514", max_tokens=900, messages=[{"role":"user","content":prompt}])
#         raw = msg.content[0].text.strip().replace("```json","").replace("```","")
#         return {"plan": json.loads(raw)}
#     except Exception:
#         return {"plan": []}
"""AI Career Advisor Router — powered by Google Gemini"""
from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Optional
from dotenv import load_dotenv
import google.generativeai as genai
import os, json

load_dotenv()
router = APIRouter()

genai.configure(api_key=os.getenv("GEMINI_API_KEY", ""))
model = genai.GenerativeModel("gemini-2.0-flash")

SYSTEM_PROMPT = """You are CareerAI, an expert Indian tech job market advisor.
Specialise in:
- Salary benchmarking in LPA (Lakhs Per Annum)
- Indian companies: TCS, Infosys, Wipro, Flipkart, Razorpay, Swiggy, Zomato, CRED, PhonePe, Google India
- Notice period negotiation (30/60/90 days common in India)
- ESOP evaluation at Indian startups
- ATS resume optimization for Naukri, LinkedIn, Cutshort
- Career transitions in Indian IT landscape
- Mock interview prep for Indian tech companies
- Job market in Bangalore, Mumbai, Hyderabad, Pune, Delhi NCR
Be concise, practical, and India-specific. Always use ₹ and LPA format for salaries."""


class ChatMessage(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    messages: List[ChatMessage]

class RoadmapRequest(BaseModel):
    current_role: str
    target_role: str
    experience_years: float

class LearningPlanRequest(BaseModel):
    role: str
    skill_gaps: List[str]
    experience: str


# @router.post("/chat")
# async def chat(req: ChatRequest):
#     try:
#         # Build conversation history for Gemini
#         history = []
#         messages = req.messages

#         # Separate system context from conversation
#         for m in messages[:-1]:  # all except last
#             role = "user" if m.role == "user" else "model"
#             history.append({"role": role, "parts": [m.content]})

#         last_msg = messages[-1].content

#         # Start chat with history
#         # chat_session = model.start_chat(history=history)
#         # full_prompt = f"{SYSTEM_PROMPT}\n\nUser: {last_msg}"
#         # response = chat_session.send_message(full_prompt)
#         # return {"reply": response.text}
#         return {
#     "reply": f"""
# Career Advice for: {last_msg}

# 1. Improve DSA and problem solving
# 2. Build 2 strong full stack projects
# 3. Learn React + FastAPI + SQL
# 4. Practice aptitude and interviews
# 5. Apply on LinkedIn, Naukri and Internshala

# Expected Salary Range:
# ₹6-12 LPA for good entry-level candidates in India.
# """
# }

#     except Exception as e:
#         return {"reply": f"Gemini API error: {str(e)}. Check your GEMINI_API_KEY in .env"}
@router.post("/chat")
async def chat(req: ChatRequest):
    try:
        last_msg = req.messages[-1].content.lower()

        # Frontend
        if "frontend" in last_msg:
            reply = """
Frontend Developer Roadmap:

1. Learn HTML, CSS, JavaScript
2. Master React.js
3. Learn Tailwind CSS
4. Build responsive projects
5. Learn APIs and GitHub

Top Companies:
TCS, Infosys, Accenture, Flipkart

Expected Salary:
₹4-10 LPA
"""

        # Backend
        elif "backend" in last_msg:
            reply = """
Backend Developer Roadmap:

1. Learn Python or Node.js
2. Learn FastAPI / Express.js
3. Work with MySQL/PostgreSQL
4. Learn authentication and APIs
5. Deploy backend projects

Expected Salary:
₹5-12 LPA
"""

        # Full Stack
        elif "full stack" in last_msg:
            reply = """
Full Stack Developer Path:

Frontend:
- React.js
- Tailwind CSS

Backend:
- FastAPI / Node.js

Database:
- MySQL / MongoDB

Projects:
- Chat app
- Career portal
- AI tools

Expected Salary:
₹6-15 LPA
"""

        # AI / ML
        elif "ai" in last_msg or "machine learning" in last_msg:
            reply = """
AI Engineer Roadmap:

1. Learn Python
2. NumPy & Pandas
3. Machine Learning basics
4. Deep Learning
5. Build AI projects
6. Learn Generative AI

Tools:
TensorFlow, PyTorch, Gemini API

Expected Salary:
₹6-18 LPA
"""

        # Cybersecurity
        elif "cyber" in last_msg or "security" in last_msg:
            reply = """
Cybersecurity Roadmap:

1. Networking basics
2. Linux fundamentals
3. Ethical hacking
4. Web security
5. Penetration testing

Tools:
Wireshark, Kali Linux, Burp Suite

Expected Salary:
₹5-14 LPA
"""

        # Data Science
        elif "data science" in last_msg:
            reply = """
Data Science Roadmap:

1. Python
2. Pandas & NumPy
3. Data visualization
4. Machine Learning
5. SQL

Projects:
- Sales prediction
- Student analysis
- AI dashboards

Expected Salary:
₹6-16 LPA
"""

        # Cloud
        elif "cloud" in last_msg:
            reply = """
Cloud Engineer Roadmap:

1. Learn Linux
2. AWS or Azure
3. Docker basics
4. Kubernetes
5. CI/CD pipelines

Certifications:
AWS Cloud Practitioner

Expected Salary:
₹7-18 LPA
"""

        # Java
        elif "java" in last_msg:
            reply = """
Java Developer Roadmap:

1. Core Java
2. OOP concepts
3. JDBC
4. Spring Boot
5. REST APIs

Projects:
- Banking app
- Student management system

Expected Salary:
₹5-12 LPA
"""

        # Python
        elif "python" in last_msg:
            reply = """
Python Learning Path:

1. Python basics
2. OOP
3. File handling
4. Flask/FastAPI
5. AI or automation projects

Projects:
- Chatbot
- Resume analyzer
- AI advisor

Expected Salary:
₹5-15 LPA
"""

        # React
        elif "react" in last_msg:
            reply = """
React.js Roadmap:

1. Components
2. Props & State
3. Hooks
4. Routing
5. API integration

Projects:
- Portfolio
- Dashboard
- AI app frontend

Expected Salary:
₹5-12 LPA
"""

        # Resume
        elif "resume" in last_msg:
            reply = """
Resume Improvement Tips:

1. Keep it 1 page
2. Add GitHub and LinkedIn
3. Mention technologies clearly
4. Add measurable achievements
5. Use ATS-friendly keywords

Important Sections:
- Skills
- Projects
- Education
- Experience
"""

        # Interview
        elif "interview" in last_msg:
            reply = """
Interview Preparation Tips:

1. Practice DSA daily
2. Revise DBMS, OS, CN
3. Prepare HR questions
4. Build confidence
5. Attend mock interviews

Top Platforms:
LeetCode, HackerRank, GeeksforGeeks
"""

        # Internship
        elif "internship" in last_msg:
            reply = """
How to Get Internships:

1. Build projects
2. Create LinkedIn profile
3. Upload projects to GitHub
4. Apply on Internshala and LinkedIn
5. Network with seniors

Expected Stipend:
₹10K - ₹50K/month
"""

        # Salary
        elif "salary" in last_msg or "package" in last_msg:
            reply = """
Indian Tech Salary Guide:

Service Companies:
₹3-7 LPA

Product Companies:
₹10-30 LPA

Startups:
₹6-20 LPA

Top Skills for High Salary:
- AI
- Cloud
- Full Stack
- DSA
"""

        # Roadmap
        elif "roadmap" in last_msg:
            reply = """
Career Growth Roadmap:

Year 1:
- Learn programming
- Build projects

Year 2:
- Internships
- Open source

Year 3:
- Advanced development
- System design

Final Goal:
High-paying product company jobs
"""

        # Default
        else:
            reply = f"""
Career Guidance for: {last_msg}

Recommended Skills:
- Python
- React
- SQL
- GitHub
- Communication Skills

Suggested Actions:
1. Build projects
2. Practice coding
3. Improve resume
4. Apply consistently

Expected Salary:
₹5-12 LPA in India
"""

        return {"reply": reply}

    except Exception as e:
        return {"reply": str(e)}

@router.post("/roadmap")
async def generate_roadmap(req: RoadmapRequest):
    prompt = f"""Create a career roadmap from {req.current_role} to {req.target_role} 
for someone with {req.experience_years} years of experience in India's tech industry.
Include salary growth in LPA at each stage and Indian company targets.

Return ONLY a JSON array, no markdown, no explanation:
[{{"stage":"Stage Name","timeline":"X-Y years","salary_range":"₹X-Y LPA","skills":["skill1","skill2"],"companies":"Company A, B, C","milestone":"Key achievement"}}]"""

    try:
        response = model.generate_content(prompt)
        raw = response.text.strip()
        raw = raw.replace("```json", "").replace("```", "").strip()
        return {"roadmap": json.loads(raw)}
    except Exception as e:
        return {"roadmap": [], "error": str(e)}


@router.post("/learning-plan")
async def learning_plan(req: LearningPlanRequest):
    prompt = f"""Create a 12-week learning plan for a {req.experience} {req.role} in India 
with skill gaps in: {', '.join(req.skill_gaps)}.
Use Indian/free resources (NPTEL, YouTube, free tiers). Include LPA salary impact.

Return ONLY a JSON array, no markdown:
[{{"week_range":"Week 1-2","focus":"Topic","resources":"Resource name","goal":"What to achieve","lpa_impact":"Impact on salary"}}]"""

    try:
        response = model.generate_content(prompt)
        raw = response.text.strip()
        raw = raw.replace("```json", "").replace("```", "").strip()
        return {"plan": json.loads(raw)}
    except Exception as e:
        return {"plan": [], "error": str(e)}