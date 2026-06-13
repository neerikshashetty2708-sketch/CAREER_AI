-- CareerAI — PostgreSQL Schema
-- Run: psql -U postgres -d careerai -f schema.sql

CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    full_name VARCHAR(255),
    phone VARCHAR(20),
    location VARCHAR(100),
    current_role VARCHAR(150),
    current_lpa FLOAT,
    experience_yrs FLOAT DEFAULT 0,
    skills JSONB DEFAULT '[]',
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ
);

CREATE TABLE IF NOT EXISTS jobs (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    company VARCHAR(255) NOT NULL,
    location VARCHAR(150),
    salary_min FLOAT,
    salary_max FLOAT,
    salary_currency VARCHAR(10) DEFAULT 'LPA',
    experience_min FLOAT DEFAULT 0,
    experience_max FLOAT,
    work_mode VARCHAR(50),
    job_type VARCHAR(50),
    notice_period VARCHAR(50),
    description TEXT,
    requirements TEXT,
    skills_required JSONB DEFAULT '[]',
    source VARCHAR(100),
    source_url VARCHAR(500),
    logo_url VARCHAR(500),
    is_active BOOLEAN DEFAULT TRUE,
    posted_at TIMESTAMPTZ DEFAULT NOW(),
    expires_at TIMESTAMPTZ
);

CREATE TABLE IF NOT EXISTS applications (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    job_id INTEGER REFERENCES jobs(id),
    company VARCHAR(255),
    role VARCHAR(255),
    location VARCHAR(150),
    salary_offered VARCHAR(100),
    status VARCHAR(50) DEFAULT 'applied',
    applied_date TIMESTAMPTZ DEFAULT NOW(),
    notes TEXT,
    resume_used VARCHAR(255),
    follow_up_date TIMESTAMPTZ,
    updated_at TIMESTAMPTZ
);

CREATE TABLE IF NOT EXISTS resumes (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    filename VARCHAR(255),
    file_path VARCHAR(500),
    raw_text TEXT,
    ats_score FLOAT,
    skills_found JSONB DEFAULT '[]',
    section_scores JSONB DEFAULT '{}',
    ai_feedback JSONB DEFAULT '[]',
    is_primary BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS companies (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) UNIQUE NOT NULL,
    sector VARCHAR(100),
    logo_url VARCHAR(500),
    website VARCHAR(300),
    headquarters VARCHAR(150),
    employee_count VARCHAR(50),
    founded_year INTEGER,
    glassdoor_rating FLOAT,
    ambitionbox_rating FLOAT,
    avg_lpa_min FLOAT,
    avg_lpa_max FLOAT,
    interview_process TEXT,
    notice_period VARCHAR(100),
    benefits JSONB DEFAULT '[]',
    culture_notes TEXT,
    funding_stage VARCHAR(100),
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS salary_benchmarks (
    id SERIAL PRIMARY KEY,
    role VARCHAR(255),
    city VARCHAR(100),
    experience_min FLOAT,
    experience_max FLOAT,
    salary_p25 FLOAT,
    salary_median FLOAT,
    salary_p75 FLOAT,
    salary_p90 FLOAT,
    sector VARCHAR(100),
    sample_size INTEGER,
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS network_contacts (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    name VARCHAR(255),
    company VARCHAR(255),
    role VARCHAR(255),
    contact_type VARCHAR(50),
    linkedin_url VARCHAR(500),
    email VARCHAR(255),
    status VARCHAR(50) DEFAULT 'Pending',
    notes TEXT,
    last_contacted TIMESTAMPTZ,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS interview_sessions (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    role VARCHAR(255),
    level VARCHAR(100),
    company_type VARCHAR(100),
    questions JSONB DEFAULT '[]',
    user_answers JSONB DEFAULT '[]',
    ai_feedback JSONB DEFAULT '[]',
    score FLOAT,
    completed BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS job_alerts (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    keywords VARCHAR(500),
    location VARCHAR(150),
    min_salary FLOAT,
    work_mode VARCHAR(50),
    frequency VARCHAR(20) DEFAULT 'daily',
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_jobs_title    ON jobs(title);
CREATE INDEX IF NOT EXISTS idx_jobs_company  ON jobs(company);
CREATE INDEX IF NOT EXISTS idx_jobs_location ON jobs(location);
CREATE INDEX IF NOT EXISTS idx_jobs_active   ON jobs(is_active);
CREATE INDEX IF NOT EXISTS idx_apps_user     ON applications(user_id);
CREATE INDEX IF NOT EXISTS idx_apps_status   ON applications(status);
CREATE INDEX IF NOT EXISTS idx_salary_role   ON salary_benchmarks(role);
CREATE INDEX IF NOT EXISTS idx_salary_city   ON salary_benchmarks(city);
