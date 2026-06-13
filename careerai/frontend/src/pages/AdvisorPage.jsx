import React, { useState, useRef, useEffect } from 'react'
import { Send, Sparkles } from 'lucide-react'
import { advisorApi } from '../utils/api'

const QUICK = [
  'What salary should I expect as SDE-2 at Flipkart?',
  'How do I negotiate a 90-day notice period?',
  'Best companies for freshers in India 2025?',
  'Should I accept ESOP at a Series B startup?',
  'How to switch from IT services to product company?',
  'Crack Google India interview as a 4yr engineer?',
]

export default function AdvisorPage() {
  const [messages, setMessages] = useState([
    { role: 'assistant', content: "Hi! I'm your CareerAI advisor, specialized in the Indian job market 🇮🇳\n\nI can help with:\n• Salary benchmarking in LPA\n• Indian company culture & interview prep\n• Notice period & ESOP negotiation\n• Career switch strategies\n• Resume & ATS optimization\n\nWhat would you like to explore today?" }
  ])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const bottomRef = useRef()

  useEffect(() => { bottomRef.current?.scrollIntoView({ behavior: 'smooth' }) }, [messages, loading])

  const send = async (text) => {
    const q = text || input.trim()
    if (!q) return
    setInput('')
    const history = [...messages, { role: 'user', content: q }]
    setMessages(history)
    setLoading(true)
    try {
      const res = await advisorApi.chat(history)
      setMessages(m => [...m, { role: 'assistant', content: res.data.reply }])
    } catch {
      setMessages(m => [...m, { role: 'assistant', content: 'Sorry, I had trouble connecting. Please check the API configuration.' }])
    } finally { setLoading(false) }
  }

  return (
    <div className="flex flex-col h-full">
      <div className="page-header">
        <div>
          <h1 className="page-title flex items-center gap-2"><Sparkles size={16} className="text-brand-500" /> AI Career Advisor</h1>
          <p className="text-xs text-gray-400 mt-0.5">Indian job market · Salary · Interview · Career switch</p>
        </div>
      </div>

      {/* Quick prompts */}
      <div className="px-4 py-2 border-b border-gray-100 bg-white flex gap-2 flex-wrap">
        {QUICK.map(q => (
          <button key={q} onClick={() => send(q)}
            className="text-xs px-3 py-1.5 rounded-full border border-gray-200 text-gray-500 hover:border-brand-300 hover:text-brand-600 transition-colors bg-white">
            {q}
          </button>
        ))}
      </div>

      {/* Messages */}
      <div className="flex-1 overflow-y-auto px-4 py-4 space-y-4 bg-gray-50">
        {messages.map((m, i) => (
          <div key={i} className={`flex ${m.role === 'user' ? 'justify-end' : 'justify-start'}`}>
            {m.role === 'assistant' && (
              <div className="w-7 h-7 rounded-full bg-brand-500 flex items-center justify-center flex-shrink-0 mr-2 mt-0.5">
                <Sparkles size={13} className="text-white" />
              </div>
            )}
            <div className={`max-w-lg px-4 py-3 rounded-2xl text-sm leading-relaxed whitespace-pre-wrap ${
              m.role === 'user'
                ? 'bg-brand-500 text-white rounded-tr-sm'
                : 'bg-white border border-gray-100 text-gray-700 rounded-tl-sm shadow-sm'
            }`}>
              {m.content}
            </div>
          </div>
        ))}

        {loading && (
          <div className="flex items-center gap-2">
            <div className="w-7 h-7 rounded-full bg-brand-500 flex items-center justify-center flex-shrink-0">
              <Sparkles size={13} className="text-white" />
            </div>
            <div className="bg-white border border-gray-100 rounded-2xl rounded-tl-sm px-4 py-3 flex gap-1.5 shadow-sm">
              <div className="typing-dot" /><div className="typing-dot" /><div className="typing-dot" />
            </div>
          </div>
        )}
        <div ref={bottomRef} />
      </div>

      {/* Input */}
      <div className="px-4 py-3 border-t border-gray-100 bg-white flex gap-2">
        <input className="input flex-1 text-sm" placeholder="Ask about salaries, notice periods, companies, interviews..."
          value={input} onChange={e => setInput(e.target.value)}
          onKeyDown={e => e.key === 'Enter' && !e.shiftKey && send()} />
        <button className="btn btn-primary px-4" onClick={() => send()} disabled={loading || !input.trim()}>
          <Send size={15} />
        </button>
      </div>
    </div>
  )
}
