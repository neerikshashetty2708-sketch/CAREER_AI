# CareerAI — Indian Job Market AI Agent 🇮🇳

> An AI-powered career assistant for the Indian job market. Find jobs, optimize your resume, prepare for interviews, benchmark salaries, and get personalized career guidance — all powered by Claude AI.

![CareerAI](https://img.shields.io/badge/CareerAI-v1.0-1D9E75?style=flat-square) ![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688?style=flat-square) ![React](https://img.shields.io/badge/React-18-61DAFB?style=flat-square) ![Claude](https://img.shields.io/badge/Claude-Sonnet-orange?style=flat-square)

---

## 🎯 Features

| Module | Description |
|--------|-------------|
| 🔍 **Job Search** | Filter by city, salary (LPA), work mode, notice period, skills |
| 📄 **Resume Analyzer** | ATS scoring, skills extraction, AI recommendations |
| 📊 **Application Tracker** | Pipeline tracking across all applications |
| 💰 **Salary Benchmarks** | LPA data by role, city, and experience — with negotiation tips |
| 🏢 **Company Intelligence** | Culture, benefits, interview process, ratings |
| 🎯 **Skill Gap Analyzer** | Compare your skills vs market demand + AI learning plan |
| 🗺️ **Career Roadmap** | AI-generated path from current role to goal |
| 🎤 **Mock Interview Prep** | AI questions + feedback by role and level |
| 🤖 **AI Career Advisor** | Chat with Claude about anything job-related |
| 👥 **Network Tracker** | Referrals, recruiters, LinkedIn templates |

---

## 🏗️ Architecture

```
careerai/
├── backend/                  # FastAPI Python backend
│   ├── main.py               # App entry point
│   ├── routes/               # API route handlers
│   │   ├── jobs.py           # Job search & filtering
│   │   ├── resume.py         # Resume analysis (Claude AI)
│   │   ├── applications.py   # Application tracker CRUD
│   │   ├── salary.py         # Salary benchmarks
│   │   ├── companies.py      # Company intelligence
│   │   ├── interview.py      # Mock interview (Claude AI)
│   │   ├── advisor.py        # AI career advisor (Claude AI)
│   │   ├── skills.py         # Skill gap analysis
│   │   └── auth.py           # JWT authentication
│   ├── models/
│   │   └── models.py         # SQLAlchemy ORM models
│   ├── database/
│   │   └── connection.py     # DB engine + seed data
│   ├── middleware/
│   │   └── rate_limiter.py   # Request rate limiting
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
│
├── frontend/                 # React + Vite + Tailwind
│   ├── src/
│   │   ├── App.jsx           # Router + layout
│   │   ├── components/
│   │   │   └── Layout.jsx    # Sidebar navigation
│   │   ├── pages/            # One file per route
│   │   │   ├── JobsPage.jsx
│   │   │   ├── ResumePage.jsx
│   │   │   ├── TrackerPage.jsx
│   │   │   ├── SalaryPage.jsx
│   │   │   ├── CompaniesPage.jsx
│   │   │   ├── SkillsPage.jsx
│   │   │   ├── RoadmapPage.jsx
│   │   │   ├── InterviewPage.jsx
│   │   │   ├── AdvisorPage.jsx
│   │   │   ├── NetworkPage.jsx
│   │   │   └── LoginPage.jsx
│   │   ├── utils/
│   │   │   └── api.js        # Axios API client
│   │   └── styles/
│   │       └── index.css     # Tailwind + custom classes
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   ├── Dockerfile
│   └── nginx.conf
│
├── database/
│   └── schema.sql            # PostgreSQL schema
├── docker-compose.yml        # Full stack Docker setup
└── scripts/
    └── start.sh              # Quick start script
```

---

## ⚡ Quick Start

### Option 1: Local Development (Recommended)

**Prerequisites:** Python 3.11+, Node.js 18+

```bash
# 1. Clone the repo
git clone https://github.com/your-username/careerai.git
cd careerai

# 2. Set up backend
cd backend
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000

# 3. Set up frontend (new terminal)
cd ../frontend
cp .env.example .env
npm install
npm run dev
```

Open **http://localhost:3000** in your browser.
API docs at **http://localhost:8000/api/docs**.

---

### Option 2: Docker Compose (One command)

```bash
# 1. Clone and configure
git clone https://github.com/your-username/careerai.git
cd careerai
cp backend/.env.example backend/.env
# Edit backend/.env — add ANTHROPIC_API_KEY

# 2. Start everything
docker compose up --build
```

Services: frontend on **:3000**, backend on **:8000**, PostgreSQL on **:5432**, Redis on **:6379**.

---

### Option 3: Quick Start Script

```bash
chmod +x scripts/start.sh

# Local mode
./scripts/start.sh

# Docker mode
./scripts/start.sh docker
```

---

## 🔑 Environment Variables

### Backend (`backend/.env`)

| Variable | Required | Description |
|----------|----------|-------------|
| `ANTHROPIC_API_KEY` | ✅ Yes | Get from [console.anthropic.com](https://console.anthropic.com) |
| `DATABASE_URL` | No | Default: SQLite. Set PostgreSQL URL for production |
| `SECRET_KEY` | No | JWT signing key (change in production!) |
| `NAUKRI_API_KEY` | No | Optional Naukri integration |
| `REDIS_URL` | No | Optional Redis for caching |

### Frontend (`frontend/.env`)

| Variable | Default | Description |
|----------|---------|-------------|
| `VITE_API_URL` | `http://localhost:8000` | Backend API base URL |

---

## 📡 API Reference

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/jobs/` | GET | Search jobs with filters |
| `/api/jobs/{id}` | GET | Get job details |
| `/api/resume/analyze` | POST | Upload and analyze resume |
| `/api/resume/match-jd` | POST | Match resume vs job description |
| `/api/applications/` | GET/POST | List / create applications |
| `/api/applications/{id}` | PATCH/DELETE | Update / delete application |
| `/api/salary/` | GET | Salary benchmarks |
| `/api/salary/city-comparison` | GET | Salary by city for a role |
| `/api/companies/` | GET | List companies |
| `/api/interview/generate` | POST | Generate interview questions |
| `/api/interview/feedback` | POST | Get AI feedback on answer |
| `/api/advisor/chat` | POST | Chat with AI advisor |
| `/api/advisor/roadmap` | POST | Generate career roadmap |
| `/api/advisor/learning-plan` | POST | Generate learning plan |
| `/api/skills/matrix` | GET | Skill demand matrix |
| `/api/auth/register` | POST | Register new user |
| `/api/auth/login` | POST | Login (returns JWT) |
| `/api/auth/me` | GET | Get current user |

Full interactive docs: **http://localhost:8000/api/docs**

---

## 🧪 Running Tests

```bash
cd backend
source .venv/bin/activate
pytest tests/ -v
```

---

## 🚀 Deployment

### Deploy to Render (free tier)

1. Push to GitHub
2. Create a new **Web Service** on [render.com](https://render.com)
3. Root directory: `backend`, Build: `pip install -r requirements.txt`, Start: `uvicorn main:app --host 0.0.0.0 --port $PORT`
4. Add env vars: `ANTHROPIC_API_KEY`, `SECRET_KEY`, `DATABASE_URL`
5. Deploy frontend to [Vercel](https://vercel.com) — root: `frontend`, framework: Vite

### Deploy to Streamlit Cloud (Track A alternative)

See `streamlit_app.py` in the repo root for a Streamlit version of the app.

---

## 🗺️ Roadmap / Future Features

- [ ] Real Naukri.com / LinkedIn API integration
- [ ] Email job alerts (Celery + SMTP)
- [ ] Voice-based mock interview (Web Speech API)
- [ ] Browser extension for one-click apply
- [ ] AmbitionBox / Glassdoor scraper integration
- [ ] Calendar integration for interview scheduling
- [ ] Multi-language support (Hindi UI)

---

## 🤝 Contributing

1. Fork the repo
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit: `git commit -m 'Add your feature'`
4. Push and open a pull request

**Never commit API keys or user data.** Use `.env` files and add them to `.gitignore`.

---

## 📋 Assessment Checklist (Track A)

- [x] Working deployed demo with Indian job market data
- [x] AI agent with 5+ career tools
- [x] Resume parsing and ATS scoring
- [x] Company research and insights
- [x] Job application tracking
- [x] Salary benchmarking (LPA format)
- [x] Indian cities, notice periods, work modes
- [x] SQLite database (dev) / PostgreSQL (prod)
- [x] Clean Streamlit / React UI
- [x] Environment variables for all API keys
- [x] Comprehensive README

---

## 👥 Team

Built as part of the **Job Search AI Agent Development Project** — 8-week curriculum project.

---

## 📄 License

MIT License — free to use, modify, and distribute.
