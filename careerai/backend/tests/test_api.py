"""
Basic tests for CareerAI backend endpoints
Run: pytest tests/ -v
"""
import pytest
from httpx import AsyncClient, ASGITransport
from main import app


@pytest.mark.asyncio
async def test_health():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        res = await ac.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "healthy"


@pytest.mark.asyncio
async def test_jobs_list():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        res = await ac.get("/api/jobs/")
    assert res.status_code == 200
    data = res.json()
    assert "jobs" in data
    assert data["total"] > 0


@pytest.mark.asyncio
async def test_jobs_filter_location():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        res = await ac.get("/api/jobs/?location=Bangalore")
    assert res.status_code == 200
    jobs = res.json()["jobs"]
    assert all(j["location"] == "Bangalore" for j in jobs)


@pytest.mark.asyncio
async def test_jobs_filter_salary():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        res = await ac.get("/api/jobs/?min_salary=20")
    assert res.status_code == 200
    jobs = res.json()["jobs"]
    assert all((j["salary_min"] or 0) >= 20 for j in jobs)


@pytest.mark.asyncio
async def test_job_not_found():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        res = await ac.get("/api/jobs/99999")
    assert res.status_code == 404


@pytest.mark.asyncio
async def test_applications_list():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        res = await ac.get("/api/applications/")
    assert res.status_code == 200
    assert "applications" in res.json()


@pytest.mark.asyncio
async def test_create_application():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        res = await ac.post("/api/applications/", json={
            "company": "TestCorp", "role": "Engineer", "location": "Bangalore"
        })
    assert res.status_code == 200
    assert res.json()["company"] == "TestCorp"


@pytest.mark.asyncio
async def test_salary_benchmarks():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        res = await ac.get("/api/salary/")
    assert res.status_code == 200
    assert "benchmarks" in res.json()


@pytest.mark.asyncio
async def test_companies_list():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        res = await ac.get("/api/companies/")
    assert res.status_code == 200
    assert "companies" in res.json()


@pytest.mark.asyncio
async def test_skills_matrix():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        res = await ac.get("/api/skills/matrix?role=Full Stack Developer")
    assert res.status_code == 200
    assert "skills" in res.json()


@pytest.mark.asyncio
async def test_auth_register_and_login():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        reg = await ac.post("/api/auth/register", json={
            "email": "test_unique@careerai.in",
            "password": "testpass123",
            "full_name": "Test User"
        })
        assert reg.status_code == 200
        assert "access_token" in reg.json()
