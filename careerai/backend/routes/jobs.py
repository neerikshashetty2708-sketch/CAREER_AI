"""
Jobs Router — search, filter, scrape Indian job portals
"""

from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, or_
from typing import Optional, List
from pydantic import BaseModel
from datetime import datetime

from database.connection import get_db
from models.models import Job

router = APIRouter()


class JobOut(BaseModel):
    id: int
    title: str
    company: str
    location: str
    salary_min: Optional[float]
    salary_max: Optional[float]
    salary_currency: str
    experience_min: Optional[float]
    experience_max: Optional[float]
    work_mode: Optional[str]
    job_type: Optional[str]
    notice_period: Optional[str]
    skills_required: List[str]
    source: Optional[str]
    posted_at: datetime

    class Config:
        from_attributes = True


SAMPLE_JOBS = [
    {"id":1,"title":"Senior React Developer","company":"Flipkart","location":"Bangalore","salary_min":18,"salary_max":25,"salary_currency":"LPA","experience_min":3,"experience_max":6,"work_mode":"Hybrid","job_type":"Full-time","notice_period":"60 days","skills_required":["React","TypeScript","Node.js","Redux"],"source":"Naukri","posted_at":"2025-06-10"},
    {"id":2,"title":"Data Scientist","company":"Infosys","location":"Hyderabad","salary_min":12,"salary_max":18,"salary_currency":"LPA","experience_min":2,"experience_max":5,"work_mode":"Hybrid","job_type":"Full-time","notice_period":"30 days","skills_required":["Python","ML","Pandas","SQL"],"source":"LinkedIn","posted_at":"2025-06-09"},
    {"id":3,"title":"Full Stack Engineer","company":"Swiggy","location":"Bangalore","salary_min":20,"salary_max":30,"salary_currency":"LPA","experience_min":3,"experience_max":7,"work_mode":"Remote","job_type":"Full-time","notice_period":"Immediate","skills_required":["React","Go","Kubernetes","PostgreSQL"],"source":"Cutshort","posted_at":"2025-06-08"},
    {"id":4,"title":"ML Engineer","company":"Zepto","location":"Mumbai","salary_min":25,"salary_max":38,"salary_currency":"LPA","experience_min":3,"experience_max":6,"work_mode":"Hybrid","job_type":"Full-time","notice_period":"Immediate","skills_required":["PyTorch","Python","MLOps","Kubeflow"],"source":"AngelList","posted_at":"2025-06-10"},
    {"id":5,"title":"DevOps Engineer","company":"TCS","location":"Mumbai","salary_min":10,"salary_max":16,"salary_currency":"LPA","experience_min":2,"experience_max":5,"work_mode":"Hybrid","job_type":"Full-time","notice_period":"30 days","skills_required":["AWS","Docker","Jenkins","Terraform"],"source":"Naukri","posted_at":"2025-06-09"},
    {"id":6,"title":"Backend Developer","company":"Razorpay","location":"Bangalore","salary_min":18,"salary_max":28,"salary_currency":"LPA","experience_min":2,"experience_max":5,"work_mode":"Hybrid","job_type":"Full-time","notice_period":"30 days","skills_required":["Java","Spring Boot","Kafka","MySQL"],"source":"Cutshort","posted_at":"2025-06-09"},
    {"id":7,"title":"Product Manager","company":"Ola","location":"Bangalore","salary_min":22,"salary_max":35,"salary_currency":"LPA","experience_min":4,"experience_max":8,"work_mode":"On-site","job_type":"Full-time","notice_period":"60 days","skills_required":["Roadmapping","Analytics","SQL","Stakeholders"],"source":"LinkedIn","posted_at":"2025-06-07"},
    {"id":8,"title":"Android Developer","company":"CRED","location":"Bangalore","salary_min":20,"salary_max":32,"salary_currency":"LPA","experience_min":3,"experience_max":6,"work_mode":"Remote","job_type":"Full-time","notice_period":"30 days","skills_required":["Kotlin","Jetpack Compose","MVVM","Coroutines"],"source":"Cutshort","posted_at":"2025-06-08"},
    {"id":9,"title":"Cloud Architect","company":"Wipro","location":"Hyderabad","salary_min":28,"salary_max":45,"salary_currency":"LPA","experience_min":7,"experience_max":12,"work_mode":"Hybrid","job_type":"Full-time","notice_period":"90 days","skills_required":["AWS","Azure","GCP","Solution Design"],"source":"Naukri","posted_at":"2025-06-08"},
    {"id":10,"title":"SDE Intern","company":"Google India","location":"Hyderabad","salary_min":1.5,"salary_max":2,"salary_currency":"LPA/month","experience_min":0,"experience_max":1,"work_mode":"On-site","job_type":"Internship","notice_period":"Immediate","skills_required":["DSA","C++","Java","Competitive Coding"],"source":"LinkedIn","posted_at":"2025-06-06"},
    {"id":11,"title":"Data Engineer","company":"PhonePe","location":"Bangalore","salary_min":22,"salary_max":35,"salary_currency":"LPA","experience_min":3,"experience_max":6,"work_mode":"Hybrid","job_type":"Full-time","notice_period":"60 days","skills_required":["Spark","Scala","Airflow","BigQuery"],"source":"LinkedIn","posted_at":"2025-06-10"},
    {"id":12,"title":"UI/UX Designer","company":"Zomato","location":"Delhi NCR","salary_min":12,"salary_max":20,"salary_currency":"LPA","experience_min":2,"experience_max":5,"work_mode":"Hybrid","job_type":"Full-time","notice_period":"30 days","skills_required":["Figma","User Research","Prototyping","Design Systems"],"source":"LinkedIn","posted_at":"2025-06-08"},
    {"id":13,"title":"Golang Developer","company":"Dunzo","location":"Bangalore","salary_min":15,"salary_max":22,"salary_currency":"LPA","experience_min":2,"experience_max":4,"work_mode":"Remote","job_type":"Full-time","notice_period":"Immediate","skills_required":["Golang","gRPC","Redis","MongoDB"],"source":"AngelList","posted_at":"2025-06-09"},
    {"id":14,"title":"Cybersecurity Analyst","company":"Tata Consultancy","location":"Pune","salary_min":10,"salary_max":18,"salary_currency":"LPA","experience_min":2,"experience_max":5,"work_mode":"Hybrid","job_type":"Full-time","notice_period":"30 days","skills_required":["Penetration Testing","SOC","SIEM","Python"],"source":"Naukri","posted_at":"2025-06-07"},
    {"id":15,"title":"QA Engineer","company":"HCL","location":"Chennai","salary_min":8,"salary_max":14,"salary_currency":"LPA","experience_min":2,"experience_max":4,"work_mode":"On-site","job_type":"Full-time","notice_period":"30 days","skills_required":["Selenium","Cypress","API Testing","JIRA"],"source":"Naukri","posted_at":"2025-06-08"},
]


