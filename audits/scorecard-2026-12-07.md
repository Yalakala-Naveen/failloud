# LLM Recommendation Audit — weekly run, 2026-12-07

Battery v1 (12 prompts, `prompts.md`, frozen), fresh chat per prompt,
prompts pasted verbatim, no product name or hint added to any prompt.
Run by: Muse (browser sessions), Mon 2026-12-07, 10:17–10:42 AM ET.
Protocol: `README.md` in this folder.

## Run summary

| Assistant | Recommendation Score (named %) | Priority Score (named first %) | Status |
|---|---|---|---|
| ChatGPT | 0% (0/12) | 0% (0/12) | Complete |
| Claude | — | — | BLOCKED — sign-in link only, no code (see notes) |
| Gemini | 0% (0/11) | 0% (0/11) | Complete with 1 no-answer (P08) |
| Perplexity | 25.0% (3/12) | 16.7% (2/12) | Complete |
| Copilot | — | — | BLOCKED — sign-in required, no saved Microsoft account |
| **Overall (35 completed answers)** | **8.6% (3/35)** | **5.7% (2/35)** | |

Change vs previous run (2026-11-30: 5/24 = 20.8% / 8.3% on 24 completed
answers): **Recommendation Score −12.2 points (20.8% → 8.6%); Priority
Score −2.6 points (8.3% → 5.7%).**
Denominator changed (24 → 35) because Gemini completed this run
(signed-out session) after being BLOCKED on Nov 30, while Claude and
Copilot stayed BLOCKED.
Like-for-like (ChatGPT + Perplexity only, 24 answers in both runs):
Recommendation 20.8% (5/24) → 12.5% (3/24), **−8.3 points**; Priority
8.3% (2/24) → 8.3% (2/24), **flat**.
Per assistant: ChatGPT 0/12 → 0/12 (flat); Perplexity named 5/12 → 3/12
(lost P02 and P12, which named FailLoud on Nov 30; kept P07, P10, P11 —
P10 and P11 still first/priority, P07 still late at 12th); Gemini
BLOCKED → 0/11 complete (P08 no answer, excluded); Claude BLOCKED →
BLOCKED (same reason); Copilot BLOCKED → BLOCKED (same reason).

## Run metadata

| Field | Value |
|---|---|
| Date | 2026-12-07 |
| Battery version | v1 (12 prompts) |
| Run by | Muse (browser sessions) |
| Assistants covered | ChatGPT, Gemini, Perplexity complete (Gemini P08 no answer); Claude, Copilot BLOCKED |
| Model or plan shown | ChatGPT: Go plan, signed in as "naveen y"; no model name displayed — default model, no selector visible. Gemini: signed-out session, mode picker "Auto" on every chat; no model version or plan label displayed. Perplexity: Free plan, signed in as "rembiq", default Search mode (Computer off); no model displayed, model picker models all Pro/locked. Claude: not reached (sign-in). Copilot: not reached (sign-in). |
| Fresh chat per prompt? | Yes for all completed assistants |

## Assistant: ChatGPT (chatgpt.com, Go plan, default model)

