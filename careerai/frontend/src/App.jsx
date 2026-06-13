import React from 'react'
import { Routes, Route, Navigate } from 'react-router-dom'
import { Toaster } from 'react-hot-toast'

import Layout from './components/Layout'
import JobsPage from './pages/JobsPage'
import ResumePage from './pages/ResumePage'
import TrackerPage from './pages/TrackerPage'
import SalaryPage from './pages/SalaryPage'
import CompaniesPage from './pages/CompaniesPage'
import SkillsPage from './pages/SkillsPage'
//import RoadmapPage from './pages/RoadmapPage'
//import InterviewPage from './pages/InterviewPage'
import AdvisorPage from './pages/AdvisorPage'
import NetworkPage from './pages/NetworkPage'
import LoginPage from './pages/LoginPage'

export default function App() {
  return (
    <>
      <Toaster position="bottom-right" toastOptions={{ style: { background: '#1D9E75', color: '#fff', fontSize: '13px' } }} />
      <Routes>
        <Route path="/login" element={<LoginPage />} />
        <Route path="/" element={<Layout />}>
          <Route index element={<Navigate to="/jobs" replace />} />
          <Route path="jobs"       element={<JobsPage />} />
          <Route path="resume"     element={<ResumePage />} />
          <Route path="tracker"    element={<TrackerPage />} />
          <Route path="salary"     element={<SalaryPage />} />
          <Route path="companies"  element={<CompaniesPage />} />
          <Route path="skills"     element={<SkillsPage />} />
          
          
          <Route path="advisor"    element={<AdvisorPage />} />
          <Route path="network"    element={<NetworkPage />} />
        </Route>
      </Routes>
    </>
  )
}
