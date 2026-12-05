# R6 Red-team: Portal-Link (authenticated-portal access layer for vertical AI agents)
Date 2026-12-05. Evidence tags: [V]=verified w/ URL, [S]=secondary/search-snippet, [U]=unverified/assumption. Research depth: 6 web searches only; many claims remain [U].

## 1. Competitors / substitutes
- Kernel (YC S25) ships "Managed Auth": create connection per domain+profile, end user logs in via Kernel-hosted login page (or your own UI), session stored/encrypted, auto re-auth with stored credential, TOTP auto-handled if totp_secret supplied, health checks (1h/20min by plan). Public beta. Passkeys/hardware keys unsupported. [V] https://www.kernel.sh/docs/auth ; https://kernel.sh/docs/auth/hosted-ui ; https://kernel.sh/docs/auth/agent/faq
- Kernel pricing: managed auth "included on all paid plans with no per-connection fees"; billed per-second browser usage. [S, from search of official page] https://www.kernel.sh/docs/info/pricing. => The "per connected account" price point is already $0 marginal at the infra incumbent.
- Browserbase: Contexts (persist cookies/user data), Agent Identity via Web Bot Auth with Cloudflare; payer-portal-automation use-case page explicitly pitches eligibility checks, saved session state, MFA with human approval. Competitor (Anchor) claims re-auth is left to developer. [V] https://www.browserbase.com/use-case/payer-portal-automation ; https://docs.browserbase.com/features/contexts ; https://www.browserbase.com/identity . No per-account pricing found.
- Keet (YC S24): "Authentication for AI Agents" - connect customer accounts, act on their behalf. [V] https://www.ycombinator.com/companies/keet . Pricing/adapters: not found. Keet is the closest direct competitor (same thesis, 2+ years head start, YC-funded). Status (alive/pivoted) [U].
- Browser Use publishes on web-agent authentication (post exists) [S] https://browser-use.com/posts/web-agent-authentication ; Anchor Browser, Hyperbrowser, Steel, Skyvern: all sell browser infra + profiles/session persistence [S/U]; I did not verify pricing or consent-link features for each.
- Composio: auth/tool layer; pricing disputed (competitor Scalekit claims big overage hike; Composio page shows free/Pro proxy-call tiers). API-first not portal-first. [S] https://composio.dev/updated-pricing
- Reclaim Protocol (zkTLS, YC): proves what a site showed a user without exposing credentials; free 25 verifications/mo per aggregator, enterprise custom. [S] https://www.ycombinator.com/companies/reclaim-protocol . Read-only proofs, not actions.
- Plaid/Finicity/MX/Method/Particle/Metriport/Anon/Opal/1Password-Okta agent auth: NOT investigated in this pass [U]. Background knowledge: Plaid and aggregators moved from screen-scraping to bank-sanctioned APIs (JPM data-access fees, CFPB 1033) [U-from memory]; Metriport/Particle use HIE/TEFCA networks rather than portals [U].
- Substitutes in health: Stedi real-time eligibility API replaced portal checks at CombineHealth. [V] https://www.stedi.com/customers/combinehealth . Direct EDI 270/271 beats portal scraping wherever it exists.
- Verdict on whitespace: "adapters + consent link" is sold today by Kernel (consent link + auth, free with infra) and Keet (YC). Per-portal maintained adapters as a vertical product is NOT found as a standalone seller, but vertical agent startups often build these in-house (RCM/payer-status startups) [U].

