const STYLES = {
  pending: 'bg-slate-100 text-slate-500 border border-slate-200',
  running: 'bg-blue-50 text-blue-700 border border-blue-200',
  retrying: 'bg-amber-50 text-amber-700 border border-amber-200',
  passed: 'bg-emerald-50 text-emerald-700 border border-emerald-200',
  failed: 'bg-red-50 text-red-700 border border-red-200',
  needs_review: 'bg-rose-50 text-rose-700 border border-rose-200',
}

const LABELS = {
  pending: 'Pending',
  running: 'Running',
  retrying: 'Retrying',
  passed: 'Passed',
  failed: 'Failed',
  needs_review: 'Needs Review',
}

export default function StatusBadge({ status, className = '' }) {
  const style = STYLES[status] || STYLES.pending
  const label = LABELS[status] || status
  return (
    <span className={`inline-flex items-center gap-1.5 rounded-full px-2.5 py-0.5 text-xs font-medium ${style} ${className}`}>
      {status === 'running' && (
        <span className="h-1.5 w-1.5 rounded-full bg-blue-500 animate-pulse" />
      )}
      {label}
    </span>
  )
}
