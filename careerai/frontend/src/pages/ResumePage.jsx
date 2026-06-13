import React, { useState, useCallback } from 'react'
import { useDropzone } from 'react-dropzone'
import { Upload, FileText, CheckCircle, AlertCircle, Sparkles } from 'lucide-react'
import { resumeApi } from '../utils/api'
import toast from 'react-hot-toast'

export default function ResumePage() {
  const [analysis, setAnalysis] = useState(null)
  const [loading, setLoading] = useState(false)
  const [jd, setJd] = useState('')
  const [matchResult, setMatchResult] = useState(null)
  const [matchLoading, setMatchLoading] = useState(false)
  const [resumeText, setResumeText] = useState('')

  const onDrop = useCallback(async (files) => {
    if (!files.length) return
    setLoading(true)
    try {
      const res = await resumeApi.analyze(files[0])
      setAnalysis(res.data)
      setResumeText(files[0].name)
      toast.success('Resume analyzed!')
    } catch { toast.error('Analysis failed. Check API connection.') }
    finally { setLoading(false) }
  }, [])

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop, accept: { 'application/pdf': ['.pdf'], 'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx'], 'text/plain': ['.txt'] }, maxFiles: 1
  })

  const matchJD = async () => {
    if (!jd.trim()) return toast.error('Paste a job description first')
    setMatchLoading(true)
    try {
      const res = await resumeApi.matchJD(resumeText || 'Python, React, SQL developer with 3 years experience', jd)
      setMatchResult(res.data)
    } catch { toast.error('Match failed') }
    finally { setMatchLoading(false) }
  }

  const scoreColor = (s) => s >= 75 ? 'text-emerald-600' : s >= 50 ? 'text-amber-600' : 'text-red-500'
  const barColor  = (s) => s >= 75 ? 'bg-emerald-500' : s >= 50 ? 'bg-amber-400' : 'bg-red-400'

  return (
    <div>
      <div className="page-header">
        <h1 className="page-title">Resume Analyzer & ATS Optimizer</h1>
      </div>
      <div className="page-body max-w-2xl">

        {/* Upload zone */}
        <div {...getRootProps()} className={`border-2 border-dashed rounded-xl p-8 text-center cursor-pointer transition-colors mb-4 ${isDragActive ? 'border-brand-500 bg-brand-50' : 'border-gray-200 hover:border-brand-300'}`}>
          <input {...getInputProps()} />
          <Upload size={28} className="mx-auto mb-2 text-gray-400" />
          <p className="font-medium text-sm text-gray-700">{isDragActive ? 'Drop your resume here' : 'Drag & drop or click to upload'}</p>
          <p className="text-xs text-gray-400 mt-1">PDF, DOCX or TXT · max 5MB</p>
        </div>

        {loading && (
          <div className="card text-center py-10">
            <div className="w-8 h-8 border-2 border-gray-200 border-t-brand-500 rounded-full animate-spin mx-auto mb-3" />
            <p className="text-sm text-gray-500">Analyzing with AI...</p>
          </div>
        )}

        {analysis && !loading && (
          <div className="space-y-4">
            {/* ATS Score */}
            <div className="card text-center">
              <p className="section-label">ATS Score</p>
              <div className={`text-5xl font-semibold mb-1 ${scoreColor(analysis.ats_score)}`}>
                {analysis.ats_score}
              </div>
              <p className="text-xs text-gray-400">
                {analysis.ats_score >= 75 ? '✓ Good — minor improvements recommended' : analysis.ats_score >= 50 ? '⚠ Moderate — needs optimization' : '✗ Weak — significant improvements needed'}
              </p>
            </div>

            {/* Skills */}
            <div className="card">
              <p className="section-label">Skills Detected</p>
              <div className="flex flex-wrap gap-1.5">
                {(analysis.skills_found || []).map(s => <span key={s} className="tag">{s}</span>)}
              </div>
            </div>

            {/* Section Scores */}
            <div className="card">
              <p className="section-label">Section Scores</p>
              <div className="space-y-3">
                {Object.entries(analysis.section_scores || {}).map(([sec, score]) => (
                  <div key={sec}>
                    <div className="flex justify-between text-xs mb-1">
                      <span className="text-gray-600">{sec}</span>
                      <span className={scoreColor(score)}>{score}%</span>
                    </div>
                    <div className="progress-bar">
                      <div className={`progress-fill ${barColor(score)}`} style={{ width: `${score}%` }} />
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* Recommendations */}
            <div className="card">
              <p className="section-label flex items-center gap-1"><Sparkles size={12} /> AI Recommendations</p>
              <div className="space-y-2">
                {(analysis.recommendations || []).map((r, i) => (
                  <div key={i} className="flex gap-2 text-sm">
                    <CheckCircle size={14} className="text-brand-500 flex-shrink-0 mt-0.5" />
                    <span className="text-gray-600">{r}</span>
                  </div>
                ))}
              </div>
            </div>

            {/* Missing keywords */}
            {(analysis.keywords_missing || []).length > 0 && (
              <div className="card border-amber-100 bg-amber-50">
                <p className="section-label text-amber-700">Missing Keywords</p>
                <div className="flex flex-wrap gap-1.5">
                  {analysis.keywords_missing.map(k => (
                    <span key={k} className="badge badge-amber"><AlertCircle size={10} /> {k}</span>
                  ))}
                </div>
              </div>
            )}
          </div>
        )}

        {/* JD Matcher */}
        <div className="card mt-4">
          <p className="section-label">Job Description Matcher</p>
          <textarea className="input text-sm resize-none mb-3" rows={4}
            placeholder="Paste a job description here to check match score..."
            value={jd} onChange={e => setJd(e.target.value)} />
          <button className="btn btn-primary text-sm" onClick={matchJD} disabled={matchLoading}>
            {matchLoading ? <span className="w-4 h-4 border-2 border-white/40 border-t-white rounded-full animate-spin" /> : <Sparkles size={14} />}
            Analyze Match
          </button>

          {matchResult && (
            <div className="mt-4 space-y-3">
              <div className="flex items-center gap-3">
                <span className={`text-3xl font-semibold ${scoreColor(matchResult.match_score)}`}>{matchResult.match_score}%</span>
                <span className={`badge ${matchResult.verdict?.includes('Strong') ? 'badge-teal' : matchResult.verdict?.includes('Moderate') ? 'badge-amber' : 'badge-red'}`}>{matchResult.verdict}</span>
              </div>
              <div>
                <p className="text-xs text-gray-400 mb-1">Matched Keywords</p>
                <div className="flex flex-wrap gap-1">{(matchResult.matched_keywords||[]).map(k=><span key={k} className="badge badge-teal">{k}</span>)}</div>
              </div>
              <div>
                <p className="text-xs text-gray-400 mb-1">Missing Keywords</p>
                <div className="flex flex-wrap gap-1">{(matchResult.missing_keywords||[]).map(k=><span key={k} className="badge badge-red">{k}</span>)}</div>
              </div>
              {(matchResult.suggestions||[]).length > 0 && (
                <div>
                  <p className="text-xs text-gray-400 mb-1">Suggestions</p>
                  <ul className="space-y-1">{matchResult.suggestions.map((s,i)=><li key={i} className="text-xs text-gray-600 flex gap-1"><span className="text-brand-500">→</span>{s}</li>)}</ul>
                </div>
              )}
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
