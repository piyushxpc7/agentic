# 15 Offpeak audit CLI: week-1 build spec

Purpose: measure the one unknown that decides Offpeak: the share of an agent team's spend that tolerates a delay, net of lost cache hits and ZDR-excluded traffic. Runs locally on the user's own logs. Nothing is uploaded. It doubles as the free inbound hook.

## Inputs (all local, read-only)
- Anthropic: Console usage/cost CSV export; JSONL transcripts from Claude Code (~/.claude/projects/**/*.jsonl) with per-message usage and timestamps.
- OpenAI: usage export CSV; response logs with usage fields.
- Generic: JSONL with {ts, model, input_tokens, output_tokens, cache_read, cache_write, tag?}.
- Optional proxy logs (LiteLLM, Helicone export, OpenRouter activity CSV).

## Classification of each request (heuristics, all [U] until validated)
1. Interactive: a human message arrived within N seconds before it, or streaming was used. Not shiftable.
2. Chained: output feeds a tool call whose result feeds the next request within seconds. Shiftable only at the chain boundary.
3. Background: no human in the last 10 min and no dependent request within the next 10 min (e.g. cron, CI, indexing, review bots, overnight runs). Shiftable.
4. Excluded: tagged ZDR/PII, or provider/model without batch support.

## Outputs
- Deferrable share of spend: A (strict, independent requests only) and B (chain-boundary shifts).
- Cache cost adjustment: spend that would lose cache reads if moved, using the 30-98% best-effort batch hit range as low/high bounds.
- Projected savings range = deferrable spend x 50% discount - cache loss. Never a single number.
- Report: markdown plus JSON, with a per-tag and per-day breakdown, and the exact assumptions printed at the top.

## Build plan (5 working days for two engineers)
D1 parsers for Claude Code JSONL, Anthropic CSV, OpenAI CSV. D2 classifier plus unit tests on synthetic traces. D3 cache-loss model and report. D4 dogfood on your own logs, fix errors. D5 publish as an open-source CLI with README and a worked example from public/synthetic data.

## Decision rule from your own and early users' reports (public inbound only)
- Median deferrable share B above 40%: build the proxy router.
- 15-40%: build only the scheduler for background-heavy teams, price as a flat fee.
- Under 15%: drop batch; keep the ledger and the CLI and change the lever.

## Honesty limits
Heuristics can misclassify; the CLI shows the assumptions. It measures eligibility, not realized savings. Provider terms (ZDR, batch limits) must be rechecked against current docs.
