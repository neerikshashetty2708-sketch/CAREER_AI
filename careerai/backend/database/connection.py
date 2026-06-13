"""
Database Connection — SQLAlchemy + SQLite (dev) / PostgreSQL (prod)
"""

import os
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite+aiosqlite:///./careerai.db"
)

# For PostgreSQL in production:
# DATABASE_URL = "postgresql+asyncpg://user:password@localhost/careerai"

engine = create_async_engine(
    DATABASE_URL,
    echo=os.getenv("DEBUG", "false").lower() == "true",
    future=True
)

AsyncSessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

Base = declarative_base()


async def init_db():
    """Create all tables on startup."""
    from models.models import (
        User, Job, Application, Resume, Company,
        SalaryBenchmark, NetworkContact, InterviewSession, JobAlert
    )
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    await seed_data()


async def get_db():
    """Dependency — yields a DB session per request."""
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


async def seed_data():
    """Seed initial salary benchmarks and companies."""
    from models.models import SalaryBenchmark, Company
    from sqlalchemy import select

    async with AsyncSessionLocal() as session:
        existing = await session.execute(select(SalaryBenchmark).limit(1))
        if existing.scalar():
            return  # already seeded

        benchmarks = [
            SalaryBenchmark(role="Full Stack Developer", city="Bangalore", experience_min=0, experience_max=2,  salary_p25=6,  salary_median=8,  salary_p75=12, salary_p90=16, sector="Tech", sample_size=450),
            SalaryBenchmark(role="Full Stack Developer", city="Bangalore", experience_min=2, experience_max=5,  salary_p25=14, salary_median=20, salary_p75=28, salary_p90=36, sector="Tech", sample_size=820),
            SalaryBenchmark(role="Full Stack Developer", city="Bangalore", experience_min=5, experience_max=10, salary_p25=25, salary_median=34, salary_p75=45, salary_p90=60, sector="Tech", sample_size=310),
            SalaryBenchmark(role="Data Scientist",       city="Bangalore", experience_min=0, experience_max=2,  salary_p25=8,  salary_median=12, salary_p75=16, salary_p90=22, sector="Tech", sample_size=290),
            SalaryBenchmark(role="Data Scientist",       city="Bangalore", experience_min=2, experience_max=5,  salary_p25=16, salary_median=22, salary_p75=32, salary_p90=42, sector="Tech", sample_size=380),
            SalaryBenchmark(role="DevOps Engineer",      city="Hyderabad", experience_min=2, experience_max=5,  salary_p25=12, salary_median=18, salary_p75=26, salary_p90=35, sector="Tech", sample_size=210),
            SalaryBenchmark(role="ML Engineer",          city="Bangalore", experience_min=2, experience_max=5,  salary_p25=20, salary_median=30, salary_p75=42, salary_p90=55, sector="Tech", sample_size=175),
            SalaryBenchmark(role="Product Manager",      city="Mumbai",    experience_min=3, experience_max=7,  salary_p25=18, salary_median=26, salary_p75=38, salary_p90=52, sector="Tech", sample_size=240),
        ]

        companies = [
            Company(name="Flipkart",   sector="E-commerce", headquarters="Bangalore", glassdoor_rating=4.1, avg_lpa_min=20, avg_lpa_max=35, notice_period="60 days", benefits=["ESOP","Health Insurance","WFH Flexible","Learning Budget"], interview_process="3 rounds: DSA + System Design + Bar Raiser"),
            Company(name="Razorpay",   sector="Fintech",    headquarters="Bangalore", glassdoor_rating=4.3, avg_lpa_min=22, avg_lpa_max=40, notice_period="30-60 days", benefits=["ESOP","Health+Family","Gym","Remote"], interview_process="4 rounds: Coding + System Design + Product + HR"),
            Company(name="Swiggy",     sector="E-commerce", headquarters="Bangalore", glassdoor_rating=3.9, avg_lpa_min=18, avg_lpa_max=32, notice_period="60 days", benefits=["Food Credits","ESOP","Insurance"], interview_process="3 rounds: DSA + System Design + Culture Fit"),
            Company(name="CRED",       sector="Fintech",    headquarters="Bangalore", glassdoor_rating=4.4, avg_lpa_min=25, avg_lpa_max=45, notice_period="30 days", benefits=["Premium ESOP","Top Health","Remote","Generous Leave"], interview_process="5 rounds: Coding + 2x Design + Culture + Leadership"),
            Company(name="Infosys",    sector="IT Services",headquarters="Bangalore", glassdoor_rating=3.6, avg_lpa_min=8,  avg_lpa_max=18, notice_period="90 days", benefits=["Medical","PF","Training","Transport"], interview_process="2 rounds: Technical + HR"),
            Company(name="Google India",sector="FAANG India",headquarters="Hyderabad",glassdoor_rating=4.7, avg_lpa_min=35, avg_lpa_max=70, notice_period="30 days", benefits=["RSU","Top Health","Snacks","Learning Budget"], interview_process="5-6 rounds: 2 Coding + 2 System Design + Behavioral"),
            Company(name="PhonePe",    sector="Fintech",    headquarters="Bangalore", glassdoor_rating=4.2, avg_lpa_min=20, avg_lpa_max=36, notice_period="60 days", benefits=["ESOP","Health+Family","Flexible WFH"], interview_process="4 rounds: DSA + System Design + Managerial + HR"),
            Company(name="Zepto",      sector="Startup",    headquarters="Mumbai",    glassdoor_rating=4.0, avg_lpa_min=20, avg_lpa_max=38, notice_period="Immediate-30 days", benefits=["ESOP","Health","WFH","Meal Credits"], interview_process="3 rounds: Technical + Case Study + Founder"),
        ]

        session.add_all(benchmarks + companies)
        await session.commit()
