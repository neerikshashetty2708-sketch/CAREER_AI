import React, { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { Zap } from 'lucide-react'
import { authApi } from '../utils/api'
import toast from 'react-hot-toast'

export default function LoginPage() {
  const [mode, setMode] = useState('login')
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [name, setName] = useState('')
  const [loading, setLoading] = useState(false)
  const navigate = useNavigate()

  const submit = async () => {
    if (!email || !password) return toast.error('Fill in all fields')
    setLoading(true)
    try {
      const res = mode === 'login'
        ? await authApi.login(email, password)
        : await authApi.register({ email, password, full_name: name })
      localStorage.setItem('token', res.data.access_token)
      toast.success(`Welcome${res.data.user?.full_name ? ', ' + res.data.user.full_name.split(' ')[0] : ''}!`)
      navigate('/jobs')
    } catch (e) {
      toast.error(e.response?.data?.detail || 'Authentication failed')
    } finally { setLoading(false) }
  }

  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center p-4">
      <div className="w-full max-w-sm">
        <div className="text-center mb-8">
          <div className="w-12 h-12 rounded-2xl bg-brand-500 flex items-center justify-center mx-auto mb-3">
            <Zap size={22} className="text-white" />
          </div>
          <h1 className="text-xl font-semibold">CareerAI</h1>
          <p className="text-sm text-gray-400 mt-1">Indian job market AI assistant</p>
        </div>

        <div className="card">
          <div className="flex gap-1 mb-5 bg-gray-100 rounded-lg p-1">
            {['login','register'].map(m => (
              <button key={m} onClick={() => setMode(m)}
                className={`flex-1 py-1.5 rounded-md text-sm font-medium transition-colors ${mode===m ? 'bg-white shadow-sm text-gray-900' : 'text-gray-500'}`}>
                {m === 'login' ? 'Sign In' : 'Register'}
              </button>
            ))}
          </div>

          <div className="space-y-3">
            {mode === 'register' && (
              <input className="input text-sm" placeholder="Full name" value={name} onChange={e => setName(e.target.value)} />
            )}
            <input className="input text-sm" type="email" placeholder="Email address" value={email} onChange={e => setEmail(e.target.value)} />
            <input className="input text-sm" type="password" placeholder="Password" value={password} onChange={e => setPassword(e.target.value)}
              onKeyDown={e => e.key === 'Enter' && submit()} />
          </div>

          <button className="btn btn-primary w-full justify-center mt-4" onClick={submit} disabled={loading}>
            {loading ? <span className="w-4 h-4 border-2 border-white/40 border-t-white rounded-full animate-spin" /> : null}
            {mode === 'login' ? 'Sign In' : 'Create Account'}
          </button>

          <div className="mt-4 p-3 bg-amber-50 rounded-lg border border-amber-100">
            <p className="text-xs text-amber-700 font-medium mb-1">Demo credentials</p>
            <p className="text-xs text-amber-600">Email: demo@careerai.in<br />Password: demo123</p>
            <button className="text-xs text-amber-700 underline mt-1" onClick={() => { setEmail('demo@careerai.in'); setPassword('demo123') }}>
              Fill automatically
            </button>
          </div>
        </div>
      </div>
    </div>
  )
}
