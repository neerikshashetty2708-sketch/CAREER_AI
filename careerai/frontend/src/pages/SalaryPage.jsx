import React, { useState, useEffect } from 'react'
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, Cell } from 'recharts'
import { salaryApi } from '../utils/api'

const COLORS = ['#1D9E75','#378ADD','#7F77DD','#EF9F27','#D85A30','#5DCAA5','#F0997B','#9FE1CB']

const NEG_TIPS = [
  { icon: '📈', tip: 'Always quote 15–20% above your expected number — Indian companies negotiate down, so anchor high.' },
  { icon: '🔍', tip: 'Research AmbitionBox and Glassdoor for role-specific LPA before any discussion. Knowledge is leverage.' },
  { icon: '🤐', tip: 'Never reveal your current salary first. Say: "I\'m looking for market rate for this role and my skills."' },
  { icon: '🎁', tip: 'Negotiate the full package: base, variable, ESOP, joining bonus, notice buyout, and learning budget.' },
  { icon: '📅', tip: 'Notice period buyout is common — if you have a 90-day notice, ask them to buy it out (30–60 days).' },
]

export default function SalaryPage() {
  const [benchmarks, setBenchmarks] = useState([])
  const [cityData, setCityData] = useState([])
  const [role, setRole] = useState('Full Stack Developer')
  const [roles, setRoles] = useState([])

  useEffect(() => {
    salaryApi.roles().then(r => setRoles(r.data.roles || []))
    salaryApi.get().then(r => setBenchmarks(r.data.benchmarks || []))
  }, [])

  useEffect(() => {
    salaryApi.cityComparison(role).then(r => setCityData(r.data.cities || []))
  }, [role])

  const chartData = benchmarks.map((b, i) => ({
    name: b.role.replace(' Developer','').replace(' Engineer',''),
    Min: b.p25, Median: b.median, Top: b.p90, fill: COLORS[i % COLORS.length]
  }))

  return (
    <div>
      <div className="page-header">
        <h1 className="page-title">Salary Benchmarks — Indian Market (LPA)</h1>
      </div>
      <div className="page-body">
        {/* Stats row */}
        <div className="grid grid-cols-4 gap-3 mb-5">
          {[['Market Average','₹18.4L'],['Median LPA','₹15L'],['Top 10%','₹45L'],['YoY Growth','+12%']].map(([l,v]) => (
            <div key={l} className="stat-card"><div className="stat-value">{v}</div><div className="stat-label">{l}</div></div>
          ))}
        </div>

        {/* Main chart */}
        <div className="card mb-4">
          <p className="section-label">Salary Range by Role (LPA)</p>
          <ResponsiveContainer width="100%" height={280}>
            <BarChart data={chartData} layout="vertical" margin={{ left: 80, right: 20 }}>
              <XAxis type="number" tick={{ fontSize: 11 }} tickFormatter={v => `₹${v}L`} />
              <YAxis type="category" dataKey="name" tick={{ fontSize: 11 }} />
              <Tooltip formatter={(v) => `₹${v} LPA`} />
              <Bar dataKey="Median" radius={[0,4,4,0]}>
                {chartData.map((e, i) => <Cell key={i} fill={e.fill} />)}
              </Bar>
            </BarChart>
          </ResponsiveContainer>
        </div>

        <div className="grid grid-cols-2 gap-4 mb-4">
          {/* City comparison */}
          <div className="card">
            <div className="flex items-center gap-2 mb-3">
              <p className="section-label mb-0">By City —</p>
              <select className="select text-xs flex-1" value={role} onChange={e => setRole(e.target.value)}>
                {roles.map(r => <option key={r}>{r}</option>)}
              </select>
            </div>
            <div className="space-y-2">
              {cityData.map((c, i) => (
                <div key={c.city} className="flex items-center gap-2">
                  <span className="text-xs text-gray-500 w-20 flex-shrink-0">{c.city}</span>
                  <div className="flex-1 h-2 rounded-full bg-gray-100 overflow-hidden">
                    <div className="h-full rounded-full bg-brand-500" style={{ width: `${c.avg_lpa / 25 * 100}%` }} />
                  </div>
                  <span className="text-xs font-medium w-12 text-right">₹{c.avg_lpa}L</span>
                </div>
              ))}
            </div>
          </div>

          {/* By experience */}
          <div className="card">
            <p className="section-label">By Experience</p>
            <div className="space-y-2">
              {[['0–2 yrs',8],['2–5 yrs',16],['5–8 yrs',26],['8–12 yrs',38],['12+ yrs',52]].map(([exp,avg]) => (
                <div key={exp} className="flex items-center gap-2">
                  <span className="text-xs text-gray-500 w-16 flex-shrink-0">{exp}</span>
                  <div className="flex-1 h-2 rounded-full bg-gray-100 overflow-hidden">
                    <div className="h-full rounded-full bg-brand-500" style={{ width: `${avg / 52 * 100}%` }} />
                  </div>
                  <span className="text-xs font-medium w-10 text-right">₹{avg}L</span>
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* Negotiation tips */}
        <div className="card">
          <p className="section-label">💡 Salary Negotiation Tips — Indian Market</p>
          <div className="space-y-3">
            {NEG_TIPS.map((t, i) => (
              <div key={i} className="flex gap-3 text-sm">
                <span className="text-base flex-shrink-0">{t.icon}</span>
                <span className="text-gray-600">{t.tip}</span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  )
}
