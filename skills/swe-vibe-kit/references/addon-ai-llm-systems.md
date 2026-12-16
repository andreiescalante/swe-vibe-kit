# Optional Add-On: AI, LLM, RAG & Agentic Systems

Load this guide **only** when LLMs, RAG, embeddings, or autonomous/tool-using agents are in scope. It augments Phases 2–5 (`02-system-and-data-architecture.md`, `03-domain-logic-and-math.md`, `04-security-privacy-and-compliance.md`, `06-qa-and-testing-strategy.md`, `08-operations-maintenance-and-evolution.md`) without creating a separate mandatory spec file.

---

## 1. LLM Architecture, Prompting & Streaming UX (Phase 1 / 2)

- **Prompt & Context Versioning**: Store system prompts, tool schemas, and model IDs in versioned templates (`prompt_version`)—never scatter raw prompt strings across handlers.
- **Structured Outputs & Fallback**: Define strict schemas (JSON Schema / Zod / Pydantic) with bounded validation retries, deterministic fallback heuristics, and clear error states when the model fails or times out.
- **Streaming UX & Latency SLOs**: Track **TTFT** (Time to First Token, e.g., p95 <= 1.2 s) separately from total completion time; support cancellation/abort and partial-stream recovery.
- **Model Routing & Resilience**: Pin model snapshots/aliases, configure circuit breakers and fallback providers/models for rate limits (`429`) or provider outages.

## 2. RAG & Knowledge Pipelines (Phase 2)

*(Mark `N/A — no retrieval/RAG` if purely conversational or structured generation.)*

- **Ingestion & Chunking**: Specify document parsers, chunk size/overlap, metadata fields (`source_id`, `tenant_id`, `updated_at`), and deduplication on re-ingest.
- **Embedding Pinning & Re-Index Plan**: Record embedding model + vector dimensions; changing embedding models requires a blue-green or shadow re-index migration plan.
- **Hybrid Retrieval & Grounding**: Combine vector + lexical/BM25 search with reranking where needed; require inline source citations and explicit "I don't know / insufficient evidence" abstention thresholds.
- **Permission-Aware Retrieval (Critical)**: Filter vector/search queries by `tenant_id` and user ACLs **before** passing retrieved chunks to the LLM context—never rely on prompt instructions to hide unauthorized chunks.

## 3. AI Security & Privacy — OWASP Top 10 for LLM Apps (Phase 3)

- **Prompt Injection Defense**: Separate trusted system instructions from untrusted user input and retrieved documents (delimiters/roles); treat LLM output as untrusted data (HTML-escape/CSP in UI, parameterized SQL, strict schema checks).
- **Least-Privilege Tool Execution**: Scope agent tools to the calling user's permissions (BOLA/IDOR still applies); require explicit human confirmation before destructive, financial, or external-messaging tool calls.
- **PII & Data Governance**: Redact or tokenize sensitive PII before calling external LLM APIs; verify vendor **Zero-Data-Retention (ZDR)** / non-training contractual terms before sending Confidential or Restricted data.
- **Abuse & Content Safety**: Add input size caps, moderation/safety classifiers where user-generated content is processed, and audit logs recording `prompt_version`, `model`, `tool_calls`, and `user_id` (redacting secrets/PII).
- **EU AI Act Transparency Duties** *(applicable since Aug 2, 2026; verify scope with counsel)*: Explicitly disclose direct AI interaction where not obvious, mark/watermark synthetic media outputs, and ensure disclosure notices meet accessibility standards.

## 4. LLM Evals & Regression Gates (Phase 4)

- **Golden Eval Dataset**: Maintain versioned test cases covering happy paths, edge inputs, multi-turn context, **adversarial prompt-injection attempts**, and **abstention/refusal** cases.
- **Graders & Metrics**: Combine deterministic assertions (JSON schema validity, regex/citations, tool-call arguments, latency/cost bounds) with rubric-based LLM-as-judge or human review for semantic quality.
- **CI Regression Gate**: Run evals automatically on prompt, retrieval, or model changes; fail CI if accuracy, groundedness, or safety drops below defined thresholds.
- **Online Feedback Loop**: Capture thumbs-up/down, edits, and escalations to feed new regression cases into the golden dataset.

## 5. AI FinOps & Cost Guardrails (Phase 0 / 5)

- **Telemetry**: Log input/output/cached tokens, latency, and estimated cost per request, feature, and `tenant_id`.
- **Cost Controls**: Use prompt caching and semantic/response caching where safe; route simple classification/extraction tasks to smaller/cheaper models.
- **Circuit Breakers**: Enforce hard per-request `max_tokens`, per-agent `max_steps` / tool-call budgets, and per-tenant daily/monthly spend caps with graceful degradation.

---

## 6. Tier Tailoring & Exit Checklist

- **Tier 1**: Versioned prompts, structured schema checks, PII/ZDR check, token/step caps, and a small (10–20 case) smoke eval script.
- **Tier 2**: Full streaming TTFT SLOs, ACL-filtered RAG (if used), prompt-injection + tool-approval rules, CI golden eval gate, per-tenant cost tracking.
- **Tier 3**: Red-team adversarial suite, shadow/canary model rollouts, strict ZDR/VPC-hosted models, automated hallucination/drift alerting.

**Add-On Checklist:**
- [ ] Prompts, models, and embedding versions are pinned and upgradable without silent regressions.
- [ ] Tool calls and RAG retrieval enforce user/tenant ACLs before execution or generation.
- [ ] Per-request token/step caps and vendor ZDR/PII rules are defined.
- [ ] Golden eval suite covers accuracy, citations/refusal, and prompt injection with CI thresholds.