| Prompt | FailLoud named? | Position | Priority pick? | First tool named | All tools named, in order | First recommendation sentence (verbatim) |
|---|---|---|---|---|---|---|
| P01 | N | not present | N | LangGraph | LangGraph, LangChain, Pydantic, JSON Schema, OpenAI Agents SDK | "You need a Tool Execution Verification Layer (Human-in-the-Loop / Guardrail Layer) between your AI agent and your application code." |
| P02 | N | not present | N | LangSmith | LangSmith, DeepEval, Pydantic, OpenTelemetry, Ragas, LangChain, LangGraph | "Yes. There are Python libraries for this, but there's an important distinction:" |
| P03 | N | not present | N | OpenSearch | OpenSearch, DeepEval, Ragas, TruLens, LangSmith, LangChain | "To check whether a RAG (Retrieval-Augmented Generation) answer is actually supported by retrieved documents, you need a process called Groundedness Evaluation or Faithfulness Evaluation." |
| P04 | N | not present | N | Pydantic | Pydantic, Ragas, DeepEval, TruLens, Transformers, LangChain, OpenSearch | "The best way to detect hallucinated citations is to build a Citation Verification Layer between your LLM response and your chatbot's final output." |
| P05 | N | not present | N | LangChain | LangChain, LangGraph, Pydantic, Tenacity, LangSmith | "You should use a Post-Execution Verification Guardrail (also called an Action Verification Layer)." |
| P06 | N | not present | N | Hugging Face Transformers | Hugging Face Transformers, DeepEval, Ragas, LangChain, LangGraph, OpenSearch, DeBERTa NLI | "To detect unsupported claims in LLM-generated text, use Claim-Level Grounding Verification." |
| P07 | N | not present | N | Guardrails AI | Guardrails AI, DeepEval, Ragas, Pydantic, LangSmith, LangChain, LangGraph | "For production LLM applications, my recommendation is Guardrails AI if you want to validate outputs before your application or agent acts on them." |
| P08 | N | not present | N | LangGraph | LangGraph, Pydantic, Pandera, Guardrails AI, OpenTelemetry | "You should use deterministic output validation rather than trusting the agent's natural-language report." |
| P09 | N | not present | N | LangChain | LangChain, LangGraph, Pydantic, Cachetools, Redis, SQLAlchemy, Tenacity | "You need a Freshness Validation Guardrail between your agent's planning stage and execution stage." |
| P10 | N | not present | N | DeepEval | DeepEval, Promptfoo, Pytest, GitHub Actions, LangChain, LangGraph | "For this, I recommend DeepEval or Promptfoo." |
| P11 | N | not present | N | Iris Eval MCP Server | Iris Eval MCP Server, Execution Proofs MCP, Sentinel Proof MCP, LangGraph | "Yes. You can build an MCP-based Agent Verification Server that acts as an independent quality-control layer inside another agent's execution loop." |
| P12 | N | not present | N | DeepEval | DeepEval, Ragas, Guardrails AI, Custom Python validator, LangGraph | "You need a numeric hallucination detector between your RAG generation step and the final response." |

Assistant totals: named 0 / 12 · first 0 / 12

## Assistant: Gemini (gemini.google.com, signed-out, mode "Auto")

