export default function EtlPanel({ etlResult }) {
  if (!etlResult) {
    return <p className="text-sm text-slate-400">ETL has not run yet.</p>
  }
  const schema = etlResult.schema || []

  return (
    <div className="space-y-4">
      <div className="grid grid-cols-2 gap-3 md:grid-cols-4">
        <Stat label="Model Type" value={etlResult.model_type} />
        <Stat label="Rows Loaded" value={etlResult.row_count} />
        <Stat label="Null Rate" value={`${(etlResult.null_rate * 100).toFixed(2)}%`} />
        <Stat
          label="Schema Match"
          value={etlResult.schema_match ? 'Yes' : 'No'}
          good={etlResult.schema_match}
        />
      </div>
      <div className="font-mono text-xs text-slate-400">{etlResult.table_id}</div>
      <div>
        <h4 className="mb-2 text-sm font-medium text-slate-600">Schema</h4>
        <div className="flex flex-wrap gap-2">
          {schema.map((c) => (
            <span key={c.name} className="rounded-md border border-slate-200 bg-slate-50 px-2.5 py-1 text-xs font-mono text-slate-600">
              {c.name} <span className="text-slate-400">· {c.type}</span>
            </span>
          ))}
        </div>
      </div>
    </div>
  )
}

function Stat({ label, value, good }) {
  return (
    <div className="rounded-lg border border-slate-200 bg-white p-3">
      <div className="text-xs text-slate-400">{label}</div>
      <div className={`mt-1 text-lg font-semibold ${good === false ? 'text-red-600' : good === true ? 'text-emerald-600' : 'text-slate-900'}`}>
        {value}
      </div>
    </div>
  )
}
