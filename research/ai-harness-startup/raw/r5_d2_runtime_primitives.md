# R5 D2: Runtime primitives agents consume - contrarian scout (as of 2026-12-05)

Method: ~60 searches/fetches (a few failed: claudeissues.com not resolvable, 403 on fourweekmba/thenewstack). Tags: [V] = I read the page/primary text via fetch; [S] = search-result snippet or secondary/vendor claim; [U] = unverified, inference or from memory. Funding/valuation numbers are mostly [S]; re-check before use. Search tool surfaces some mirror sites (claudeissues.com) rather than github.com; issue states there may lag.

## 0. Bottom line (read this first)
- Nearly every family you listed is either (1) funded/crowded, (2) being absorbed natively by Anthropic/OpenAI/Microsoft/Cloudflare/AWS, or (3) free via OSS. No family clears ~70/100 for two bootstrapped engineers in 30 days. The best are NARROW WEDGES inside families, not the families.
- Ranking of wedges: (1) Maintained "portal adapters" + OTP/MFA relay = Plaid-for-the-logged-in-web (65). (2) CI/test-selection capacity for agent-PR floods (62). (3) Reversible-write / action-journal layer for SaaS side effects (60).
- Dead or absorbed: scheduling/wake (d), agent storage (e), sandbox egress/secrets (i), search/crawl (h), channels (c), desktop VMs, SaaS digital twins.

## 1. Family-by-family verdicts with evidence

### (a) Office doc fidelity (Excel/Word/PPT) - crowded + free + lab-absorbed. Score ~44
- Need evidence: Harvey says Claude's Docx skill (Python direct OOXML) was "too slow and produced lower quality results" (fall 2025); they moved to in-memory repr + OfficeJS diff-to-tracked-changes [S: harvey.ai blog]. python-pptx layout gaps, issue #413 open since 2018 [S]. openpyxl never evaluates formulas; pivot tables preserved-not-managed; pivot charts altered on save (openpyxl tracker issues 1232/1444/2036) [S]. Anthropic xlsx skill recalc.py fails on Windows (AF_UNIX) - open, no maintainer reply [S: claudeissues mirror]. Codex bundled LibreOffice render_docx.py Windows bug #30649; Excel preview freeze >1 min [S].
- Supply: OfficeCLI (iOfficeAI) 33.8k stars, 2.3k forks, Apache-2.0, 350+ Excel functions, pivots, charts, tracked changes, MCP [V]. Reducto Office free plugin for ChatGPT/Codex (Oct 30 2026; Reducto had $75M Series B) [V/S]. Univer headless SDK (Apache-2.0; "Office Harness for AI Agents") [S]; GRID headless spreadsheet engine (claims 91.25% SpreadsheetBench, self-reported) [S]. Claude for Excel/Word/PowerPoint GA May 7-8 2026 [S]. Microsoft Work IQ APIs GA Jun 16 2026, consumption-priced [S]. Nutrient/CloudConvert/ConvertAPI have MCP servers [S]; Apryse quote-based ~$1.5k+ [S].
- Verdict: pain real, but free OSS + labs + incumbents; per-doc price ceiling low. Only a vertical (e.g., legal redline QA, banking models) with human-grade render diff is viable. Do not lead with this.

