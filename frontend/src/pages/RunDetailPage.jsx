import { useEffect, useState, useCallback, useRef } from 'react'
import { useParams, Link } from 'react-router-dom'
import { getRun, getRunFiles, streamRun } from '../api/client'
import StatusBadge from '../components/StatusBadge'
import PipelineStages from '../components/PipelineStages'
import ClassifyPanel from '../components/ClassifyPanel'
import ConversionPanel from '../components/ConversionPanel'
import JudgePanel from '../components/JudgePanel'
import EtlPanel from '../components/EtlPanel'
import TrainingPanel from '../components/TrainingPanel'

const STAGE_ORDER = ['classify', 'convert', 'judge', 'etl', 'train']

export default function RunDetailPage() {
  const { runId } = useParams()
  const [run, setRun] = useState(null)
  const [files, setFiles] = useState(null)
  const [selectedStage, setSelectedStage] = useState('classify')
  const pollRef = useRef(null)

  const refreshFiles = useCallback(() => {
    getRunFiles(runId).then(setFiles).catch(() => {})
  }, [runId])

  useEffect(() => {
    getRun(runId).then(setRun)
    refreshFiles()
  }, [runId, refreshFiles])

  useEffect(() => {
    const stop = streamRun(
      runId,
      (data) => {
        setRun(data)
        refreshFiles()
      },
      () => refreshFiles(),
    )
    // fallback poll in case SSE drops silently
    pollRef.current = setInterval(() => {
      getRun(runId).then(setRun)
      refreshFiles()
    }, 4000)
    return () => {
      stop()
      clearInterval(pollRef.current)
    }
  }, [runId, refreshFiles])

  if (!run) {
    return <p className="text-slate-500">Loading run…</p>
  }

  return (
    <div className="space-y-6">
      <div>
        <Link to="/" className="text-xs font-medium text-teal-600 hover:underline">
          ← All runs
        </Link>
        <div className="mt-1 flex flex-wrap items-center gap-3">
          <h1 className="text-2xl font-semibold text-slate-900">{run.model_id}</h1>
          <StatusBadge status={run.status} />
        </div>
        <p className="mt-1 font-mono text-xs text-slate-400">{run.run_id}</p>
        <p className="text-xs text-slate-500">{run.repo_source}</p>
        {run.error && (
          <p className="mt-2 rounded-md border border-red-200 bg-red-50 px-3 py-2 text-sm text-red-700">
            {run.error}
          </p>
        )}
      </div>

      <PipelineStages
        stageStatus={run.stage_status}
        selected={selectedStage}
        onSelect={setSelectedStage}
      />

      <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
        <h2 className="mb-4 text-lg font-medium capitalize text-slate-900">
          {selectedStage} detail
        </h2>
        {selectedStage === 'classify' && (
          <ClassifyPanel classifications={files?.classifications} />
        )}
        {selectedStage === 'convert' && (
          <ConversionPanel conversions={files?.conversions} />
        )}
        {selectedStage === 'judge' && (
          <JudgePanel judgeScores={files?.judge_scores} />
        )}
        {selectedStage === 'etl' && <EtlPanel etlResult={files?.etl_result} />}
        {selectedStage === 'train' && (
          <TrainingPanel trainingResult={files?.training_result} />
        )}
      </div>
    </div>
  )
}