## 2. Legal / custody
- Van Buren (2021) narrowed "exceeds authorized access": ToS violation alone isn't CFAA. "Without authorization" prong remains open; Ryanair litigation let claims proceed over logged-in portal sections. [S] https://www.proskauer.com/blog/supreme-court-ends-long-running-circuit-split-over-cfaa-exceeds-authorized-access-issue-adopting-a-narrow-interpretation-that-will-reverberate-in-scraping-disputes-and-litigation-over-departing-employees ; https://newmedialaw.proskauer.com/category/screen-scraping/page/2/
- Search returned nothing on Availity or payer portal ToS; whether payer/freight/insurance portals ban bots: [U] (commonly true in ToS; enforcement = account lockout, IP blocks, contractual claims, not CFAA). Payer portals also sit under HIPAA: a company handling credentials that unlock PHI likely becomes a business associate (BAA, security program) [U].
- Plaid/Method precedent: Plaid settled a class action over credential handling ($58M, 2021) and migrated to OAuth bank APIs [U-memory; verify]. Lesson: holding passwords is the liability; regulator/incumbent pressure pushes to sanctioned APIs.
- What 2 people can credibly do: user-held sessions (cookie/session in user's own browser/extension, or ephemeral browser, no password storage), customer-as-controller contract (agent startup is the agent of the end user; you are processor), BYO-credentials vault with customer's KMS, no PHI persistence. Still no SOC2/HIPAA attestations (Kernel gates SOC2/HIPAA to Enterprise [S]) => enterprise health buyers will balk at 2 offshore founders. Cost of SOC2 ~ $15-30k + months [U].

## 3. Vertical choice
Candidates ranked for a 2-person offshore team:
1. Freight carrier/broker portals (rate/status/POD, load boards, customs): many portals, no APIs, buyers are small AI-freight startups with low compliance bars, no PHI. Evidence of demand: [U] (no search done). Best feasibility.
2. Health payer eligibility/claims status: biggest pain and budget (clearinghouse/BPO), many YC startups, but EDI 270/271 API (Stedi etc.) displaces the portal for eligibility; claims status 276/277 too. Portals needed only for prior-auth/appeals/long-tail payers. HIPAA/BAA friction. Browserbase already markets this. Large incumbents. Hard.
3. Insurance carrier portals (agent/broker quoting, policy servicing): fragmented, MFA heavy, ToS hostile; Applied/Vertafore-style incumbents [U].
4. Gov/permit: slow sales, per-municipality, low WTP. 5. Utilities/supplier-retailer: weak WTP/small TAM [U].
Budget displaced: offshore BPO/VA data-entry (~$3-8/hr India/Philippines) [U], RPA seats, clearinghouse fees ($0.10-0.50/txn) [U]. Per-account WTP is capped by what a human VA costs per portal-task; a vertical agent paying $1-5/account/month is plausible, $20+ not [U].

## 4. Model erosion
Adapter maintenance (selectors/navigation) is being absorbed by computer-use models and self-healing frameworks (Skyvern, Browser Use, Stagehand) [S/U]. Value that persists: MFA/OTP/email/SMS ownership, session freshness, consent UX, bot-detection/IP reputation, legal posture, audit logs. But Kernel already bundles TOTP, hosted login, re-auth, health checks [V]. Persisting layer = commodity feature of browser infra, not a standalone company. SMS/email OTP relay, passkeys (unsupported by Kernel [V]) are the remaining gap; passkey adoption shrinks the relay market over time.

## 5. Absorption
Already happening: Kernel Managed Auth (public beta, free with plan) [V]; Browserbase Contexts+Identity+payer use-case page [V]. Anthropic/OpenAI ship computer-use/agent-mode with user-controlled logged-in browsers (user's own session) [U]. Probability major infra covers hosted-link auth for generic portals within 6-12 months: ~already true. Absorption risk: very high.

## 6. Unit economics
- Revenue: if priced $2-5/connected account/mo, $1,000 MRR = 200-500 accounts; a vertical startup with 50 end customers x 3-5 portals = 150-250 accounts => $500-1,250 MRR is plausible only with a design partner. [U]
- Costs: browser infra ~per-second (Kernel: 50 idle browsers ~$36-144/mo [S]), proxies, CAPTCHA, OTP SMS. Gross margin fine at low volume.
- Maintenance: each portal change = founder-hours; with 20-30 portals, assume 1-2 breakages/portal/quarter = ~40-60 incidents/yr, each 2-6 hrs => ~0.15 FTE; scales linearly with portals, not with accounts. Pricing per account misaligns cost (per portal) and revenue (per account) [U-analysis].
- Churn: customers churn when breakages >24h or when they absorb adapter in-house; pricing ceiling pushed to ~$0 by Kernel's no-per-connection stance [V/S].

## 7. 30-day MVP + first customer
- Week 1: pick freight (or one payer-status niche). Build hosted "Connect" page (iframe/redirect) that spins an ephemeral cloud browser (use Kernel/Browserbase as substrate, don't build infra), lets the end user log in, you capture session state, never persist password; TOTP via user-supplied secret or user-in-the-loop prompt.
- Week 2: 5 adapters for the portals the design partner uses (login check, status read, one action) on top of an LLM-driven navigator with cached deterministic scripts + health-check cron.
- Week 3: webhooks/API: POST /connections, GET /accounts/{id}/status, run(action); breakage alerting; audit log; customer SDK.
- Week 4: pilot with the design partner, sign DPA.
- Outreach: scrape YC directory/LinkedIn for vertical agent startups in freight/RCM (e.g., health "payer portal" agents, freight brokerage AI); cold-email founders with "I'll maintain the 5 portals you hate, $500/mo flat, 2-week trial"; post in YC/Founder Slack, X, r/freightbrokers; Upwork/Product Hunt not useful. Sell as maintained-adapter service (flat retainer) not per-account SaaS; realistically a services-with-software wedge. Probability first $500+/mo within 60 days: ~25-35% [U].

## 8. Scores (0-100 weighted)
Pain 15: 11 | WTP 15: 7 | TechDiff 10: 4 | Market 10: 5 | Whitespace 10: 3 | Timing 10: 5 | Feasibility 10: 6 | Moat 10: 2 | CAC 5: 2 | VC 5: 1.
Total ~46/100 (sum 11+7+4+5+3+5+6+2+2+1 = 46).

### 5 strongest kill reasons
1. Kernel Managed Auth already ships hosted end-user login, auto re-auth, TOTP, health checks, with no per-connection fee [V]; Browserbase pitches payer portals directly [V]. Your pricing unit is zero at the substrate.
2. Keet (YC S24) is the same thesis with funding and 2+ year head start [V]; whitespace is narrow.
3. Adapter maintenance is falling in value as computer-use models self-heal; the durable part (consent, MFA, custody) is the legally riskiest and hardest to monetize for 2 unaccredited offshore founders (HIPAA/BAA, SOC2, credential-liability) [S/U].
4. Direct APIs/EDI (Stedi etc.) eat the highest-budget vertical (payer eligibility) [V]; the remaining portal long-tail is small and ToS-hostile [U].
5. Per-account pricing mismatches cost (per portal) and caps near the cost of a $3-8/hr VA task [U]; $500-2000/mo needs 200-500 accounts from one tiny customer base.

### Recommendation
Do not build Portal-Link as a standalone product. If forced, only as a flat-fee maintained-adapter service for freight, on top of Kernel/Browserbase, as a lead-gen wedge. Switch to a runner-up: of the three (CI test selection for agent-PR floods, reversible-write layer, AI bill audit), I did not research them here [U]; my prior is reversible-write layer (agent action undo/approval, less absorbed by browser-infra vendors) or AI bill audit (fastest to a paying customer via remote outreach, no custody liability). Recommend validating those two before any build.
