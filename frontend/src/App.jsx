import { BrowserRouter, Routes, Route, NavLink } from 'react-router-dom'
import RunsListPage from './pages/RunsListPage'
import RunDetailPage from './pages/RunDetailPage'
import ReviewQueuePage from './pages/ReviewQueuePage'

function Nav() {
  const linkClass = ({ isActive }) =>
    `rounded-md px-3 py-1.5 text-sm font-medium transition ${
      isActive ? 'bg-teal-50 text-teal-700' : 'text-slate-500 hover:bg-slate-100 hover:text-slate-800'
    }`

  return (
    <header className="sticky top-0 z-10 border-b border-slate-200 bg-white/95 backdrop-blur">
      <div className="mx-auto flex max-w-6xl items-center justify-between px-6 py-3.5">
        <div className="flex items-center gap-2.5">
          <span className="flex h-7 w-7 items-center justify-center rounded-md bg-teal-600 text-sm font-semibold text-white">
            M
          </span>
          <span className="text-[15px] font-semibold text-slate-900">Model Migration Console</span>
          <span className="rounded-full border border-slate-200 bg-slate-50 px-2 py-0.5 text-[10px] font-medium uppercase tracking-wide text-slate-400">
            POC
          </span>
        </div>
        <nav className="flex gap-1">
          <NavLink to="/" end className={linkClass}>
            Runs
          </NavLink>
          <NavLink to="/review" className={linkClass}>
            Review Queue
          </NavLink>
        </nav>
      </div>
    </header>
  )
}

export default function App() {
  return (
    <BrowserRouter>
      <div className="min-h-screen bg-slate-50">
        <Nav />
        <main className="mx-auto max-w-6xl px-6 py-8">
          <Routes>
            <Route path="/" element={<RunsListPage />} />
            <Route path="/runs/:runId" element={<RunDetailPage />} />
            <Route path="/review" element={<ReviewQueuePage />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  )
}
