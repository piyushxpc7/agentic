import StatusBadge from './StatusBadge'

const STAGES = [
  { key: 'classify', label: 'Classify' },
  { key: 'convert', label: 'Convert' },
  { key: 'judge', label: 'Judge' },
  { key: 'etl', label: 'ETL' },
  { key: 'train', label: 'Train' },
]

export default function PipelineStages({ stageStatus = {}, activeStage, onSelect, selected }) {
  return (
    <div className="flex items-center gap-2 overflow-x-auto py-1">
      {STAGES.map((stage, i) => {
        const status = stageStatus[stage.key] || 'pending'
        const isSelected = selected === stage.key
        return (
          <div key={stage.key} className="flex items-center gap-2 shrink-0">
            <button
              onClick={() => onSelect?.(stage.key)}
              className={`flex flex-col items-center gap-2 rounded-xl border px-5 py-4 min-w-[120px] transition
                ${isSelected
                  ? 'border-teal-300 bg-teal-50 shadow-sm'
                  : 'border-slate-200 bg-white hover:border-slate-300 hover:bg-slate-50'}`}
            >
              <span className={`text-sm font-semibold ${isSelected ? 'text-teal-700' : 'text-slate-800'}`}>
                {stage.label}
              </span>
              <StatusBadge status={status} />
            </button>
            {i < STAGES.length - 1 && (
              <div className="h-px w-8 shrink-0 bg-slate-200" />
            )}
          </div>
        )
      })}
    </div>
  )
}
