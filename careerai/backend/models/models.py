"""
Database Models — SQLAlchemy ORM
All tables for CareerAI platform
"""

from sqlalchemy import (
    Column, Integer, String, Text, Float, Boolean,
    DateTime, ForeignKey, JSON, Enum
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database.connection import Base
import enum


class ApplicationStatus(str, enum.Enum):
    SAVED     = "saved"
    APPLIED   = "applied"
    SCREENING = "screening"
    INTERVIEW = "interview"
    OFFER     = "offer"
    REJECTED  = "rejected"
    WITHDRAWN = "withdrawn"


class User(Base):
    __tablename__ = "users"

    id            = Column(Integer, primary_key=True, index=True)
    email         = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name     = Column(String(255))
    phone         = Column(String(20))
    location      = Column(String(100))
    current_role  = Column(String(150))
    current_lpa   = Column(Float)
    experience_yrs = Column(Float, default=0)
    skills        = Column(JSON, default=[])
    is_active     = Column(Boolean, default=True)
    created_at    = Column(DateTime(timezone=True), server_default=func.now())
    updated_at    = Column(DateTime(timezone=True), onupdate=func.now())

    applications  = relationship("Application", back_populates="user", cascade="all, delete")
    resumes       = relationship("Resume",      back_populates="user", cascade="all, delete")
    contacts      = relationship("NetworkContact", back_populates="user", cascade="all, delete")
    alerts        = relationship("JobAlert",    back_populates="user", cascade="all, delete")


class Job(Base):
    __tablename__ = "jobs"

    id            = Column(Integer, primary_key=True, index=True)
    title         = Column(String(255), nullable=False, index=True)
    company       = Column(String(255), nullable=False, index=True)
    location      = Column(String(150), index=True)
    salary_min    = Column(Float)
    salary_max    = Column(Float)
    salary_currency = Column(String(10), default="LPA")
    experience_min = Column(Float, default=0)
    experience_max = Column(Float)
    work_mode     = Column(String(50))   # Remote / Hybrid / On-site
    job_type      = Column(String(50))   # Full-time / Contract / Internship
    notice_period = Column(String(50))   # Immediate / 30 / 60 / 90 days
    description   = Column(Text)
    requirements  = Column(Text)
    skills_required = Column(JSON, default=[])
    source        = Column(String(100))  # Naukri / LinkedIn / Cutshort
    source_url    = Column(String(500))
    logo_url      = Column(String(500))
    is_active     = Column(Boolean, default=True)
    posted_at     = Column(DateTime(timezone=True), server_default=func.now())
    expires_at    = Column(DateTime(timezone=True))

    applications  = relationship("Application", back_populates="job")


class Application(Base):
    __tablename__ = "applications"

    id            = Column(Integer, primary_key=True, index=True)
    user_id       = Column(Integer, ForeignKey("users.id"), nullable=False)
    job_id        = Column(Integer, ForeignKey("jobs.id"), nullable=True)
    company       = Column(String(255))
    role          = Column(String(255))
    location      = Column(String(150))
    salary_offered = Column(String(100))
    status        = Column(Enum(ApplicationStatus), default=ApplicationStatus.APPLIED)
    applied_date  = Column(DateTime(timezone=True), server_default=func.now())
    notes         = Column(Text)
    resume_used   = Column(String(255))
    follow_up_date = Column(DateTime(timezone=True))
    updated_at    = Column(DateTime(timezone=True), onupdate=func.now())

    user          = relationship("User", back_populates="applications")
    job           = relationship("Job",  back_populates="applications")


class Resume(Base):
    __tablename__ = "resumes"

    id            = Column(Integer, primary_key=True, index=True)
    user_id       = Column(Integer, ForeignKey("users.id"), nullable=False)
    filename      = Column(String(255))
    file_path     = Column(String(500))
    raw_text      = Column(Text)
    ats_score     = Column(Float)
    skills_found  = Column(JSON, default=[])
    section_scores = Column(JSON, default={})
    ai_feedback   = Column(JSON, default=[])
    is_primary    = Column(Boolean, default=False)
    created_at    = Column(DateTime(timezone=True), server_default=func.now())

    user          = relationship("User", back_populates="resumes")


class Company(Base):
    __tablename__ = "companies"

    id            = Column(Integer, primary_key=True, index=True)
    name          = Column(String(255), unique=True, nullable=False, index=True)
    sector        = Column(String(100))
    logo_url      = Column(String(500))
    website       = Column(String(300))
    headquarters  = Column(String(150))
    employee_count = Column(String(50))
    founded_year  = Column(Integer)
    glassdoor_rating = Column(Float)
    ambitionbox_rating = Column(Float)
    avg_lpa_min   = Column(Float)
    avg_lpa_max   = Column(Float)
    interview_process = Column(Text)
    notice_period = Column(String(100))
    benefits      = Column(JSON, default=[])
    culture_notes = Column(Text)
    funding_stage = Column(String(100))
    created_at    = Column(DateTime(timezone=True), server_default=func.now())


class SalaryBenchmark(Base):
    __tablename__ = "salary_benchmarks"

    id            = Column(Integer, primary_key=True, index=True)
    role          = Column(String(255), index=True)
    city          = Column(String(100), index=True)
    experience_min = Column(Float)
    experience_max = Column(Float)
    salary_p25    = Column(Float)   # 25th percentile LPA
    salary_median = Column(Float)   # 50th percentile
    salary_p75    = Column(Float)   # 75th percentile
    salary_p90    = Column(Float)   # 90th percentile
    sector        = Column(String(100))
    sample_size   = Column(Integer)
    updated_at    = Column(DateTime(timezone=True), server_default=func.now())


class NetworkContact(Base):
    __tablename__ = "network_contacts"

    id            = Column(Integer, primary_key=True, index=True)
    user_id       = Column(Integer, ForeignKey("users.id"), nullable=False)
    name          = Column(String(255))
    company       = Column(String(255))
    role          = Column(String(255))
    contact_type  = Column(String(50))   # Referral / Recruiter / Mentor / Peer
    linkedin_url  = Column(String(500))
    email         = Column(String(255))
    status        = Column(String(50), default="Pending")
    notes         = Column(Text)
    last_contacted = Column(DateTime(timezone=True))
    created_at    = Column(DateTime(timezone=True), server_default=func.now())

    user          = relationship("User", back_populates="contacts")


class InterviewSession(Base):
    __tablename__ = "interview_sessions"

    id            = Column(Integer, primary_key=True, index=True)
    user_id       = Column(Integer, ForeignKey("users.id"), nullable=False)
    role          = Column(String(255))
    level         = Column(String(100))
    company_type  = Column(String(100))
    questions     = Column(JSON, default=[])
    user_answers  = Column(JSON, default=[])
    ai_feedback   = Column(JSON, default=[])
    score         = Column(Float)
    completed     = Column(Boolean, default=False)
    created_at    = Column(DateTime(timezone=True), server_default=func.now())


class JobAlert(Base):
    __tablename__ = "job_alerts"

    id            = Column(Integer, primary_key=True, index=True)
    user_id       = Column(Integer, ForeignKey("users.id"), nullable=False)
    keywords      = Column(String(500))
    location      = Column(String(150))
    min_salary    = Column(Float)
    work_mode     = Column(String(50))
    frequency     = Column(String(20), default="daily")
    is_active     = Column(Boolean, default=True)
    created_at    = Column(DateTime(timezone=True), server_default=func.now())

    user          = relationship("User", back_populates="alerts")
