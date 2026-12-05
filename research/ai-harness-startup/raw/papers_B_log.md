# papers_B collection log

Source: arXiv API via export.arxiv.org (all 26xx IDs; 25xx filtered automatically). WebSearch/HF/OpenReview/Semantic Scholar not used (arXiv API sufficed). Abstracts only were screened; authors' institutions, licenses, limitations not collected (marked unknown). venue_status set to preprint by default (venue acceptance not verified).

## Queries (31)
1. (WebFetch) arXiv API: all:agent AND all:verification sorted by submittedDate
2. abs:"formal verification" AND abs:"LLM agents"
3. abs:"runtime verification" AND abs:agents
4. abs:"runtime monitor" AND abs:"LLM agent"
5. abs:"reward hacking" AND abs:agents
6. abs:"LLM-as-a-judge" AND abs:reliability
7. abs:"multi-agent" AND abs:"failure taxonomy"
8. abs:"process reward model" AND abs:agent
9. abs:"verifier-guided" AND abs:search
10. abs:"agent observability"
11. abs:"computer-use agents" AND abs:benchmark
12. abs:"specification" AND abs:"agent actions" AND abs:verification
13. abs:"deterministic" AND abs:"probabilistic" AND abs:LLM AND abs:validation
14. abs:"long-horizon" AND abs:agents AND abs:benchmark
15. abs:enterprise AND abs:agents AND abs:benchmark
16. abs:"coding agents" AND abs:benchmark AND abs:evaluation
17. abs:"evaluation gaming" OR abs:"specification gaming"
18. abs:"test-time scaling" AND abs:agents AND abs:verifier
19. abs:"agent tracing" OR abs:"trajectory analysis" AND abs:agents
20. abs:"policy enforcement" AND abs:"LLM agents"
21. abs:"temporal logic" AND abs:"LLM agents"
22. abs:guardrails AND abs:"agent" AND abs:"runtime"
23. abs:"tool-use" AND abs:"contract" AND abs:agents
24. abs:"agentic reward model"
25. abs:"judge" AND abs:"agent trajectories"
26. abs:"multi-agent systems" AND abs:"why do" AND abs:fail
27. abs:"verifiable rewards" AND abs:agents AND abs:benchmark
28. abs:"SWE-bench" AND abs:"test" AND abs:"flawed" OR abs:"contamination"
29. abs:"agent reliability" AND abs:"consistency"
30. abs:"formal specification" AND abs:"LLM" AND abs:agent AND abs:safety
31. abs:"proof" AND abs:"agent" AND abs:"Lean" AND abs:verification

## Counts
- Discovered (unique 26xx arXiv entries returned): 614 (+39 from first WebFetch listing, Dec 2026, not screened)
- 25xx IDs excluded automatically by filter
- Screened by title: 614
- Excluded: ~556 (off-topic: theorem proving, domain-specific agents, embodied/robotics, security-only prompt injection, generic RL, memory, etc.)
- Included: 58

## Top 8 commercially important
- **2602.11136 FormalJudge**: Replaces probabilistic LLM-as-judge oversight with formal verification of translated requirements. Every enterprise deploying agents in regulated domains needs guarantees a judge cannot give. Natural basis for a verification-as-a-service product.
- **2603.20356 Agentproof**: Statically verifies workflow graphs across LangGraph, CrewAI, AutoGen and Google ADK. Fits directly into CI pipelines before deployment. Cross-framework coverage makes it a vendor-neutral linter product.
- **2603.08806 TDAD**: Treats agent prompts as compiled artifacts driven by behavioral specs and tests. Addresses silent regressions that block production adoption. Maps onto a test-driven agent dev platform.
- **2607.02599 AgentLTL**: Gives deterministic judge-free compliance scores from temporal-logic specs, reusable for harnessing, evaluation and reward. One spec serving three uses is cost-efficient. Strong for compliance-heavy sectors.
- **2609.18128 Symbolic Temporal Supervision Using Contracts**: Checks trajectory-level contracts before irreversible tool calls and in post-hoc audit. Pre-action blocking is the product wedge. Complements existing guardrails.
- **2611.23074 Runtime Verification of Multiple NL Criteria**: Parallel verifier scoring hundreds of governance criteria per output with ternary verdicts. Efficient enough for inline use. Direct basis for governance gateways.
- **2605.12673 BenchJack**: Automated auditing of agent benchmarks for reward-hacking flaws with a checklist. Benchmark scores drive purchasing and investment, so integrity matters. Fits eval-assurance services.
- **2609.34017 Maat**: Deterministic contract validation of agent-to-agent handoffs, avoiding probabilistic judges. Stops error propagation in multi-agent pipelines. Easy to embed as middleware.
