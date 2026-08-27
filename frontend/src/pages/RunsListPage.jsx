import { useEffect, useState, useCallback } from 'react'
import { Link } from 'react-router-dom'
import { listRuns } from '../api/client'
import StatusBadge from '../components/StatusBadge'
import NewRunForm from '../components/NewRunForm'

function formatDuration(start, end) {
  if (!start) return '-'
  const s = new Date(start).getTime()
  const e = end ? new Date(end).getTime() : Date.now()
  const secs = Math.max(0, Math.round((e - s) / 1000))
  if (secs < 60) return `${secs}s`
  return `${Math.floor(secs / 60)}m ${secs % 60}s`
}

export default function RunsListPage() {
  const [runs, setRuns] = useState([])
  const [loading, setLoading] = useState(true)

  const refresh = useCallback(() => {
    listRuns().then((data) => {
      setRuns(data)
      setLoading(false)
    })
  }, [])

  useEffect(() => {
    refresh()
    const interval = setInterval(refresh, 3000)
    return () => clearInterval(interval)
  }, [refresh])

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-semibold text-slate-900">Pipeline Runs</h1>
          <p className="text-sm text-slate-500">Legacy Teradata/BTEQ → GCP model migration runs</p>
        </div>
        <NewRunForm onStarted={refresh} />
      </div>

      <div className="overflow-x-auto rounded-xl border border-slate-200 bg-white shadow-sm">
        <table className="w-full text-sm">
          <thead className="border-b border-slate-200 bg-slate-50 text-slate-500">
            <tr>
              <th className="px-4 py-3 text-left font-medium">Model ID</th>
              <th className="px-4 py-3 text-left font-medium">Status</th>
              <th className="px-4 py-3 text-left font-medium">Current Stage</th>
              <th className="px-4 py-3 text-left font-medium">Started</th>
              <th className="px-4 py-3 text-left font-medium">Duration</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-100">
            {!loading && runs.length === 0 && (
              <tr>
                <td colSpan={5} className="px-4 py-8 text-center text-slate-400">
                  No runs yet. Start one above.
                </td>
              </tr>
            )}
            {runs.map((run) => (
              <tr key={run.run_id} className="hover:bg-slate-50">
                <td className="px-4 py-3">
                  <Link to={`/runs/${run.run_id}`} className="font-medium text-teal-600 hover:underline">
                    {run.model_id}
                  </Link>
                  <div className="font-mono text-xs text-slate-400">{run.run_id.slice(0, 8)}</div>
                </td>
                <td className="px-4 py-3">
                  <StatusBadge status={run.status} />
                </td>
                <td className="px-4 py-3 capitalize text-slate-600">{run.current_stage}</td>
                <td className="px-4 py-3 text-slate-500">{new Date(run.created_at).toLocaleString()}</td>
                <td className="px-4 py-3 text-slate-500">
                  {formatDuration(run.created_at, run.status !== 'running' ? run.updated_at : null)}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}
