import { useState } from 'react'
import { startRun } from '../api/client'

export default function NewRunForm({ onStarted }) {
  const [open, setOpen] = useState(false)
  const [modelId, setModelId] = useState('customer_churn_score_001')
  const [repoUrl, setRepoUrl] = useState('')
  const [submitting, setSubmitting] = useState(false)
  const [error, setError] = useState(null)

  async function submit(e) {
    e.preventDefault()
    setSubmitting(true)
    setError(null)
    try {
      const run = await startRun(modelId, repoUrl)
      setOpen(false)
      setRepoUrl('')
      onStarted?.(run)
    } catch (err) {
      setError(err.message)
    } finally {
      setSubmitting(false)
    }
  }

  if (!open) {
    return (
      <button
        onClick={() => setOpen(true)}
        className="rounded-lg bg-teal-600 px-4 py-2 text-sm font-medium text-white shadow-sm transition hover:bg-teal-500"
      >
        + New Run
      </button>
    )
  }

  return (
    <form onSubmit={submit} className="flex flex-col gap-3 rounded-xl border border-slate-200 bg-white p-4 shadow-sm md:flex-row md:items-end">
      <div className="flex-1">
        <label className="mb-1 block text-xs font-medium text-slate-500">Model ID</label>
        <input
          value={modelId}
          onChange={(e) => setModelId(e.target.value)}
          required
          className="w-full rounded-md border border-slate-300 bg-white px-3 py-1.5 text-sm text-slate-800 focus:border-teal-400 focus:outline-none focus:ring-2 focus:ring-teal-100"
        />
      </div>
      <div className="flex-1">
        <label className="mb-1 block text-xs font-medium text-slate-500">
          GitLab Repo URL <span className="text-slate-400">(blank = fixture repo)</span>
        </label>
        <input
          value={repoUrl}
          onChange={(e) => setRepoUrl(e.target.value)}
          placeholder="https://gitlab.example.com/team/model-repo.git"
          className="w-full rounded-md border border-slate-300 bg-white px-3 py-1.5 text-sm text-slate-800 placeholder:text-slate-400 focus:border-teal-400 focus:outline-none focus:ring-2 focus:ring-teal-100"
        />
      </div>
      <div className="flex gap-2">
        <button
          type="submit"
          disabled={submitting}
          className="rounded-lg bg-teal-600 px-4 py-2 text-sm font-medium text-white shadow-sm transition hover:bg-teal-500 disabled:opacity-50"
        >
          {submitting ? 'Starting…' : 'Start Run'}
        </button>
        <button
          type="button"
          onClick={() => setOpen(false)}
          className="rounded-lg border border-slate-300 px-4 py-2 text-sm text-slate-600 transition hover:bg-slate-50"
        >
          Cancel
        </button>
      </div>
      {error && <p className="text-xs text-red-600 md:ml-2">{error}</p>}
    </form>
  )
}
