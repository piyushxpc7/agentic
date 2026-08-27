import { useState } from 'react'

export default function ConversionPanel({ conversions = [] }) {
  const byPath = {}
  for (const c of conversions) {
    if (!byPath[c.path] || c.attempt > byPath[c.path].attempt) byPath[c.path] = c
  }
  const files = Object.values(byPath)
  const [selected, setSelected] = useState(files[0]?.path)
  const active = files.find((f) => f.path === selected) || files[0]

  if (!files.length) {
    return <p className="text-sm text-slate-400">No files converted yet.</p>
  }

  return (
    <div className="grid grid-cols-1 gap-4 md:grid-cols-[220px_1fr]">
      <div className="flex flex-row gap-2 overflow-x-auto md:flex-col md:overflow-visible">
        {files.map((f) => (
          <button
            key={f.path}
            onClick={() => setSelected(f.path)}
            className={`shrink-0 rounded-lg border px-3 py-2 text-left text-xs font-mono transition
              ${active?.path === f.path
                ? 'border-teal-300 bg-teal-50 text-teal-700'
                : 'border-slate-200 text-slate-500 hover:border-slate-300 hover:bg-slate-50'}`}
          >
            {f.path}
            <div className="text-[10px] text-slate-400">attempt {f.attempt}</div>
          </button>
        ))}
      </div>

      {active && (
        <div className="space-y-4">
          <div className="grid grid-cols-1 gap-4 lg:grid-cols-2">
            <CodeBlock title="Original BTEQ" code={active.original_bteq} />
            <CodeBlock title={`Converted SQL (attempt ${active.attempt})`} code={active.converted_sql} />
          </div>
          <CodeBlock title="Converted Python" code={active.converted_python} />
        </div>
      )}
    </div>
  )
}

function CodeBlock({ title, code }) {
  return (
    <div className="overflow-hidden rounded-lg border border-slate-200">
      <div className="border-b border-slate-200 bg-slate-50 px-3 py-1.5 text-xs font-medium text-slate-500">{title}</div>
      <pre className="max-h-80 overflow-auto bg-slate-900 p-3 text-xs leading-relaxed text-slate-100">
        <code>{code}</code>
      </pre>
    </div>
  )
}