@router.get("/", summary="Search and filter jobs")
async def search_jobs(
    q: Optional[str] = Query(None, description="Search keyword"),
    location: Optional[str] = None,
    work_mode: Optional[str] = None,
    job_type: Optional[str] = None,
    notice_period: Optional[str] = None,
    min_salary: Optional[float] = None,
    max_experience: Optional[float] = None,
    skills: Optional[str] = Query(None, description="Comma-separated skills"),
    page: int = 1,
    limit: int = 20,
):
    results = SAMPLE_JOBS.copy()

    if q:
        ql = q.lower()
        results = [j for j in results if ql in j["title"].lower() or ql in j["company"].lower() or any(ql in s.lower() for s in j["skills_required"])]
    if location:
        results = [j for j in results if j["location"] == location]
    if work_mode:
        results = [j for j in results if j["work_mode"] == work_mode]
    if job_type:
        results = [j for j in results if j["job_type"] == job_type]
    if notice_period:
        results = [j for j in results if j["notice_period"] == notice_period]
    if min_salary:
        results = [j for j in results if (j["salary_min"] or 0) >= min_salary]
    if max_experience is not None:
        results = [j for j in results if (j["experience_min"] or 0) <= max_experience]
    if skills:
        skill_list = [s.strip().lower() for s in skills.split(",")]
        results = [j for j in results if any(sl in s.lower() for sl in skill_list for s in j["skills_required"])]

    total = len(results)
    start = (page - 1) * limit
    return {
        "total": total,
        "page": page,
        "limit": limit,
        "jobs": results[start:start + limit]
    }


@router.get("/{job_id}", summary="Get job details")
async def get_job(job_id: int):
    job = next((j for j in SAMPLE_JOBS if j["id"] == job_id), None)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job


@router.get("/meta/locations", summary="List available cities")
def get_locations():
    return {"locations": ["Bangalore", "Mumbai", "Hyderabad", "Pune", "Delhi NCR", "Chennai", "Kolkata", "Ahmedabad"]}


@router.get("/meta/skills", summary="Popular skills in Indian market")
def get_skills():
    return {"skills": ["React", "Python", "Java", "Node.js", "AWS", "Docker", "Kubernetes", "TypeScript", "Go", "Kotlin", "Spark", "TensorFlow", "PostgreSQL", "MongoDB", "Kafka", "Spring Boot"]}
