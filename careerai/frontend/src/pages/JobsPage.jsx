import React, { useState, useEffect, useCallback } from 'react'
import { Search, MapPin, Briefcase, Clock, Wifi, RefreshCw, Bookmark, Send, Sparkles } from 'lucide-react'
import { jobsApi, applicationsApi } from '../utils/api'
import toast from 'react-hot-toast'

const LOCATIONS = ['Bangalore','Mumbai','Hyderabad','Pune','Delhi NCR','Chennai']
const MODES = ['Remote','Hybrid','On-site']
const TYPES = ['Full-time','Contract','Internship']
const NOTICES = ['Immediate','30 days','60 days','90 days']

const sectorColor = {
  Naukri: 'badge-blue', LinkedIn: 'badge-teal', Cutshort: 'badge-purple',
  AngelList: 'badge-amber', Indeed: 'badge-gray',
}

export default function JobsPage() {
  const [jobs, setJobs] = useState([])
  const [total, setTotal] = useState(0)
  const [loading, setLoading] = useState(false)
  const [filters, setFilters] = useState({ q:'', location:'', work_mode:'', job_type:'', notice_period:'', min_salary:'' })
  const [saved, setSaved] = useState(new Set())

  const fetchJobs = useCallback(async () => {
    setLoading(true)
    try {
      const params = Object.fromEntries(Object.entries(filters).filter(([,v]) => v !== ''))
      const res = await jobsApi.search(params)
      setJobs(res.data.jobs || [])
      setTotal(res.data.total || 0)
    } catch {
      toast.error('Failed to fetch jobs')
    } finally { setLoading(false) }
  }, [filters])

  useEffect(() => { fetchJobs() }, [fetchJobs])

  const set = (k, v) => setFilters(f => ({ ...f, [k]: v }))

  const applyJob = async (job) => {
    try {
      await applicationsApi.create({ company: job.company, role: job.title, location: job.location, salary: `${job.salary_min}-${job.salary_max} ${job.salary_currency}` })
      toast.success(`Applied to ${job.title} at ${job.company}!`)
    } catch { toast.error('Failed to apply') }
  }

  const toggleSave = (id) => {
    setSaved(s => { const n = new Set(s); n.has(id) ? n.delete(id) : n.add(id); return n })
    toast.success(saved.has(id) ? 'Removed from saved' : 'Job saved!')
  }

  return (
    <div className="flex h-full">
      {/* Sidebar Filters */}
      <aside className="w-52 bg-white border-r border-gray-100 p-4 flex-shrink-0 overflow-y-auto">
        <p className="section-label">Filters</p>

        <div className="space-y-4">
          <div>
            <label className="text-xs text-gray-500 mb-1 block">Location</label>
            <select className="select text-xs" value={filters.location} onChange={e => set('location', e.target.value)}>
              <option value="">All Cities</option>
              {LOCATIONS.map(l => <option key={l}>{l}</option>)}
            </select>
          </div>

          <div>
            <label className="text-xs text-gray-500 mb-1 block">Work Mode</label>
            <select className="select text-xs" value={filters.work_mode} onChange={e => set('work_mode', e.target.value)}>
              <option value="">Any Mode</option>
              {MODES.map(m => <option key={m}>{m}</option>)}
            </select>
          </div>

          <div>
            <label className="text-xs text-gray-500 mb-1 block">Job Type</label>
            <select className="select text-xs" value={filters.job_type} onChange={e => set('job_type', e.target.value)}>
              <option value="">All Types</option>
              {TYPES.map(t => <option key={t}>{t}</option>)}
            </select>
          </div>

          <div>
            <label className="text-xs text-gray-500 mb-1 block">Notice Period</label>
            <select className="select text-xs" value={filters.notice_period} onChange={e => set('notice_period', e.target.value)}>
              <option value="">Any</option>
              {NOTICES.map(n => <option key={n}>{n}</option>)}
            </select>
          </div>

          <div>
            <label className="text-xs text-gray-500 mb-1 block">Min Salary (LPA)</label>
            <input type="number" className="input text-xs" placeholder="e.g. 10" value={filters.min_salary}
              onChange={e => set('min_salary', e.target.value)} />
          </div>

          <button className="btn btn-primary w-full justify-center text-xs" onClick={() => setFilters({ q:'', location:'', work_mode:'', job_type:'', notice_period:'', min_salary:'' })}>
            Reset Filters
          </button>
        </div>
      </aside>

      {/* Main Content */}
      <div className="flex-1 overflow-y-auto">
        <div className="page-header">
          <div>
            <h1 className="page-title">Job Search</h1>
            <p className="text-xs text-gray-400 mt-0.5">{total} jobs found · Indian market</p>
          </div>
          <button onClick={fetchJobs} className="btn btn-sm text-xs">
            <RefreshCw size={13} /> Refresh
          </button>
        </div>

        <div className="page-body">
          {/* Stats */}
          <div className="grid grid-cols-4 gap-3 mb-5">
            {[['Jobs Found', total], ['Avg Salary', '₹18.4L'], ['Remote Jobs', jobs.filter(j=>j.work_mode==='Remote').length], ['Companies', new Set(jobs.map(j=>j.company)).size]].map(([l,v]) => (
              <div key={l} className="stat-card">
                <div className="stat-value">{v}</div>
                <div className="stat-label">{l}</div>
              </div>
            ))}
          </div>

          {/* Search Bar */}
          <div className="flex gap-2 mb-5">
            <div className="relative flex-1">
              <Search size={14} className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-400" />
              <input className="input pl-9 text-sm" placeholder="Search jobs, skills, companies..."
                value={filters.q} onChange={e => set('q', e.target.value)}
                onKeyDown={e => e.key === 'Enter' && fetchJobs()} />
            </div>
            <button className="btn btn-primary" onClick={fetchJobs}>
              <Search size={14} /> Search
            </button>
          </div>

          {/* Job Cards */}
          {loading ? (
            <div className="flex justify-center py-16">
              <div className="w-8 h-8 border-2 border-gray-200 border-t-brand-500 rounded-full animate-spin" />
            </div>
          ) : jobs.length === 0 ? (
            <div className="text-center py-16 text-gray-400">
              <Search size={32} className="mx-auto mb-3 opacity-40" />
              <p>No jobs match your filters</p>
            </div>
          ) : (
            <div className="space-y-3">
              {jobs.map(job => (
                <div key={job.id} className="card hover:shadow-sm transition-shadow">
                  <div className="flex gap-3">
                    <div className="w-10 h-10 rounded-lg bg-gray-100 flex items-center justify-center text-xs font-semibold text-gray-500 flex-shrink-0">
                      {job.company?.slice(0,2).toUpperCase()}
                    </div>
                    <div className="flex-1 min-w-0">
                      <div className="flex items-start justify-between gap-2">
                        <div>
                          <h3 className="font-medium text-sm text-gray-900">{job.title}</h3>
                          <p className="text-xs text-gray-500 mt-0.5 flex items-center gap-1">
                            <Briefcase size={11} /> {job.company}
                            <span className="mx-1">·</span>
                            <MapPin size={11} /> {job.location}
                          </p>
                        </div>
                        <span className={`badge ${sectorColor[job.source] || 'badge-gray'} flex-shrink-0`}>{job.source}</span>
                      </div>

                      <div className="flex flex-wrap gap-1.5 mt-2">
                        <span className="badge badge-teal">₹{job.salary_min}–{job.salary_max} {job.salary_currency}</span>
                        <span className="badge badge-blue"><Briefcase size={10} /> {job.experience_min}–{job.experience_max} yrs</span>
                        <span className="badge badge-amber"><Wifi size={10} /> {job.work_mode}</span>
                        <span className="badge badge-gray"><Clock size={10} /> {job.notice_period}</span>
                      </div>

                      <div className="flex flex-wrap gap-1 mt-2">
                        {(job.skills_required || []).map(s => (
                          <span key={s} className="tag">{s}</span>
                        ))}
                      </div>

                      <div className="flex gap-2 mt-3">
                        <button className="btn btn-primary btn-sm" onClick={() => applyJob(job)}>
                          <Send size={12} /> Apply
                        </button>
                        <button className={`btn btn-sm ${saved.has(job.id) ? 'text-brand-500 border-brand-200' : ''}`} onClick={() => toggleSave(job.id)}>
                          <Bookmark size={12} fill={saved.has(job.id) ? 'currentColor' : 'none'} /> Save
                        </button>
                        <button className="btn btn-sm text-xs" onClick={() => toast('AI Insights coming — use the Advisor tab!')}>
                          <Sparkles size={12} /> AI Insights
                        </button>
                      </div>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
