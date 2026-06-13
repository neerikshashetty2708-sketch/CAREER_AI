"""
Applications Router — CRUD for job application tracker
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

from database.connection import get_db
from models.models import Application, ApplicationStatus

router = APIRouter()

_store: List[dict] = [
    {"id":1,"company":"Swiggy","role":"Full Stack Engineer","location":"Bangalore","salary":"20-30 LPA","applied_date":"2025-06-05","status":"interview","notes":"Round 1 cleared"},
    {"id":2,"company":"Razorpay","role":"Backend Developer","location":"Bangalore","salary":"18-28 LPA","applied_date":"2025-06-03","status":"applied","notes":""},
    {"id":3,"company":"Zepto","role":"ML Engineer","location":"Mumbai","salary":"25-38 LPA","applied_date":"2025-05-25","status":"offer","notes":"Offer received ₹32 LPA"},
    {"id":4,"company":"HCL","role":"QA Engineer","location":"Chennai","salary":"8-14 LPA","applied_date":"2025-05-20","status":"rejected","notes":""},
]
_next_id = 5


class AppCreate(BaseModel):
    company: str
    role: str
    location: Optional[str] = ""
    salary: Optional[str] = ""
    notes: Optional[str] = ""
    status: Optional[str] = "applied"


class AppUpdate(BaseModel):
    status: Optional[str] = None
    notes: Optional[str] = None
    salary: Optional[str] = None


@router.get("/")
def list_applications():
    return {"applications": _store, "total": len(_store)}


@router.post("/")
def create_application(app: AppCreate):
    global _next_id
    new = {**app.dict(), "id": _next_id, "applied_date": datetime.now().strftime("%Y-%m-%d")}
    _store.append(new)
    _next_id += 1
    return new


@router.patch("/{app_id}")
def update_application(app_id: int, update: AppUpdate):
    item = next((a for a in _store if a["id"] == app_id), None)
    if not item:
        raise HTTPException(404, "Application not found")
    for k, v in update.dict(exclude_none=True).items():
        item[k] = v
    return item


@router.delete("/{app_id}")
def delete_application(app_id: int):
    global _store
    _store = [a for a in _store if a["id"] != app_id]
    return {"deleted": True}


@router.get("/stats/pipeline")
def pipeline_stats():
    from collections import Counter
    counts = Counter(a["status"] for a in _store)
    return counts
