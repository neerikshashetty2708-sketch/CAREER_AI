import React, { useState, useEffect } from 'react'
import { Plus, Trash2, Edit2, Check, X } from 'lucide-react'
import { applicationsApi } from '../utils/api'
import toast from 'react-hot-toast'

const STATUSES = ['saved','applied','screening','interview','offer','rejected','withdrawn']
const STATUS_COLORS = {
  saved: 'status-pill-saved', applied: 'status-pill-applied', screening: 'status-pill-screening',
  interview: 'status-pill-interview', offer: 'status-pill-offer',
  rejected: 'status-pill-rejected', withdrawn: 'badge badge-gray',
}
const PIPELINE = ['applied','screening','interview','offer','rejected']

export default function TrackerPage() {
  const [apps, setApps] = useState([])
  const [stats, setStats] = useState({})
  const [loading, setLoading] = useState(true)
  const [showAdd, setShowAdd] = useState(false)
  const [editId, setEditId] = useState(null)
  const [form, setForm] = useState({ company:'', role:'', location:'', salary:'', notes:'', status:'applied' })

  const load = async () => {
    try {
      const [aRes, sRes] = await Promise.all([applicationsApi.list(), applicationsApi.stats()])
      setApps(aRes.data.applications || [])
      setStats(sRes.data || {})
    } catch { toast.error('Failed to load applications') }
    finally { setLoading(false) }
  }

  useEffect(() => { load() }, [])

  const submit = async () => {
    if (!form.company || !form.role) return toast.error('Company and role are required')
    try {
      if (editId) {
        await applicationsApi.update(editId, form)
        toast.success('Updated!')
      } else {
        await applicationsApi.create(form)
        toast.success('Application added!')
      }
      setShowAdd(false); setEditId(null)
      setForm({ company:'', role:'', location:'', salary:'', notes:'', status:'applied' })
      load()
    } catch { toast.error('Failed to save') }
  }

  const del = async (id) => {
    await applicationsApi.delete(id)
    toast.success('Removed')
    load()
  }

  const changeStatus = async (id, status) => {
    await applicationsApi.update(id, { status })
    load()
  }

  const startEdit = (app) => {
    setEditId(app.id); setForm({ company: app.company, role: app.role, location: app.location || '', salary: app.salary || '', notes: app.notes || '', status: app.status })
    setShowAdd(true)
  }

  return (
    <div>
      <div className="page-header">
        <h1 className="page-title">Application Tracker</h1>
        <button className="btn btn-primary btn-sm" onClick={() => { setShowAdd(true); setEditId(null); setForm({ company:'', role:'', location:'', salary:'', notes:'', status:'applied' }) }}>
          <Plus size={14} /> Add Application
        </button>
      </div>

      <div className="page-body">
        {/* Pipeline Stats */}
        <div className="grid grid-cols-5 gap-3 mb-5">
          {PIPELINE.map(s => (
            <div key={s} className="stat-card">
              <div className="stat-value">{stats[s] || 0}</div>
              <div className="stat-label capitalize">{s}</div>
            </div>
          ))}
        </div>

        {/* Add / Edit Form */}
        {showAdd && (
          <div className="card mb-5 border-brand-200 bg-brand-50/30">
            <p className="section-label">{editId ? 'Edit Application' : 'New Application'}</p>
            <div className="grid grid-cols-2 gap-3 mb-3">
              <input className="input text-sm" placeholder="Company *" value={form.company} onChange={e => setForm(f=>({...f,company:e.target.value}))} />
              <input className="input text-sm" placeholder="Role *" value={form.role} onChange={e => setForm(f=>({...f,role:e.target.value}))} />
              <input className="input text-sm" placeholder="Location" value={form.location} onChange={e => setForm(f=>({...f,location:e.target.value}))} />
              <input className="input text-sm" placeholder="Salary offered" value={form.salary} onChange={e => setForm(f=>({...f,salary:e.target.value}))} />
              <select className="select text-sm" value={form.status} onChange={e => setForm(f=>({...f,status:e.target.value}))}>
                {STATUSES.map(s => <option key={s} value={s}>{s.charAt(0).toUpperCase()+s.slice(1)}</option>)}
              </select>
              <input className="input text-sm" placeholder="Notes" value={form.notes} onChange={e => setForm(f=>({...f,notes:e.target.value}))} />
            </div>
            <div className="flex gap-2">
              <button className="btn btn-primary btn-sm" onClick={submit}><Check size={13} /> Save</button>
              <button className="btn btn-sm" onClick={() => { setShowAdd(false); setEditId(null) }}><X size={13} /> Cancel</button>
            </div>
          </div>
        )}

        {/* Table */}
        {loading ? (
          <div className="flex justify-center py-16"><div className="w-8 h-8 border-2 border-gray-200 border-t-brand-500 rounded-full animate-spin" /></div>
        ) : (
          <div className="card p-0 overflow-hidden">
            <table className="w-full text-sm">
              <thead>
                <tr className="border-b border-gray-100">
                  {['Company','Role','Location','Salary','Applied','Status','Actions'].map(h => (
                    <th key={h} className="text-left px-4 py-3 text-xs font-medium text-gray-400">{h}</th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {apps.map(app => (
                  <tr key={app.id} className="border-b border-gray-50 hover:bg-gray-50 transition-colors">
                    <td className="px-4 py-3 font-medium text-gray-900">{app.company}</td>
                    <td className="px-4 py-3 text-gray-600">{app.role}</td>
                    <td className="px-4 py-3 text-gray-500 text-xs">{app.location}</td>
                    <td className="px-4 py-3 text-gray-600 text-xs">{app.salary}</td>
                    <td className="px-4 py-3 text-gray-400 text-xs">{app.applied_date?.slice(0,10)}</td>
                    <td className="px-4 py-3">
                      <select value={app.status} onChange={e => changeStatus(app.id, e.target.value)}
                        className="text-xs border-0 bg-transparent cursor-pointer focus:outline-none">
                        {STATUSES.map(s => <option key={s} value={s}>{s.charAt(0).toUpperCase()+s.slice(1)}</option>)}
                      </select>
                      <span className={STATUS_COLORS[app.status] || 'badge badge-gray'}>{app.status}</span>
                    </td>
                    <td className="px-4 py-3">
                      <div className="flex gap-1">
                        <button className="btn btn-sm p-1.5" onClick={() => startEdit(app)}><Edit2 size={12} /></button>
                        <button className="btn btn-sm p-1.5 text-red-400 hover:bg-red-50" onClick={() => del(app.id)}><Trash2 size={12} /></button>
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
            {apps.length === 0 && (
              <div className="text-center py-12 text-gray-400 text-sm">No applications yet. Add your first one!</div>
            )}
          </div>
        )}
      </div>
    </div>
  )
}
