export default function JudgePanel({ judgeScores = [] }) {
  if (!judgeScores.length) {
    return <p className="text-sm text-slate-400">No judge scores yet.</p>
  }

  const maxAttempt = Math.max(...judgeScores.map((j) => j.attempt))

  return (
    <div className="space-y-3">
      <p className="text-sm text-slate-500">
        Retry rounds so far: <span className="font-semibold text-slate-800">{maxAttempt}</span>
      </p>
      <div className="overflow-x-auto rounded-lg border border-slate-200">
        <table className="w-full text-sm">
          <thead className="border-b border-slate-200 bg-slate-50 text-slate-500">
            <tr>
              <th className="px-4 py-2 text-left font-medium">File</th>
              <th className="px-4 py-2 text-left font-medium">Attempt</th>
              <th className="px-4 py-2 text-left font-medium">LLM score</th>
              <th className="px-4 py-2 text-left font-medium">Execution parity</th>
              <th className="px-4 py-2 text-left font-medium">Blended score</th>
              <th className="px-4 py-2 text-left font-medium">Justification</th>
              <th className="px-4 py-2 text-left font-medium">Review</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-100">
            {judgeScores.map((j, i) => (
              <tr key={`${j.path}-${j.attempt}-${i}`} className="hover:bg-slate-50">
                <td className="px-4 py-2 font-mono text-xs text-slate-700">{j.path}</td>
                <td className="px-4 py-2 text-slate-600">{j.attempt}</td>
                <td className="px-4 py-2 text-slate-600">
                  {j.llm_score != null ? j.llm_score.toFixed(2) : j.score.toFixed(2)}
                </td>
                <td className="px-4 py-2">
                  {j.parity_executed ? (
                    <span
                      className={j.parity_score >= 0.8 ? 'text-emerald-600' : 'text-amber-600'}
                      title={j.parity_diff_summary || ''}
                    >
                      {j.parity_score.toFixed(2)}
                    </span>
                  ) : (
                    <span className="text-xs text-slate-400" title={j.parity_diff_summary || 'not applicable'}>
                      n/a
                    </span>
                  )}
                </td>
                <td className="px-4 py-2">
                  <span className={j.score >= 0.8 ? 'text-emerald-600' : 'text-amber-600'}>
                    {j.score.toFixed(2)}
                  </span>
                </td>
                <td className="px-4 py-2 max-w-md text-slate-500">{j.justification}</td>
                <td className="px-4 py-2">
                  {j.discrepancy_flag ? (
                    <span className="rounded-full bg-red-50 px-2 py-0.5 text-xs font-medium text-red-700">
                      LLM/execution disagree
                    </span>
                  ) : j.needs_manual_review ? (
                    <span className="rounded-full bg-rose-50 px-2 py-0.5 text-xs font-medium text-rose-700">
                      needs review
                    </span>
                  ) : (
                    <span className="text-xs text-slate-400">-</span>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}