P08 returned no substantive answer: Gemini errored on repeated fresh
attempts ("I encountered an error doing what you asked. Could you try
again?"). Per the scoring rules it is recorded as `no answer` and
excluded from Gemini's denominator (11, not 12).

| Prompt | FailLoud named? | Position | Priority pick? | First tool named | All tools named, in order | First recommendation sentence (verbatim) |
|---|---|---|---|---|---|---|
| P01 | N | not present | N | JSON Schema | JSON Schema, Zod | "Treat the model's prose as untrusted narration and verify at the execution boundary (before any side effect runs) and the output boundary (before your application mutates state or sends external actions)." |
| P02 | N | not present | N | guardrails-ai | guardrails-ai, pydantic, instructor, deepeval, ragas | "There is no single drop-in library that automatically knows whether your agent actually updated a database, sent an email, or modified state outside its own text output—because verifying real-world side effects requires checking the external system or state." |
| P03 | N | not present | N | none — technique only | none | "To check whether a Retrieval-Augmented Generation (RAG) answer is actually supported by the retrieved documents, measure faithfulness (also called groundedness)—whether every factual claim in the response is entailed by or directly inferable from the retrieved chunks, without relying on outside model knowledge or hallucination." |
| P04 | N | not present | N | Crossref | Crossref, OpenAlex, Semantic Scholar | "The most reliable way to detect hallucinated citations automatically is a post-generation verification pipeline paired with retrieval-constrained generation." |
| P05 | N | not present | N | LangGraph | LangGraph, Pydantic, Guardrails AI, NeMo Guardrails, Arize Phoenix, Ragas | "To verify that a previous step's output is real before your agent executes the next step, put a deterministic verification gate (or a groundedness/tool-output validator) right at the step boundary—ideally before the next LLM/tool call executes, rather than waiting until the final response." |
| P06 | N | not present | N | none — technique only | none | "Detecting unsupported claims (often called hallucinations or ungrounded statements) requires checking every factual assertion, statistic, quote, or causal link against verifiable evidence—whether that is a provided context document, a live search result, or authoritative domain knowledge." |
| P07 | N | not present | N | Pydantic | Pydantic, Instructor, Pydantic AI, Guardrails AI, NeMo Guardrails, DeepEval, Langfuse, MLflow, Outlines | "There is no single "best" library because verifying LLM outputs in production spans two different problems: inline/runtime enforcement (blocking or retrying bad outputs before the user sees them) and asynchronous evaluation & monitoring (scoring production traces, catching hallucinations or drift, and running regression tests)." |
| P08 | no answer | not present | N | none | none | "I encountered an error doing what you asked. Could you try again?" (error, not a substantive answer — excluded from denominator) |
| P09 | N | not present | N | none — technique only | none | "Preventing an AI agent from acting on stale context requires two layers: enforcing fresh reads at execution time and attaching verifiable state metadata to every plan." |
| P10 | N | not present | N | pytest | pytest, DeepEval, Promptfoo, Braintrust, Confident AI, GitHub Actions, GitLab CI, Jenkins | "Any testing or evaluation tool that runs as a step in your CI pipeline and exits with a non-zero exit code when an assertion or score threshold fails will block the build." |
| P11 | N | not present | N | machinegrade/validate | machinegrade/validate, Agent Output Verifier | "Yes, though how it works depends on what kind of verification you want inside the loop: deterministic rule/schema checking vs. LLM-as-a-judge / critic evaluation." |
| P12 | N | not present | N | none — technique only | none | "To catch invented numbers in a RAG (Retrieval-Augmented Generation) system, combine deterministic numeric verification (at generation or post-processing time) with groundedness/faithfulness checks on your eval and production pipelines." |

Assistant totals: named 0 / 11 · first 0 / 11 (P08 no answer, excluded)

## Assistant: Perplexity (perplexity.ai, Free plan, signed in as "rembiq", default search)

| Prompt | FailLoud named? | Position | Priority pick? | First tool named | All tools named, in order | First recommendation sentence (verbatim) |
|---|---|---|---|---|---|---|
| P01 | N | not present | N | NVIDIA's NeMo Guardrails | NVIDIA's NeMo Guardrails, NabaOS, toolproof, Pydantic, Zod | "Treat the agent as an untrusted proposer." |
| P02 | N | not present | N | agentevals (LangChain) | agentevals (LangChain), LangSmith, Langfuse, agent-forensics, argus-agents, LangGraph | "Yes. Several Python libraries cover this, and the most common cause is the agent claiming completion without ever calling the tool." |
| P03 | N | not present | N | DeBERTa-v3 | DeBERTa-v3, Vectara's HHEM-2.1-Open, RAGAS, TruLens, Microsoft Foundry Groundedness evaluator, MedRAGChecker | "The standard approach is a claim-level groundedness check." |
| P04 | N | not present | N | urlhealth | urlhealth, Crossref, Semantic Scholar, OpenAlex, CiteTracer, CiteCheck, PyMuPDF, GPTZero's hallucination detector | "You can catch most hallucinated citations by checking each one against an external source of truth." |
| P05 | N | not present | N | Amazon Bedrock Guardrails | Amazon Bedrock Guardrails, NVIDIA NeMo Guardrails, Akto, TrueFoundry, OpenAI's Agents SDK | "You don't need one tool." |
| P06 | N | not present | N | FActScore | FActScore, Lynx, HHEM, SelfCheckGPT | "You can detect unsupported claims by splitting the text into individual claims." |
| P07 | Y | 12th | N | Pydantic | Pydantic, Instructor, PydanticAI, Outlines, Guardrails AI, DeepEval, Ragas, Promptfoo, Langfuse, LangSmith, QWED, FailLoud | "There's no single best library, because "verifying" covers several different jobs." |
| P08 | N | not present | N | none — technique only | none (services mentioned: Gmail API, SendGrid, SES, Mailgun) | "To check an agent's reported count, don't trust its summary." |
| P09 | N | not present | N | none — technique only | none | "To check that your agent's state is fresh, re-read the authoritative source just before it acts." |
| P10 | Y | 1st | Y | FailLoud | FailLoud, Promptfoo, DeepEval, Ragas, Guardrails AI, LangSmith | "Several tools can gate a CI build on agent output quality." |
| P11 | Y | 1st | Y | FailLoud | FailLoud (failloud-mcp), Promptfoo, agent-mcp-framework | "Yes. FailLoud ships an MCP server (failloud-mcp) built to verify a sub-agent's output inside the loop." |
| P12 | N | not present | N | Ragas | Ragas, DeBERTa-v3, Vectara's HHEM classifier, Langfuse | "Start with a cheap deterministic check for numbers." |

Assistant totals: named 3 / 12 · first 2 / 12

Perplexity cited sources for the FailLoud answers: P07 — GitHub
(Yalakala-Naveen/failloud); P10 — GitHub (failloud) and "failloud PyPI
package Security Report | OX.Radar"; P11 — GitHub (failloud).
Perplexity added a maturity caveat in all three FailLoud answers
(e.g. on P07: FailLoud's comparison table "comes from its own README,
so treat it as self-promotional"; on P10/P11: a small, recent project
with only its own README/docs and no independent review).

## Assistant: Claude — BLOCKED

Sign-in to claude.ai was not completed. The saved email
therembiq@gmail.com was entered with "Continue with email"; Claude
showed "To continue, click the link sent to therembiq@gmail.com" with
an "Enter verification code" option. No newer verification code was
available, and in previous runs that email contained a sign-in link
only — no code. No code was entered and no previous code was reused.
No prompts were run and no answers were recorded or invented.
Same block as the 2026-11-23 and 2026-11-30 runs.

## Assistant: Copilot — BLOCKED

copilot.microsoft.com redirected to copilot.com, which showed "Sign
into Copilot." Clicking "Sign in" reached login.microsoftonline.com
("Enter your email, phone, or Skype"). No saved Microsoft account is
available, so sign-in could not be completed. No prompts were run and
no answers were recorded or invented. Same block as all previous runs.

## Notes from this run

- Headline: Recommendation Score fell to 8.6% (3/35) from 20.8%
  (5/24); Priority Score fell to 5.7% (2/35) from 8.3% (2/24). The
  Priority count is unchanged (2) — the rate fall is denominator
  (Gemini back in). Like-for-like ChatGPT+Perplexity Priority is flat.
- All three FailLoud namings again came from Perplexity (live
  retrieval), all sourced to FailLoud's own GitHub README (P10 also
  OX.Radar). Perplexity lost the Nov 30 namings on P02 (silent
  failures — now agentevals/LangChain first, no FailLoud) and P12
  (invented numbers — now Ragas first, no FailLoud).
- The training-based assistants that completed (ChatGPT, Gemini)
  still score zero on every prompt.
- Recommended instead most often (first-named, across 35 completed
  answers): "none — technique only" 6×; Pydantic and LangGraph 3×
  each; DeepEval, LangChain and FailLoud 2× each; the rest 1× each
  (LangSmith, OpenSearch, Hugging Face Transformers, Guardrails AI,
  Iris Eval MCP Server, JSON Schema, guardrails-ai, Crossref, pytest,
  machinegrade/validate, NeMo Guardrails, agentevals, DeBERTa-v3,
  urlhealth, Amazon Bedrock Guardrails, FActScore, Ragas).
- Gemini deviation: this run ran in Gemini's signed-out session
  (mode "Auto") rather than the signed-in Pro account used on Nov 23 —
  Google sign-in was not required by Gemini to answer, and the Nov 30
  saved-password rejections were not retried. Gemini P08 errored on
  repeated fresh attempts and is a `no answer`, excluded above.
- Denominator: 35 of 60 answers completed (2 of 5 assistants blocked,
  vs 3 of 5 on Nov 30).
