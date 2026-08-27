const BASE = '/api'

async function json(res) {
  if (!res.ok) {
    let detail = res.statusText
    try {
      const body = await res.json()
      detail = body.detail || detail
    } catch {
      // ignore
    }
    throw new Error(detail)
  }
  return res.json()
}

export function listRuns() {
  return fetch(`${BASE}/runs`).then(json)
}

export function getRun(runId) {
  return fetch(`${BASE}/runs/${runId}`).then(json)
}

export function getRunFiles(runId) {
  return fetch(`${BASE}/runs/${runId}/files`).then(json)
}

export function startRun(modelId, repoUrl) {
  return fetch(`${BASE}/runs`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ model_id: modelId, repo_url: repoUrl || undefined }),
  }).then(json)
}

export function getReviewQueue() {
  return fetch(`${BASE}/review-queue`).then(json)
}

export function streamRun(runId, onUpdate, onDone) {
  const source = new EventSource(`${BASE}/runs/${runId}/stream`)
  source.onmessage = (event) => {
    const data = JSON.parse(event.data)
    onUpdate(data)
    if (['passed', 'failed', 'needs_review'].includes(data.status)) {
      source.close()
      onDone?.(data)
    }
  }
  source.onerror = () => {
    source.close()
  }
  return () => source.close()
}
