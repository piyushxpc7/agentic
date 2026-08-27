const CATEGORY_COLORS = {
  espx_config_bteq: 'text-sky-700',
  models_dependencies: 'text-emerald-700',
  model_logic_bteq: 'text-teal-700',
}

export default function ClassifyPanel({ classifications = [] }) {
  if (!classifications.length) {
    return <p className="text-sm text-slate-400">No files classified yet.</p>
  }
  return (
    <div className="overflow-x-auto rounded-lg border border-slate-200">
      <table className="w-full text-sm">
        <thead className="border-b border-slate-200 bg-slate-50 text-slate-500">
          <tr>
            <th className="px-4 py-2 text-left font-medium">File</th>
            <th className="px-4 py-2 text-left font-medium">Category</th>
            <th className="px-4 py-2 text-left font-medium">Confidence</th>
            <th className="px-4 py-2 text-left font-medium">Method</th>
          </tr>
        </thead>
        <tbody className="divide-y divide-slate-100">
          {classifications.map((f) => (
            <tr key={f.path} className="hover:bg-slate-50">
              <td className="px-4 py-2 font-mono text-xs text-slate-700">{f.path}</td>
              <td className={`px-4 py-2 font-medium ${CATEGORY_COLORS[f.category] || 'text-slate-600'}`}>
                {f.category}
              </td>
              <td className="px-4 py-2 text-slate-600">{(f.confidence * 100).toFixed(0)}%</td>
              <td className="px-4 py-2">
                <span className={`rounded px-1.5 py-0.5 text-xs font-medium ${f.method === 'llm' ? 'bg-teal-50 text-teal-700' : 'bg-slate-100 text-slate-600'}`}>
                  {f.method}
                </span>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
