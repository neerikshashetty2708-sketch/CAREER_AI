"""Companies Router"""
from fastapi import APIRouter, Query
from typing import Optional

router = APIRouter()

COMPANIES = [
    {"id":1,"name":"Flipkart","sector":"E-commerce","logo":"FL","rating":4.1,"hires":320,"avg_lpa":"20-35","notice":"60 days","benefits":["ESOP","Health Insurance","WFH Flexible","Learning Budget"],"interview":"3 rounds: DSA + System Design + Bar Raiser","culture":"Fast-paced, great tech, strong engineering culture."},
    {"id":2,"name":"Razorpay","sector":"Fintech","logo":"RZ","rating":4.3,"hires":180,"avg_lpa":"22-40","notice":"30-60 days","benefits":["ESOP","Health+Family","Gym","Remote"],"interview":"4 rounds: Coding + System Design + Product + HR","culture":"High ownership, fast growth, excellent compensation."},
    {"id":3,"name":"Swiggy","sector":"E-commerce","logo":"SW","rating":3.9,"hires":250,"avg_lpa":"18-32","notice":"60 days","benefits":["Food Credits","ESOP","Insurance","Learning"],"interview":"3 rounds: DSA + System Design + Culture Fit","culture":"Intense, good pay, rapid growth opportunities."},
    {"id":4,"name":"CRED","sector":"Fintech","logo":"CR","rating":4.4,"hires":80,"avg_lpa":"25-45","notice":"30 days","benefits":["Premium ESOP","Top Health","Remote","Generous Leave"],"interview":"5 rounds: Coding + 2x Design + Culture + Leadership","culture":"Elite team, top comp, cutting-edge problems."},
    {"id":5,"name":"Google India","sector":"FAANG India","logo":"GO","rating":4.7,"hires":150,"avg_lpa":"35-70","notice":"30 days","benefits":["RSU","Top Health","Snacks","Learning $"],"interview":"5-6 rounds: 2 Coding + 2 System Design + Behavioral","culture":"World-class perks, top compensation, brilliant colleagues."},
    {"id":6,"name":"Infosys","sector":"IT Services","logo":"IN","rating":3.6,"hires":2000,"avg_lpa":"8-18","notice":"90 days","benefits":["Medical","PF","Training","Transport"],"interview":"2 rounds: Technical + HR","culture":"Good for freshers. Structured path. Service delivery focus."},
    {"id":7,"name":"PhonePe","sector":"Fintech","logo":"PP","rating":4.2,"hires":200,"avg_lpa":"20-36","notice":"60 days","benefits":["ESOP","Health+Family","Flexible WFH"],"interview":"4 rounds: DSA + System Design + Managerial + HR","culture":"Walmart-backed stability with startup agility."},
    {"id":8,"name":"Zepto","sector":"Startup","logo":"ZP","rating":4.0,"hires":120,"avg_lpa":"20-38","notice":"Immediate-30 days","benefits":["ESOP","Health","WFH","Meal Credits"],"interview":"3 rounds: Technical + Case Study + Founder","culture":"High growth, demanding but meaningful work."},
]

@router.get("/")
def list_companies(sector: Optional[str]=None, q: Optional[str]=None, sort_by: str="rating"):
    results = COMPANIES
    if sector:
        results = [c for c in results if c["sector"]==sector]
    if q:
        results = [c for c in results if q.lower() in c["name"].lower()]
    if sort_by=="rating":
        results = sorted(results, key=lambda x: -x["rating"])
    elif sort_by=="hires":
        results = sorted(results, key=lambda x: -x["hires"])
    return {"companies": results, "total": len(results)}

@router.get("/{company_id}")
def get_company(company_id: int):
    c = next((c for c in COMPANIES if c["id"]==company_id), None)
    if not c:
        from fastapi import HTTPException
        raise HTTPException(404, "Company not found")
    return c
