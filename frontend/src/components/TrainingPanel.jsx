export default function TrainingPanel({ trainingResult }) {
  if (!trainingResult) {
    return <p className="text-sm text-slate-400">Training has not run yet.</p>
  }
  const metrics = trainingResult.metrics || {}
  const evaluation = trainingResult.evaluation
  const comparisons = evaluation?.comparisons || {}

  return (
    <div className="space-y-4">
      {trainingResult.framework && (
        <div className="text-sm text-slate-500">
          Trained with{' '}
          <span className="rounded-full bg-sky-50 px-2 py-0.5 font-mono text-xs font-medium text-sky-700">
            {trainingResult.framework}
          </span>{' '}
          — a deliberate rebuild, not a port of the original algorithm.
        </div>
      )}

      <div className="grid grid-cols-2 gap-3 md:grid-cols-4">
        {Object.entries(metrics).map(([k, v]) => (
          <div key={k} className="rounded-lg border border-slate-200 bg-white p-3">
            <div className="text-xs uppercase text-slate-400">{k}</div>
            <div className="mt-1 text-lg font-semibold text-emerald-600">
              {typeof v === 'number' ? v.toFixed(4) : v}
            </div>
          </div>
        ))}
      </div>

      {Object.keys(comparisons).length > 0 && (
        <div className="rounded-lg border border-slate-200 bg-white p-4">
          <div className="mb-2 flex items-center justify-between">
            <span className="font-medium text-slate-700">
              vs. original model (aggregate metrics, tolerance ±{evaluation.tolerance})
            </span>
            <span
              className={
                'rounded-full px-2 py-0.5 text-xs font-medium ' +
                (evaluation.passed
                  ? 'bg-emerald-50 text-emerald-700'
                  : 'bg-rose-50 text-rose-700')
              }
            >
              {evaluation.passed ? 'within tolerance' : 'out of tolerance'}
            </span>
          </div>
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead className="text-slate-500">
                <tr>
                  <th className="px-2 py-1 text-left font-medium">Metric</th>
                  <th className="px-2 py-1 text-left font-medium">Original (H2O)</th>
                  <th className="px-2 py-1 text-left font-medium">Migrated</th>
                  <th className="px-2 py-1 text-left font-medium">Δ</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100">
                {Object.entries(comparisons).map(([name, c]) => (
                  <tr key={name}>
                    <td className="px-2 py-1 text-slate-600">{name}</td>
                    <td className="px-2 py-1 font-mono text-xs text-slate-500">{c.baseline.toFixed(4)}</td>
                    <td className="px-2 py-1 font-mono text-xs text-slate-500">{c.migrated.toFixed(4)}</td>
                    <td className={'px-2 py-1 font-mono text-xs ' + (c.within_tolerance ? 'text-emerald-600' : 'text-amber-600')}>
                      {c.delta > 0 ? '+' : ''}{c.delta.toFixed(4)}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      <div className="rounded-lg border border-slate-200 bg-white p-4 text-sm">
        <div className="mb-2 font-medium text-slate-700">Registered model</div>
        <div className="space-y-1 font-mono text-xs text-slate-500">
          <div>registry: {trainingResult.model_registry_id}</div>
          <div>endpoint: {trainingResult.endpoint_id}</div>
          <div>serving uri: {trainingResult.endpoint_uri}</div>
        </div>
      </div>
    </div>
  )
}
