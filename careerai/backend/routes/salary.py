"""Salary Benchmarks Router"""
from fastapi import APIRouter, Query
from typing import Optional

router = APIRouter()

BENCHMARKS = [
    {"role":"ML Engineer","city":"Bangalore","exp_min":2,"exp_max":5,"p25":20,"median":30,"p75":42,"p90":55},
    {"role":"Full Stack Developer","city":"Bangalore","exp_min":2,"exp_max":5,"p25":14,"median":20,"p75":28,"p90":36},
    {"role":"Data Scientist","city":"Bangalore","exp_min":2,"exp_max":5,"p25":16,"median":22,"p75":32,"p90":42},
    {"role":"DevOps Engineer","city":"Hyderabad","exp_min":2,"exp_max":5,"p25":12,"median":18,"p75":26,"p90":35},
    {"role":"Product Manager","city":"Mumbai","exp_min":3,"exp_max":7,"p25":18,"median":26,"p75":38,"p90":52},
    {"role":"Backend Developer","city":"Bangalore","exp_min":2,"exp_max":5,"p25":10,"median":19,"p75":28,"p90":36},
    {"role":"Frontend Developer","city":"Pune","exp_min":1,"exp_max":4,"p25":8,"median":14,"p75":22,"p90":30},
    {"role":"QA Engineer","city":"Chennai","exp_min":2,"exp_max":4,"p25":6,"median":11,"p75":16,"p90":22},
]

CITY_MULTIPLIERS = {
    "Bangalore": 1.0, "Mumbai": 0.92, "Delhi NCR": 0.88,
    "Hyderabad": 0.82, "Pune": 0.78, "Chennai": 0.72
}

@router.get("/")
def get_benchmarks(role: Optional[str]=None, city: Optional[str]=None, experience: Optional[float]=None):
    results = BENCHMARKS
    if role:
        results = [b for b in results if role.lower() in b["role"].lower()]
    if city:
        results = [b for b in results if b["city"]==city]
    if experience is not None:
        results = [b for b in results if b["exp_min"]<=experience<=b["exp_max"]]
    return {"benchmarks": results}

@router.get("/city-comparison")
def city_comparison(role: str = "Full Stack Developer"):
    base = next((b for b in BENCHMARKS if role in b["role"]), BENCHMARKS[1])
    return {"role": role, "cities": [
        {"city": c, "avg_lpa": round(base["median"] * m, 1)}
        for c, m in CITY_MULTIPLIERS.items()
    ]}

@router.get("/roles")
def all_roles():
    return {"roles": list({b["role"] for b in BENCHMARKS})}
