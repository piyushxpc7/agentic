# Discovery round 9 — tenant-sized Postgres fixtures for agent worktrees

[U] Pitch: a customer-hosted CLI materializes a masked sample of one tenant, then provisions disposable databases from that sample for parallel coding agents. The economic buyer is a B2B SaaS platform lead who owns staging environments. More simultaneous worktrees can increase demand for isolated databases, but one reusable sanitized fixture can serve thousands of worktrees.

[V] Qovery describes the repeated copies and time involved in cloning databases for its own development teams. Its RepliByte docs advertise Postgres subsetting, fake-data substitution and local container restore. This is a named practitioner describing its own pain and building a substitute. [RepliByte docs](https://www.replibyte.com/docs/introduction/)

[V] Tonic Structural’s custom-priced Professional plan includes up to ten users, 10 TB of source data and unlimited generated databases. Tonic lists cross-table consistency, Postgres support and subsetting with referential integrity. Pricing depends on source data volume. [Tonic pricing](https://www.tonic.ai/pricing)

[V] Snaplet Seed’s repository redirects to Supabase Community. It documents generating a typed client from the database structure to seed production-like dummy data. Neosync documents SQL-defined subsetting and anonymization for local reproduction and CI. Its repo was archived in 2025. [Seed](https://github.com/supabase-community/seed) · [Neosync](https://github.com/nucleuscloud/neosync)

[V] Neon describes copy-on-write Postgres branches. Launch includes ten branches per project, with additional branches at $0.002 per branch-hour plus applicable compute and storage. Branch expiration is available. [Branch design](https://neon.com/docs/concepts/branch-your-backend) · [Pricing](https://neon.com/pricing)

[U] Competitor implication: masking and branching can be purchased or assembled independently. Once a team creates one safe parent, the host captures repeat branch usage. Worktree provisioning alone is thin. The hard layer is preserving domain constraints that foreign keys omit while removing PII in free text, JSON blobs and adversarially sparse tenants. Domain-specific review raises onboarding cost and liability.

[U] Thirty-day boundary: two engineers could support a single tenant key, declared foreign keys and allowlisted scalar fields. Execute on a customer-controlled sanitized source, fail closed on unsupported columns and cycles, validate counts and constraints, then restore into local Postgres containers. Never advertise automatic de-identification assurance. This MVP deliberately excludes the hardest commercially valuable cases.

[U] Demand test concept: reach platform leads of multi-tenant Postgres SaaS businesses whose engineering posts mention preview environments. Offer a $750/month assisted install against an approved source. A named user of an OSS substitute and an incumbent list of features establish neither a sale nor a founder-accessible account count. Access to production-derived data increases procurement friction even with a self-hosted CLI.

[U] Score by rubric: pain 6, WTP 3, tech differentiation 4, market 5, whitespace 2, timing 6, feasibility 5, moat 3, CAC 3, VC 3. Weighted total 41.5/100. At $750/month, $100M ARR requires 11,112 organizations. At $50k/year it requires 2,000, a segment Tonic targets directly. Neither scale is evidenced for the wedge. Reject.
