import axios from 'axios'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://localhost:8000',
  timeout: 30000,
})

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token')
  if (token) config.headers.Authorization = `Bearer ${token}`
  return config
})

api.interceptors.response.use(
  (res) => res,
  (err) => {
    if (err.response?.status === 401) {
      localStorage.removeItem('token')
      window.location.href = '/login'
    }
    return Promise.reject(err)
  }
)

export const jobsApi = {
  search: (params) => api.get('/api/jobs/', { params }),
  getById: (id) => api.get(`/api/jobs/${id}`),
  getLocations: () => api.get('/api/jobs/meta/locations'),
  getSkills: () => api.get('/api/jobs/meta/skills'),
}

export const resumeApi = {
  analyze: (file) => {
    const fd = new FormData()
    fd.append('file', file)
    return api.post('/api/resume/analyze', fd, { headers: { 'Content-Type': 'multipart/form-data' } })
  },
  matchJD: (resume_text, job_description) => api.post('/api/resume/match-jd', { resume_text, job_description }),
  optimize: (resume_text, job_description) => api.post('/api/resume/optimize', { resume_text, job_description }),
}

export const applicationsApi = {
  list: () => api.get('/api/applications/'),
  create: (data) => api.post('/api/applications/', data),
  update: (id, data) => api.patch(`/api/applications/${id}`, data),
  delete: (id) => api.delete(`/api/applications/${id}`),
  stats: () => api.get('/api/applications/stats/pipeline'),
}

export const salaryApi = {
  get: (params) => api.get('/api/salary/', { params }),
  cityComparison: (role) => api.get('/api/salary/city-comparison', { params: { role } }),
  roles: () => api.get('/api/salary/roles'),
}

export const companiesApi = {
  list: (params) => api.get('/api/companies/', { params }),
  getById: (id) => api.get(`/api/companies/${id}`),
}

export const interviewApi = {
  generate: (data) => api.post('/api/interview/generate', data),
  feedback: (data) => api.post('/api/interview/feedback', data),
}

export const advisorApi = {
  chat: (messages) => api.post('/api/advisor/chat', { messages }),
  roadmap: (data) => api.post('/api/advisor/roadmap', data),
  learningPlan: (data) => api.post('/api/advisor/learning-plan', data),
}

export const skillsApi = {
  matrix: (role) => api.get('/api/skills/matrix', { params: { role } }),
  roles: () => api.get('/api/skills/roles'),
  gaps: (data) => api.post('/api/skills/gaps', data),
}

export const authApi = {
  register: (data) => api.post('/api/auth/register', data),
  login: (email, password) => {
    const fd = new FormData()
    fd.append('username', email)
    fd.append('password', password)
    return api.post('/api/auth/login', fd)
  },
  me: () => api.get('/api/auth/me'),
}

export default api
