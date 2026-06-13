"""Skills Gap Router"""
from fastapi import APIRouter
from pydantic import BaseModel
from typing import List

router = APIRouter()

SKILL_MATRIX = {
    "Full Stack Developer": [
        {"skill":"React/Next.js","market":90},{"skill":"Node.js","market":85},
        {"skill":"TypeScript","market":80},{"skill":"PostgreSQL","market":75},
        {"skill":"Docker/K8s","market":70},{"skill":"AWS/GCP","market":75},
        {"skill":"System Design","market":80},{"skill":"GraphQL","market":55},
    ],
    "Data Scientist": [
        {"skill":"Python","market":95},{"skill":"ML Frameworks","market":90},
        {"skill":"SQL","market":85},{"skill":"Statistics","market":85},
        {"skill":"Deep Learning","market":75},{"skill":"MLOps","market":70},
        {"skill":"Spark/BigQuery","market":65},{"skill":"LLM/GenAI","market":80},
    ],
    "DevOps Engineer": [
        {"skill":"Docker","market":95},{"skill":"Kubernetes","market":90},
        {"skill":"AWS","market":92},{"skill":"Terraform","market":80},
        {"skill":"CI/CD","market":88},{"skill":"Monitoring","market":75},
        {"skill":"Security","market":70},{"skill":"Python/Bash","market":80},
    ],
    "Product Manager": [
        {"skill":"Roadmapping","market":90},{"skill":"User Research","market":85},
        {"skill":"SQL/Analytics","market":80},{"skill":"Agile/Scrum","market":85},
        {"skill":"Stakeholder Mgmt","market":88},{"skill":"A/B Testing","market":75},
        {"skill":"Figma/Wireframe","market":65},{"skill":"Go-to-Market","market":70},
    ],
    "ML Engineer": [
        {"skill":"PyTorch/TF","market":92},{"skill":"Python","market":95},
        {"skill":"MLOps/Kubeflow","market":85},{"skill":"Distributed Training","market":75},
        {"skill":"LLM Fine-tuning","market":85},{"skill":"Feature Stores","market":65},
        {"skill":"Kubernetes","market":75},{"skill":"Data Pipelines","market":80},
    ],
}

@router.get("/matrix")
def skill_matrix(role: str = "Full Stack Developer"):
    data = SKILL_MATRIX.get(role, SKILL_MATRIX["Full Stack Developer"])
    return {"role": role, "skills": data}

@router.get("/roles")
def available_roles():
    return {"roles": list(SKILL_MATRIX.keys())}

class GapRequest(BaseModel):
    role: str
    your_skills: List[str]

@router.post("/gaps")
def compute_gaps(req: GapRequest):
    matrix = SKILL_MATRIX.get(req.role, [])
    your_lower = [s.lower() for s in req.your_skills]
    gaps = []
    for item in matrix:
        found = any(item["skill"].lower() in y or y in item["skill"].lower() for y in your_lower)
        gaps.append({**item, "yours": 80 if found else 30, "gap": 0 if found else item["market"]-30})
    return {"gaps": gaps}
