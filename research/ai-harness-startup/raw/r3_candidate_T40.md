# Candidate T40: trace-driven agent cost compiler (working name "Replayer")

**One-liner:** Point a CLI at your agent traces and get a *verified* plan that cuts your agent token bill (and, later, applies it safely), then reuse the same replay engine to gate every model upgrade.

**Customer:** AI-native companies and enterprise AI teams whose production agents are multi-step (tool-calling), spend >$2-5k/month on LLM tokens, and who mostly use ONE expensive frontier model for every step because nobody can prove a cheaper model won't break trajectories.

**Mechanism (combination of 2026 papers):**
1. Ingest traces from OTel GenAI spans / LangSmith / Langfuse / LiteLLM / OpenAI-Anthropic logs. Runs locally; only an aggregate report leaves.
2. Divergence-aware replay engine: re-run recorded sessions on candidate models, serving recorded tool responses where the candidate's calls match and flagging/simulating them where it diverges; outputs a replay-coverage number (H1; 2608.17719, 2609.28416, Chronicle 2609.20625, AgentAssay 2603.02601).
3. Step-level counterfactual routing with a prompt-cache switch-penalty cost model (H3; AgentRouter 2609.22951, Planner-as-Router 2609.32917, MTRouter 2604.23530, ShadowPrefill 2611.13176).
4. Crystallization: detect repeated sub-trajectories and compile them into deterministic code paths with contract monitors and LLM fallback (H4; 2607.07052, 2608.02680, 2605.14237, AgentLTL 2607.02599).
5. Downshift prompt recompilation using trace-derived tests (H2; TDAD 2603.08806).
**Output:** "Savings plan": route steps X,Y to model B, crystallize workflow Z; projected $/month; replay equivalence %, coverage %, risk list, regression items. Then optional runtime SDK/proxy applying the policy with canary + auto-rollback, and the same engine as an upgrade gate when a model is deprecated.
**Price hypothesis:** free analysis; $500-2,000/mo flat for continuous plan + gate, or % of verified savings.
**Why it might grow with model progress:** more models and price tiers (new frontier model every ~26 days in H2 2026), more agent volume, more steps per task.
**Known overlaps:** TensorZero, Not Diamond, Martian, OpenRouter auto-router, Portkey/LiteLLM, DSPy/GEPA, OpenPipe (CoreWeave), Raindrop Simulations, Braintrust/LangSmith replay, cloud-native routers, lab routers.
**Prior rejections to differentiate from:** agent FinOps dashboards/limits (T11, 48.5); migration replay alone (55, Raindrop).
