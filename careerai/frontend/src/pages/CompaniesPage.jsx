// CompaniesPage.jsx
import React, { useState, useEffect } from 'react'
import { Search, Star } from 'lucide-react'
import { companiesApi } from '../utils/api'

export default function CompaniesPage() {
  const [companies, setCompanies] = useState([])
  const [q, setQ] = useState('')
  const [sector, setSector] = useState('')

  useEffect(() => {
    companiesApi.list({ q, sector }).then(r => setCompanies(r.data.companies || [])).catch(() => {})
  }, [q, sector])

  const SECTORS = ['Fintech','E-commerce','IT Services','Startup','FAANG India']
  const sectorColor = { Fintech:'badge-teal', 'E-commerce':'badge-blue', 'IT Services':'badge-gray', Startup:'badge-amber', 'FAANG India':'badge-purple' }

  return (
    <div>
      <div className="page-header">
        <h1 className="page-title">Company Intelligence</h1>
      </div>
      <div className="page-body">
        <div className="flex gap-2 mb-5">
          <div className="relative flex-1">
            <Search size={14} className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-400" />
            <input className="input pl-9 text-sm" placeholder="Search companies..." value={q} onChange={e => setQ(e.target.value)} />
          </div>
          <select className="select text-sm w-40" value={sector} onChange={e => setSector(e.target.value)}>
            <option value="">All Sectors</option>
            {SECTORS.map(s => <option key={s}>{s}</option>)}
          </select>
        </div>
        <div className="space-y-3">
          {companies.map(c => (
            <div key={c.id} className="card hover:shadow-sm transition-shadow">
              <div className="flex gap-3 mb-3">
                <div className="w-10 h-10 rounded-lg bg-gray-100 flex items-center justify-center text-xs font-bold text-gray-500 flex-shrink-0">{c.logo}</div>
                <div className="flex-1">
                  <div className="flex items-center gap-2 flex-wrap">
                    <span className="font-medium text-sm">{c.name}</span>
                    <span className={`badge ${sectorColor[c.sector]||'badge-gray'}`}>{c.sector}</span>
                  </div>
                  <div className="text-xs text-gray-400 mt-0.5 flex items-center gap-1">
                    <Star size={11} className="text-amber-400 fill-amber-400" /> {c.rating}
                    <span className="mx-1">·</span> ₹{c.avg_lpa} LPA
                    <span className="mx-1">·</span> ~{c.hires} hires/yr
                  </div>
                </div>
              </div>
              <p className="text-xs text-gray-500 mb-3 leading-relaxed">{c.culture}</p>
              <div className="flex flex-wrap gap-1.5 mb-3">
                {(c.benefits||[]).map(b => <span key={b} className="badge badge-teal">{b}</span>)}
              </div>
              <div className="text-xs text-gray-500 border-t border-gray-100 pt-3 grid grid-cols-2 gap-2">
                <span><strong>Interview:</strong> {c.interview}</span>
                <span><strong>Notice:</strong> {c.notice}</span>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}
