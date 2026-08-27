import { useEffect, useState, useCallback } from 'react'
import { Link } from 'react-router-dom'
import { getReviewQueue } from '../api/client'

export default function ReviewQueuePage() {
  const [items, setItems] = useState([])
  const [loading, setLoading] = useState(true)

  const refresh = useCallback(() => {
    getReviewQueue().then((data) => {
      setItems(data)
      setLoading(false)
    })
  }, [])

  useEffect(() => {
    refresh()
    const interval = setInterval(refresh, 5000)
    return () => clearInterval(interval)
  }, [refresh])

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-semibold text-slate-900">Manual Review Queue</h1>
        <p className="text-sm text-slate-500">
          Files/models that failed the judge threshold (0.8) after 2 retries, across all runs.
        </p>
      </div>

      <div className="overflow-x-auto rounded-xl border border-slate-200 bg-white shadow-sm">
        <table className="w-full text-sm">
          <thead className="border-b border-slate-200 bg-slate-50 text-slate-500">
            <tr>
              <th className="px-4 py-3 text-left font-medium">Model</th>
              <th className="px-4 py-3 text-left font-medium">Run</th>
              <th className="px-4 py-3 text-left font-medium">File</th>
              <th className="px-4 py-3 text-left font-medium">Final Score</th>
              <th className="px-4 py-3 text-left font-medium">Justification</th>
              <th className="px-4 py-3 text-left font-medium">Flagged At</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-100">
            {!loading && items.length === 0 && (
              <tr>
                <td colSpan={6} className="px-4 py-8 text-center text-slate-400">
                  Nothing needs manual review right now.
                </td>
              </tr>
            )}
            {items.map((item) => (
              <tr key={item.id} className="hover:bg-slate-50">
                <td className="px-4 py-3 text-slate-700">{item.run_model_id}</td>
                <td className="px-4 py-3">
                  <Link to={`/runs/${item.run_id}`} className="font-mono text-xs text-teal-600 hover:underline">
                    {item.run_id.slice(0, 8)}
                  </Link>
                </td>
                <td className="px-4 py-3 font-mono text-xs text-slate-600">{item.path}</td>
                <td className="px-4 py-3 font-medium text-amber-600">{item.score.toFixed(2)}</td>
                <td className="px-4 py-3 max-w-md text-slate-500">{item.justification}</td>
                <td className="px-4 py-3 text-slate-400">{new Date(item.created_at).toLocaleString()}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}
