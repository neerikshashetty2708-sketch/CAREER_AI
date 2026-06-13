import React, { useState, useEffect } from 'react'
import { Sparkles, BookOpen } from 'lucide-react'
import { skillsApi, advisorApi } from '../utils/api'
import toast from 'react-hot-toast'

export default function SkillsPage() {
  const [roles, setRoles] = useState([])
  const [role, setRole] = useState('Full Stack Developer')
  const [skills, setSkills] = useState([])
  const [plan, setPlan] = useState(null)
  const [planLoading, setPlanLoading] = useState(false)

  useEffect(() => {
    skillsApi.roles().then(r => setRoles(r.data.roles || []))
  }, [])

  useEffect(() => {
    skillsApi.matrix(role).then(r => setSkills(r.data.skills || []))
  }, [role])

  const barColor = (pct) => pct < 50 ? '#ef4444' : pct < 70 ? '#f59e0b' : '#1D9E75'

  const generatePlan = async () => {
    const gaps = skills.filter(s => s.market - 40 > 15).map(s => s.skill)
    if (!gaps.length) return toast.success('No major skill gaps detected!')
    setPlanLoading(true)
    try {
      const res = await advisorApi.learningPlan({ role, skill_gaps: gaps, experience: '2-5 yrs' })
      setPlan(res.data.plan || [])
    } catch { toast.error('Failed to generate plan') }
    finally { setPlanLoading(false) }
  }

  return (
    <div>
      <div className="page-header">
        <h1 className="page-title">Skill Gap Analyzer</h1>
      </div>
      <div className="page-body max-w-2xl">
        <div className="card mb-4">
          <div className="flex gap-3 items-center mb-4">
            <select className="select text-sm flex-1" value={role} onChange={e => setRole(e.target.value)}>
              {roles.map(r => <option key={r}>{r}</option>)}
            </select>
            <button className="btn btn-primary text-sm" onClick={generatePlan} disabled={planLoading}>
              {planLoading
                ? <span className="w-4 h-4 border-2 border-white/40 border-t-white rounded-full animate-spin" />
                : <Sparkles size={14} />}
              AI Learning Plan
            </button>
          </div>

          <div className="flex gap-4 text-xs text-gray-400 mb-4">
            <span className="flex items-center gap-1.5"><span className="w-4 h-2 rounded bg-brand-500 inline-block" /> Your Level</span>
            <span className="flex items-center gap-1.5"><span className="w-4 h-2 rounded bg-blue-100 border border-blue-200 inline-block" /> Market Demand</span>
          </div>

          <div className="space-y-3">
            {skills.map(s => {
              const yours = 40 + Math.random() * 40 | 0  // simulate user level
              const gap = s.market - yours
              return (
                <div key={s.skill} className="flex items-center gap-3">
                  <span className="text-xs text-gray-600 w-32 flex-shrink-0">{s.skill}</span>
                  <div className="flex-1 h-3 rounded-full bg-blue-50 border border-blue-100 overflow-hidden relative">
                    <div className="absolute inset-0 rounded-full" style={{ width: `${s.market}%`, background: '#dbeafe', border: '1px solid #bfdbfe' }} />
                    <div className="absolute inset-0 rounded-full h-full" style={{ width: `${yours}%`, background: barColor((yours / s.market) * 100) }} />
                  </div>
                  <span className="text-xs w-16 text-right" style={{ color: gap > 25 ? '#ef4444' : gap > 10 ? '#f59e0b' : '#1D9E75' }}>
                    {gap > 0 ? `+${gap}% gap` : '✓ Strong'}
                  </span>
                </div>
              )
            })}
          </div>
        </div>

        {plan && (
          <div className="card">
            <p className="section-label flex items-center gap-1"><BookOpen size={12} /> 12-Week Learning Plan</p>
            <div className="space-y-4">
              {plan.map((p, i) => (
                <div key={i} className="flex gap-3">
                  <div className="w-7 h-7 rounded-full bg-brand-50 border-2 border-brand-500 flex items-center justify-center text-xs font-medium text-brand-600 flex-shrink-0">{i+1}</div>
                  <div>
                    <div className="text-sm font-medium">{p.week_range}: {p.focus}</div>
                    <div className="text-xs text-gray-400 mt-0.5">{p.resources}</div>
                    <div className="text-xs text-brand-600 mt-1">Goal: {p.goal}</div>
                    <span className="badge badge-teal mt-1">{p.lpa_impact}</span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  )
}