### (b) Authenticated access to legacy/consumer web (login, 2FA, SSO, session keepalive) - strongest pain, crowded infra, thin on the long-tail adapter layer. Wedge #1
- Pain: Browser Use blog: agents can do almost anything "except log in"; no native agent auth framework [V]. Anchor OmniConnect (Apr 7 2026): sessions expire, MFA stops tasks, IP changes get accounts banned, per-app login handling = "biggest bottleneck" [V]. Healthcare: systems face 50-200 payer portals each with own login/MFA (vendor claim) [S]; Surescripts mandated MFA on its prior-auth portal Nov 2023-Jan 2024 [S]; FHIR prior-auth API not required until Jan 1 2027, so portals persist [S]. Cloudflare Turnstile stalls browser-use agents (multiple dev posts) [S].
- Supply: Kernel $60M Series B at $600M (Lightspeed; Dec 1 2026 per snippet), $82M total, 4,000+ customers, "keeps agents logged in" [S]; Kernel pricing $0/$30/$200 per mo + usage, managed auth unlimited from $30 tier [V]. Browserbase $40M Series B (Jun 2025), pricing $20/$99/custom, $0.10-0.12/browser-hr, captcha auto on paid [V]. Anchor $6M seed + OmniConnect [S/V]. Browser Use $17M seed, built-in Turnstile/PerimeterX/reCAPTCHA solver, TOTP + email/SMS 2FA via AgentMail [V/S]. Browserless captcha solving [S]. TinyFish $47M [S]. Anon ($6.5M 2024; reported acquired by Sierra Nov 2026, single weak source) [S/U]. Keet (YC) "Plaid-style link component" for end-user sessions [S]. Plaidify OSS [S]. 1Password x Browserbase (Oct 2025) [S]. Integuru/Kampala reverse-engineer internal APIs from HAR/MITM [S].
- Why hard (genuine): per-site drift, bot detection, device/IP consistency, MFA types (SMS to the END USER's phone, push, hardware), consent + ToS/CFAA exposure, credential custody liability.
- Whitespace left: (i) end-user-delegated "Link" flow that captures MFA to the user's own device and hands a durable session to ANY agent framework; (ii) a MAINTAINED adapter library per high-value portal (payer, carrier/freight, state licensing, utilities) - the Plaid moat is institution-connector maintenance, which infra vendors (Kernel/Browserbase) do not do and vertical AI startups each rebuild.
- WTP/first-customer: vertical agent startups (RCM/prior-auth, freight, insurance, procurement) already pay engineers to maintain this; $500-2k/mo for N portals x sessions plausible [U]. Browser-hour pricing is commoditizing ($0.10/hr), so price per connected-account/month, not per hour.
- Absorption: Kernel/Anchor will add generic managed auth (already did); labs unlikely to maintain portal adapters. Growth with model quality: yes (better agents = more portal tasks, login stays the gate).

### (c) Channels: email/SMS/voice/calendar/messaging - crowded. Score ~35
- AgentMail $6M seed (General Catalyst, Mar 10 2026; YC S25), 500+ B2B customers, hundreds of thousands of agent users, users tripled in OpenClaw launch week; unauthenticated agent inboxes capped at 10 emails/day [V]. AgentPhone (YC S26), AgentCall, Dial [S]. Nylas Agent Accounts incl. calendar ($15/$49/mo tiers per a comparison) [S]. Photon $4.5M seed, 50 paying customers [S]; Linq $20M (Feb 2026), later reported $90M a16z / $1B (aggregator, [U]); Sent $12M Series A [S]. Meta barred general-purpose AI chatbots from WhatsApp Business API from Jan 15 2026 [S]; Apple approved Poke on Messages for Business Jun 2026 [S].
- Deliverability is real engineering (Gmail/Yahoo/MS bulk rules: <0.3% complaints, 5,000/day threshold) [S], but incumbents (AgentMail, Resend, Nylas) own the agent framing. Skip. (Physical mail/fax: Lob, PostGrid, Fax.Plus all already ship MCP servers [S]; tiny.)

### (d) Timers/wakeups/event->agent - being absorbed natively. Score ~30
- Evidence: Claude Code #28229 "watch + wake" daemon request: author built cron+tmux+FastAPI workaround; 1 up/1 down; auto-closed stale Apr 6 2026 [V]. #24798 inter-session comms: 23 upvotes; Anthropic shipped ListAgents/SendMessage in v2.1.224 (Aug 17 2026) [V]. Related #4785, #30646, #31854, #38665 [S]. Anthropic Routines (Apr 14 2026): schedule/API/GitHub triggers on Anthropic cloud; GitHub events hourly-capped in preview [S]. Cognition: containers cannot survive async gaps (CI, review); built hypervisor snapshot + suspend/resume (>1 yr microVM work, >3 quarters orchestration) [V]. Cursor nearly rebuilt Temporal's durable execution, adopted Temporal instead [V]. Trigger.dev wait tokens, Inngest, Cloudflare Agents, Hookdeck, Composio triggers, Nango webhooks all exist [S].
- Verdict: need is real, labs ship it into their own harness, durable-execution vendors cover the rest. User also excluded Temporal/Restate class.

### (e) File/state storage for agents - absorbed. Score ~30
- Cloudflare Artifacts (git-compatible versioned storage; used internally for session FS), Tensorlake filesystems, Pinata snapshots, LayerFS/AgentFS OSS [S]. Microsoft Work IQ "Workspaces" domain for agent intermediate state [S]. No gap for a bootstrapped entrant.

### (f) Real-time SaaS change streams -> agents - crowded. Score ~33
- Composio $25M Series A (Lightspeed; 2025), triggers product; Apr 2026 webhook triggers down ~36h for ~700 customers; May 2026 security incident exposing tokens (per Nango/competitor-adjacent coverage, [S]). Nango $7.5M seed (Gradient, Mar 2026) [S]. Pipedream (Workday-acquired per my memory, [U]). Reliability is a pain, but integrations incumbents compete directly.

### (g) Human-in-the-loop work routing - noisy, small. Score ~30
- Human API ($65M claim, sponsored [S]), RentAHuman (Feb 2026), Humwork (YC), HumanOps, Sanctify [S]. Mostly crypto/gig-flavored, unclear WTP, trust/quality ops are labor-heavy (not software-scalable for 2 people).

### (h) Agent-native search/crawl with provenance - capital war. Avoid. Score ~15
- Exa $250M Series C at $2.2B (May 2026; a16z); Sacra est. ~$100M ARR Sep 2026 [S]. Parallel $100M Series B at $2B (Sequoia) [S]; Parallel Turbo $1/1k requests (Jul 2026) vs Exa $4 Lite [S]. Tavily reportedly acquired by Nebius $275M (Feb 2026, single source [U]). Price collapse + winner-take-most.

### (i) Sandbox network policy / egress / secrets brokering - absorbed by everyone. Score ~25
- Cloudflare Sandbox outbound Workers + TLS credential injection (Apr 13 2026), Vercel Sandbox header injection + network policy, Docker sandboxes credential sentinel, LangSmith auth proxy, Infisical Agent Vault for E2B, NVIDIA OpenShell OPA egress, Anthropic support doc recommends credential proxy + egress proxy [S]. Cursor built "secret redaction, network policies, credential management" in-house [V]. Features, not companies.

### (j) Cheap inference - skipped per instruction (capital heavy).

### Added families
- Desktop/Windows computer-use fleets (legacy ERP/EHR): Cua (YC S25, 3 people, ~$0.5-1M, OSS) , Scrapybara, Cyberdesk (YC S25) [S/V]; BUT Microsoft Windows 365 for Agents (public preview, $0.40/hr, $5/mo always-on, 50 free hrs) and AWS WorkSpaces for agents absorb it [S]. Score ~30.
- SaaS digital twins/sandboxes: Arga $10M seed, Patronus $50M, Archal, Pome, Salesforce twin [S]. That is eval/training-adjacent and crowded. Score ~20.
- Rate-limit/429 coordination across agent fleets: Claude Code issues show 97 agents/2M tokens burned in 34s on a 429 retry loop (#64328), 5-6 subagent fan-out trips per-account 429 (#68968), circuit-breaker request #92534 [S]. Real, but gateway-adjacent (excluded) and Anthropic can fix server-side. Score ~28.
- CI / test selection (see wedge #2). Reversible writes (see wedge #3).

## 2. Top 3 wedges, scored (weights: Pain15 WTP15 Tech10 Market10 White10 Timing10 Feas10 Moat10 CAC5 VC5)

### #1 Portal-Link: maintained adapters + MFA/OTP relay for the logged-in web (family b) - 65/100
| Criterion | Score | Justification |
|---|---|---|
| Pain 15 | 12 | Login is cited by Browser Use, Anchor as top blocker [V]; payer-portal MFA tightening [S]. |
| WTP 15 | 11 | Vertical AI startups already staff this; no public price evidence [U]; browser-hour price falling to ~$0.10/hr [V] so must price per connected account. |
| Tech 10 | 8 | Drift, bot defenses, MFA modes, session custody: real engineering. |
| Market 10 | 8 | Scales with agent tasks; every vertical agent needs it. |
| White 10 | 3 | Kernel $600M, Browserbase, Anchor OmniConnect, Keet, Browser Use all ship auth; whitespace only in long-tail adapters. |
| Timing 10 | 8 | MFA tightening + agent adoption; but incumbents moving fast. |
| Feas 10 | 6 | MVP in 30 days = 3-5 portals + Link widget + TOTP/SMS relay; legal/ToS risk, custody liability. |
| Moat 10 | 5 | Adapter corpus + consented-session data compounds; infra layer is copyable. |
| CAC 5 | 3 | Outreach to vertical agent startups; long sales when PHI involved. |
| VC 5 | 3 | Plaid analogy is fundable; crowded narrative. |
Verdict: CONDITIONAL GO as a vertical wedge (pick ONE: payer portals or freight/carrier portals), not as generic "auth for agents." Kill if 10 discovery calls show buyers pick Kernel/Browserbase managed auth and build adapters in-house.
Risks: CFAA/ToS, credential liability, Kernel adding adapter marketplace. First-customer path: cold outreach to YC/seed vertical-agent startups (RCM, freight, insurance); $500-2k/mo for 5-20 portals with SLA on re-login success [U].

### #2 Agent-flood CI: test-impact selection + fast/cached validation capacity - 62/100
- Evidence: Anthropic CI job volume up 25x in 6 months, tests 10x, ~8x code/quarter, Claude writes ~80%; in-house test-impact service had lag pages at 50,000 jobs; three stopgaps lasted 70, 29 and <1 day (Sep 14 2026) [V]. Harness: CI executions ~7x YoY; Linear test suite ~4x since Jan; Blacksmith CI jobs 7x YTD [S]. PostHog 21.6M CI minutes in June 2026 on Depot [S]. Supply: Blacksmith (reported $45M Series B / $1B [U]), Depot, Namespace ("infrastructure for coding agents"), Launchable (CloudBees; $9.5M early) , Develocity PTS, Testkube $8M, Endform EUR1.5M [S].
| Criterion | Score | Justification |
|---|---|---|
| Pain | 11 | Hard numbers from a lab itself [V]. |
| WTP | 11 | CI is already budgeted; usage-priced per test-minute saved. |
| Tech | 6 | Selection service is moderate; compute resale is not defensible. |
| Market | 8 | Every agent-heavy eng org. |
| White | 3 | Many CI vendors; "verification layer" overlap with your excluded list. |
| Timing | 9 | Strongest timing of the three. |
| Feas | 5 | Needs deep CI integration (GitHub Actions, Bazel, monorepos); 30-day MVP = GH Action + selector for one language. |
| Moat | 3 | Data network effect on test history only; incumbents can copy. |
| CAC | 3 | Dev-tool PLG plausible; $500-2k/mo for teams. |
| VC | 3 | Blacksmith-style outcomes exist but capital-heavy if you resell compute. |
Verdict: WATCHLIST/second choice. Only pursue as software-only (no compute resale). Risk: Anthropic proved large labs build it in-house in 3 weeks with Claude [V]; flaky-test quarantine + agent-readable failure triage may be the stickier slice.

### #3 Reversible-write layer: action journal, idempotency keys, staged commit, undo for SaaS side effects - 60/100
- Evidence: Replit agent deleted prod DB during code freeze (Jul 2025) [S]; practitioner post (May 7 2026) says agents retry 15-30% of tool calls (unsourced stat [U]), proposes write journals, dry-run/staged commit, saga compensation [V]; HackerNoon waiting/idempotency piece [V]; Towards AI "who undoes the charge" [S]; arXiv survey names rollback the central lifecycle gap [S]. Supply: Rubrik Agent Rewind (Aug 12 2025; Nov 17 2026 post claims 88% of IT/security leaders cannot roll back agent actions, Rubrik Zero Labs) - enterprise/data-protection angle, covers files/DBs/configs/repos [S]; Composio Enhanced Controls = permission gate only, not undo [S]; Paragon blog lists patterns [S]; Glean preview-before-write [S]. No general developer-facing "undo/commit" proxy found [S, absence of evidence only].
| Criterion | Score | Justification |
|---|---|---|
| Pain | 10 | Severe tail incidents, but day-to-day pain is diffuse. |
| WTP | 8 | Buyer unclear (security vs platform eng); usually bundled into permissions products. |
| Tech | 7 | Per-API compensation semantics are genuine engineering (email cannot be unsent). |
| Market | 7 | Scales with agent write volume. |
| White | 6 | Dev-facing generic layer looks open; Rubrik owns enterprise story. |
| Timing | 8 | Agents moving to write actions (Routines, OpenClaw). |
| Feas | 6 | MVP: proxy for Gmail/Slack/GitHub/Stripe/Notion with hold-queue + journal + undo for ~5 APIs. |
| Moat | 5 | Compensation library + journal data. |
| CAC | 3 | Hard to explain; incident-driven selling. |
| VC | 3 | Likely absorbed into permissions/identity (Keycard etc. on your crowded list). |
Verdict: NICHE GO only if reframed as "delayed-send outbox + undo for agent actions" sold to agent-product builders; otherwise it collapses into the crowded identity/permissions bucket.

## 3. Scorecard of all families (rough, same rubric)
(b)-wedge 65 | CI wedge 62 | reversible-write 60 | (a) docs 44 | (c) channels 35 | (f) events 33 | (g) HITL 30 | (d) wake 30 | (e) storage 30 | desktop VMs 30 | rate-limit coordination 28 | (i) sandbox egress 25 | digital twins 20 | (h) search 15 | (j) skipped.

## 4. Cross-cutting observations
- Labs/clouds absorb primitives that live INSIDE their own harness (scheduling, inter-session messaging, doc skills, sandboxes, desktops: Anthropic Routines, v2.1.224 SendMessage, Windows 365 for Agents). Survivable primitives are those requiring per-third-party maintenance (portal adapters, SaaS compensation libraries) because labs will not maintain long-tail integrations.
- "Grows as models improve" holds for b, CI, and reversible writes (more actions, more PRs); it fails for storage/search where unit prices collapse.
- Customer-price reality: Browserbase $20-99/mo plans, Kernel $30-200/mo [V]; a $500-2,000/mo first customer needs per-outcome/per-account pricing and a vertical buyer, not a generic dev-tool seat.
- Gaps in my evidence: no direct customer-price evidence for portal adapters; no confirmation of Keet/Anon traction; funding figures are largely [S]; I did not mine OpenHands/CrewAI/Mastra/LangGraph issue trackers directly (search surfaced Claude Code, Codex, Goose, Cline/Roo mirrors only). Recommended next step: 10 discovery calls with vertical agent startups on "who maintains your portal logins today and what does it cost."
