import React, { useState } from 'react'
import { Outlet, NavLink, useNavigate } from 'react-router-dom'
import {
  Search, FileText, LayoutDashboard, BarChart2, Building2,
  Wrench, Map, Mic, MessageCircle, Users, LogOut, Menu, X, Zap
} from 'lucide-react'

const NAV = [
  { to: '/jobs',      icon: Search,        label: 'Jobs' },
  { to: '/resume',    icon: FileText,      label: 'Resume' },
  { to: '/tracker',   icon: LayoutDashboard,  label: 'Tracker' },
  { to: '/salary',    icon: BarChart2,     label: 'Salaries' },
  { to: '/companies', icon: Building2,     label: 'Companies' },
  { to: '/skills',    icon: Wrench,        label: 'Skill Gap' },
  //{ to: '/roadmap',   icon: Map,           label: 'Roadmap' },
  //{ to: '/interview', icon: Mic,           label: 'Interview' },
  { to: '/advisor',   icon: MessageCircle, label: 'AI Advisor' },
  { to: '/network',   icon: Users,         label: 'Network' },
]

export default function Layout() {
  const [collapsed, setCollapsed] = useState(false)
  const navigate = useNavigate()

  return (
    <div className="flex h-screen bg-gray-50 font-sans overflow-hidden">
      {/* Sidebar */}
      <aside className={`${collapsed ? 'w-16' : 'w-52'} bg-white border-r border-gray-100 flex flex-col transition-all duration-200 flex-shrink-0`}>
        <div className="flex items-center gap-2 px-4 py-4 border-b border-gray-100">
          <div className="w-7 h-7 rounded-full bg-brand-500 flex items-center justify-center flex-shrink-0">
            <Zap size={14} className="text-white" />
          </div>
          {!collapsed && <span className="font-semibold text-gray-900 text-sm">CareerAI</span>}
          <button onClick={() => setCollapsed(!collapsed)} className="ml-auto text-gray-400 hover:text-gray-600 p-1 rounded">
            {collapsed ? <Menu size={15} /> : <X size={15} />}
          </button>
        </div>

        <nav className="flex-1 py-3 px-2 flex flex-col gap-0.5 overflow-y-auto">
          {NAV.map(({ to, icon: Icon, label }) => (
            <NavLink key={to} to={to}
              className={({ isActive }) =>
                `flex items-center gap-3 px-3 py-2 rounded-lg text-sm transition-colors ${
                  isActive
                    ? 'bg-brand-50 text-brand-600 font-medium'
                    : 'text-gray-500 hover:bg-gray-50 hover:text-gray-700'
                }`
              }>
              <Icon size={16} className="flex-shrink-0" />
              {!collapsed && <span>{label}</span>}
            </NavLink>
          ))}
        </nav>

        <div className="p-2 border-t border-gray-100">
          <button onClick={() => navigate('/login')}
            className="flex items-center gap-3 w-full px-3 py-2 rounded-lg text-sm text-gray-400 hover:text-red-500 hover:bg-red-50 transition-colors">
            <LogOut size={15} />
            {!collapsed && <span>Logout</span>}
          </button>
        </div>
      </aside>

      {/* Main */}
      <main className="flex-1 overflow-y-auto">
        <Outlet />
      </main>
    </div>
  )
}
