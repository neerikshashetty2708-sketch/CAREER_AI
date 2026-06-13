// NetworkPage.jsx
import React, { useState } from 'react'
import { Plus, Copy, Trash2, Users } from 'lucide-react'
import toast from 'react-hot-toast'

const TEMPLATES = [
  { label: 'Cold Outreach', text: `Hi [Name],\n\nI came across your profile on LinkedIn and noticed you're at [Company] as a [Role]. I'm a [Your Role] with [X] years of experience in [skills], actively exploring new opportunities.\n\nI'd love to learn about the engineering culture at [Company]. Would you be open to a quick 15-minute chat?\n\nThanks!\n[Your Name]` },
  { label: 'Referral Ask', text: `Hi [Name],\n\nHope you're doing well! I noticed you work at [Company] and I'm very interested in the [Role] opening there.\n\nI have [X] years of experience in [skills] and believe I'd be a strong fit. Would you be comfortable referring me internally? I can share my resume.\n\nBest,\n[Your Name]` },
  { label: 'Follow-up', text: `Hi [Name],\n\nI wanted to follow up on my application for [Role] at [Company] submitted on [Date].\n\nI remain excited about this opportunity and would love any update on the process.\n\nThank you!\n[Your Name]` },
]

const STATUS_COLORS = { Pending: 'badge-gray', Replied: 'badge-teal', 'Meeting Set': 'badge-blue', Declined: 'badge-red' }

export default function NetworkPage() {
  const [contacts, setContacts] = useState([
    { id:1, name:'Priya Sharma', company:'Razorpay', type:'Referral', status:'Replied', date:'Jun 8' },
    { id:2, name:'Arjun Mehta', company:'Flipkart', type:'Recruiter', status:'Pending', date:'Jun 5' },
    { id:3, name:'Deepa Nair', company:'Google India', type:'Mentor', status:'Meeting Set', date:'Jun 10' },
  ])
  const [form, setForm] = useState({ name:'', company:'', type:'Referral' })
  const [tmplIdx, setTmplIdx] = useState(0)

  const add = () => {
    if (!form.name || !form.company) return toast.error('Name and company required')
    setContacts(c => [...c, { ...form, id: Date.now(), status: 'Pending', date: new Date().toLocaleDateString('en-IN', { day: 'numeric', month: 'short' }) }])
    setForm({ name:'', company:'', type:'Referral' })
    toast.success('Contact added!')
  }

  return (
    <div>
      <div className="page-header"><h1 className="page-title">Networking Tracker</h1></div>
      <div className="page-body max-w-2xl">
        <div className="card mb-4">
          <p className="section-label">Add Contact</p>
          <div className="flex gap-2">
            <input className="input text-sm flex-1" placeholder="Name" value={form.name} onChange={e => setForm(f=>({...f,name:e.target.value}))} />
            <input className="input text-sm flex-1" placeholder="Company" value={form.company} onChange={e => setForm(f=>({...f,company:e.target.value}))} />
            <select className="select text-sm w-32" value={form.type} onChange={e => setForm(f=>({...f,type:e.target.value}))}>
              {['Referral','Recruiter','Mentor','Peer'].map(t => <option key={t}>{t}</option>)}
            </select>
            <button className="btn btn-primary btn-sm" onClick={add}><Plus size={14} /></button>
          </div>
        </div>

        <div className="card mb-4">
          <p className="section-label">Contacts</p>
          {contacts.length === 0 ? (
            <div className="text-center py-8 text-gray-400"><Users size={24} className="mx-auto mb-2 opacity-40" /><p className="text-sm">No contacts yet</p></div>
          ) : (
            <div className="space-y-2">
              {contacts.map(c => (
                <div key={c.id} className="flex items-center gap-3 py-2 border-b border-gray-50 last:border-0">
                  <div className="w-8 h-8 rounded-full bg-brand-50 flex items-center justify-center text-xs font-medium text-brand-600 flex-shrink-0">
                    {c.name.split(' ').map(n=>n[0]).join('')}
                  </div>
                  <div className="flex-1">
                    <div className="text-sm font-medium">{c.name}</div>
                    <div className="text-xs text-gray-400">{c.company} · {c.type}</div>
                  </div>
                  <span className={`badge ${STATUS_COLORS[c.status]||'badge-gray'}`}>{c.status}</span>
                  <span className="text-xs text-gray-300">{c.date}</span>
                  <button className="btn btn-sm p-1.5 text-red-400 hover:bg-red-50" onClick={() => setContacts(cs => cs.filter(x=>x.id!==c.id))}><Trash2 size={12} /></button>
                </div>
              ))}
            </div>
          )}
        </div>

        <div className="card">
          <p className="section-label">LinkedIn Message Templates</p>
          <div className="flex gap-2 mb-3">
            {TEMPLATES.map((t, i) => (
              <button key={i} onClick={() => setTmplIdx(i)}
                className={`btn btn-sm text-xs ${tmplIdx===i ? 'bg-brand-500 text-white border-brand-500' : ''}`}>{t.label}</button>
            ))}
          </div>
          <pre className="text-xs text-gray-600 bg-gray-50 rounded-lg p-3 whitespace-pre-wrap leading-relaxed font-sans">
            {TEMPLATES[tmplIdx].text}
          </pre>
          <button className="btn btn-sm mt-2" onClick={() => { navigator.clipboard.writeText(TEMPLATES[tmplIdx].text); toast.success('Copied!') }}>
            <Copy size={12} /> Copy Template
          </button>
        </div>
      </div>
    </div>
  )
}
