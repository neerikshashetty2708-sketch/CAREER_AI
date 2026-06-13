"""
CareerAI - Job Search AI Agent
FastAPI Backend - Main Application Entry Point
"""

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from dotenv import load_dotenv
import uvicorn
import logging

load_dotenv()

from routes import jobs, resume, applications, salary, companies,  advisor, auth, skills
from database.connection import init_db
from middleware.rate_limiter import RateLimiterMiddleware

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="CareerAI - Indian Job Market Platform",
    description="AI-powered career assistant for Indian job market",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(GZipMiddleware, minimum_size=1000)
app.add_middleware(RateLimiterMiddleware)

# Routers
app.include_router(auth.router,         prefix="/api/auth",         tags=["Authentication"])
app.include_router(jobs.router,         prefix="/api/jobs",         tags=["Jobs"])
app.include_router(resume.router,       prefix="/api/resume",       tags=["Resume"])
app.include_router(applications.router, prefix="/api/applications", tags=["Applications"])
app.include_router(salary.router,       prefix="/api/salary",       tags=["Salary"])
app.include_router(companies.router,    prefix="/api/companies",    tags=["Companies"])
app.include_router(advisor.router,      prefix="/api/advisor",      tags=["AI Advisor"])
app.include_router(skills.router,       prefix="/api/skills",       tags=["Skills"])

@app.on_event("startup")
async def startup():
    logger.info("Starting CareerAI backend...")
    await init_db()
    logger.info("Database initialized.")

@app.get("/")
def root():
    return {"message": "CareerAI API is running", "version": "1.0.0", "docs": "/api/docs"}

@app.get("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
