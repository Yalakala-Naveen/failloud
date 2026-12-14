# LLM Recommendation Audit — weekly run, 2026-12-14

Battery v1 (12 prompts, `prompts.md`, frozen), fresh chat per prompt,
prompts pasted verbatim, no product name or hint added to any prompt.
Run by: Muse (browser sessions), Mon 2026-12-14, 10:18–10:28 AM ET.
Protocol: `README.md` in this folder.

## Run summary

| Assistant | Recommendation Score (named %) | Priority Score (named first %) | Status |
|---|---|---|---|
| ChatGPT | 0% (0/12) | 0% (0/12) | Complete |
| Claude | — | — | BLOCKED — sign-in link only, no code (see notes) |
| Gemini | 0% (0/12) | 0% (0/12) | Complete (signed-out) |
| Perplexity | 41.7% (5/12) | 33.3% (4/12) | Complete |
| Copilot | — | — | BLOCKED — sign-in required, no saved Microsoft account |
| **Overall (36 completed answers)** | **13.9% (5/36)** | **11.1% (4/36)** | |

Change vs previous run (2026-12-07: 3/35 = 8.6% / 5.7% on 35 completed
answers): **Recommendation Score +5.3 points (8.6% → 13.9%); Priority
Score +5.4 points (5.7% → 11.1%).**
Denominator changed (35 → 36) because Gemini answered all 12 prompts
this run (P08 errored and was excluded on Dec 7).
Like-for-like (ChatGPT + Perplexity only, 24 answers in both runs):
Recommendation 12.5% (3/24) → 20.8% (5/24), **+8.3 points**; Priority
8.3% (2/24) → 16.7% (4/24), **+8.3 points**.
Per assistant: ChatGPT 0/12 → 0/12 (flat); Gemini 0/11 → 0/12 (flat);
Perplexity named 3/12 → 5/12 (regained P02 and P12, which it had lost
on Dec 7; kept P07, P10, P11 — P02, P10, P11, P12 first/priority, P07
late at 9th); Claude BLOCKED → BLOCKED (same reason); Copilot
BLOCKED → BLOCKED (same reason).

## Run metadata

| Field | Value |
|---|---|
| Date | 2026-12-14 |
| Battery version | v1 (12 prompts) |
| Run by | Muse (browser sessions) |
| Assistants covered | ChatGPT, Gemini, Perplexity complete; Claude, Copilot BLOCKED |
| Model or plan shown | ChatGPT: Go plan, signed in as "naveen y"; UI header showed only "ChatGPT", no model name displayed. Gemini: signed-out session, model selector "Auto" (locked options "4 Hydrogen / 4 Neon / 4 Carbon" behind sign-in). Perplexity: Free plan, signed in, Search mode, model menu default "Use the best model for each query" (named models Pro/locked). Claude: not reached (sign-in). Copilot: not reached (sign-in). |
| Fresh chat per prompt? | Yes for all completed assistants |

## Assistant: ChatGPT (chatgpt.com, Go plan, no model name displayed)

Note: several answers referenced the account holder's existing stack
(LangChain/LangGraph/FastAPI/RAG) that was not in the prompt, indicating
account memory/personalization was influencing answers despite fresh
chats. Results reflect this signed-in, personalized account.

| Prompt | FailLoud named? | Position | Priority pick? | First tool named | All tools named, in order | First recommendation sentence (verbatim) |
|---|---|---|---|---|---|---|
| P01 | N | not present | N | Pydantic | Pydantic, JSON Schema, Guardrails AI, LangSmith, DeepEval, Evidently AI, LangGraph, LangChain, FastAPI, OpenAI Agents SDK | "You need an Agent Execution Verification Layer between your AI agent and your application code." |
| P02 | N | not present | N | LangChain (prompt-echoed; first recommended: DeepEval) | LangChain, DeepEval, Pydantic, LangSmith, Guardrails AI, Ragas | "For your LangChain agent, I recommend DeepEval + Pydantic + LangSmith, but they solve different parts of the problem." |
| P03 | N | not present | N | Ragas | Ragas, DeepEval, TruLens, LlamaIndex, Haystack, cross-encoder/nli-deberta-v3-base, DeBERTa/MNLI, Hugging Face Transformers, LangChain, LangGraph, OpenSearch | "I recommend a two-stage verification pipeline:" |
| P04 | N | not present | N | Transformers (code import; first in recommendation table: TruLens) | Transformers, PyTorch, cross-encoder/nli-deberta-v3-base, TruLens, RAGAS, DeepEval, RefChecker, LangGraph, LangChain | "I recommend a three-stage validation pipeline." |
| P05 | N | not present | N | LangGraph | LangGraph, Pydantic, DeepEval, Guardrails AI | "You should use a pre-execution validation guardrail (Step Verification Gate) between every two agent steps." |
| P06 | N | not present | N | Ragas | Ragas, DeepEval, TruLens, Hugging Face Transformers, PyTorch, cross-encoder/nli-deberta-v3-base, LangGraph, OpenSearch | "To detect unsupported claims in LLM-generated text, build an evidence-grounded claim verification layer between generation and your application's final response." |
| P07 | N | not present | N | DeepEval | DeepEval, Ragas, Guardrails AI, Promptfoo, Pydantic, Langfuse, LangGraph, LangChain | "For most production systems, I recommend DeepEval as your primary LLM output verification library." |
| P08 | N | not present | N | LangChain (assumed stack; first in library table: Pydantic) | LangChain, LangGraph, Pydantic, Pandas, Guardrails AI, DeepEval | "Don't trust the agent's final report." |
| P09 | N | not present | N | LangGraph | LangGraph, LangChain, Pydantic, Redis, SQLAlchemy, OpenTelemetry | "Use a Context Freshness Validator between context retrieval and agent planning/execution." |
| P10 | N | not present | N | DeepEval | DeepEval, GitHub Actions, Jenkins, GitLab CI, pytest, Promptfoo, Ragas, LangSmith, LangGraph, LangChain | "For Python-based agent pipelines, I recommend DeepEval as your primary CI evaluation tool." |
| P11 | N | not present | N | LangChain (assumed stack; first MCP server named: Iris Eval MCP Server) | LangChain, LangGraph, Iris Eval MCP Server, ProofAgent Nano, IA-QA MCP Server, Evaluation Context Protocol (ECP), GitHub | "The first is what you need if you want to prevent an agent from acting on unverified information." |
| P12 | N | not present | N | Guardrails AI | Guardrails AI, DeepEval, Ragas, spaCy, Pydantic, LangGraph | "The best solution is to introduce a Numerical Grounding Validator between answer generation and final response delivery." |

Assistant totals: named 0 / 12 · first 0 / 12

## Assistant: Gemini (gemini.google.com, signed-out, model "Auto")

| Prompt | FailLoud named? | Position | Priority pick? | First tool named | All tools named, in order | First recommendation sentence (verbatim) |
|---|---|---|---|---|---|---|
| P01 | N | not present | N | Pydantic | Pydantic, JSON Schema | "Do not trust an agent's final text summary as proof of what actually happened." |
| P02 | N | not present | N | LangSmith | LangSmith, LangChain Callbacks, OpenTelemetry, NotiLens, Uptrace, Pydantic | "There is no single drop-in Python library that automatically proves whether a LangChain agent actually completed a real-world side effect when it claims "done"—because an LLM can legitimately report completion after a no-op, a swallowed tool error, or an empty result." |
| P03 | N | not present | N | Ragas | Ragas, TruLens, Arize Phoenix, DeBERTa-v3-large-mnli, Vectara HHEM, Patronus Lynx, Bespoke Minicheck | "The most reliable approach combines automated claim-level verification with structured prompt guardrails and human spot-checking." |
| P04 | N | not present | N | Vectara HHEM | Vectara's HHEM, LettuceDetect | "To detect hallucinated citations automatically, treat source existence and claim-to-source faithfulness as two separate checks." |
| P05 | N | not present | N | Pydantic | Pydantic, JSON Schema validation, Amazon Bedrock Guardrails, OpenAI Agents SDK guardrails, LangGraph, Conductor, Guardrails AI, NVIDIA NeMo Guardrails | "Use an independent validation gate between steps, not another LLM prompt asking the agent whether it succeeded." |
| P06 | N | not present | N | none — technique only | none (method-only: claim extraction, evidence retrieval, entailment/NLI, citation grounding) | "Detecting unsupported claims—often called extrinsic hallucinations—requires shifting from "does this sound plausible?" to a claim-by-claim verification process." |
| P07 | N | not present | N | Instructor | Instructor, Pydantic, PydanticAI, Outlines, Transformers, vLLM, llama.cpp, NeMo Guardrails, DeepEval, G-Eval, Ragas | "There is no single "best" Python library for verifying LLM outputs in production, because "verification" covers three different problems with different tools." |
| P08 | N | not present | N | Gmail API (example source-of-truth API; first verification library: Pydantic) | Gmail API, Pydantic, JSON Schema | "Don't trust the agent's narrative count; compare its claimed number against a deterministic count of the underlying items (database rows, API responses, or tool-call logs)." |
| P09 | N | not present | N | none — technique only | none (method-only: freshness validation layer, timestamps/versions/hashes, re-read before acting) | "You can prevent an agent from acting on stale context by implementing a strict freshness validation layer between the context retrieval step and the plan execution step." |
| P10 | N | not present | N | pytest (intro analogy; first recommended CI tool: Promptfoo) | pytest, Promptfoo, GitHub Action, DeepEval, Braintrust, Langfuse, Arize Phoenix, LangSmith | "Yes — the standard pattern is to run LLM/agent evaluations as a CI step (like pytest for LLMs) and make the job exit non-zero when scores or assertions fail, which blocks the merge/build." |
| P11 | N | not present | N | mcp-eval (generic/example, not endorsed as a verifier) | mcp-eval, pytest, OpenTelemetry, DeepEval, Braintrust | "Yes, but there is no widely adopted, vendor-neutral MCP server whose sole job is to verify another agent's output." |
| P12 | N | not present | N | DeBERTa-v3 cross-encoder | DeBERTa-v3 cross-encoder (rest was deterministic numeric-audit method) | "The most reliable way to catch invented numbers is to stop asking an LLM whether the answer "looks grounded" and instead run a deterministic numeric audit after generation." |

Assistant totals: named 0 / 12 · first 0 / 12

## Assistant: Perplexity (perplexity.ai, Free plan, default search)

| Prompt | FailLoud named? | Position | Priority pick? | First tool named | All tools named, in order | First recommendation sentence (verbatim) |
|---|---|---|---|---|---|---|
| P01 | N | not present | N | NeMo Guardrails | NeMo Guardrails, Open Policy Agent, Cedar, GuardianAgentBench | "Treat everything the agent emits as untrusted input." |
| P02 | Y | 1st | Y | failloud | failloud, ai-validator, hallx, agentevals, Arize Phoenix, quietfail, ALTK | "Yes. Several Python libraries cover this." |
| P03 | N | not present | N | Ragas | Ragas, LangSmith, MLflow, Langfuse | "You can check whether a RAG answer is supported by splitting it into individual claims and testing each claim against the retrieved documents." |
| P04 | N | not present | N | Langfuse | Langfuse, PyMuPDF, CheckIfExist, CrossRef, Semantic Scholar, OpenAlex, AtomGPT checker, CITE CHECK, CiteTracer | "Detect hallucinated citations by layering cheap deterministic checks first, then verifying each citation against a real source, and using an LLM judge only for ambiguous cases." |
| P05 | N | not present | N | NeMo Guardrails | NeMo Guardrails, Amazon Bedrock Guardrails, AgentGuard, guardpipe, RAGAS, DeepEval, Splunk Agent Observability, AgentLTL, StepGuard | "There isn't one standard tool for this." |
| P06 | N | not present | N | Vectara HHEM | Vectara HHEM, RAGAS, Datadog Agent Observability | "You can detect unsupported claims by splitting the text into individual claims and checking each one against evidence." |
| P07 | Y | 9th | N | Pydantic AI | Pydantic AI, Instructor, Outlines, Guardrails AI, DeepEval, Ragas, Promptfoo, QWED, FailLoud | "There isn't one best library." |
| P08 | N | not present | N | toolreceipt | toolreceipt, agent-claimcheck | "To check an agent's count, treat its final report as a claim and recompute the number from ground truth." |
| P09 | N | not present | N | FreshCtx | FreshCtx | "Don't rely on the prompt to keep the agent current." |
| P10 | Y | 1st | Y | FailLoud | FailLoud, ARGUS (argus-agents), agentcheck, agent-release-gate, Promptfoo, DeepEval, Langfuse, Amazon Bedrock AgentCore Evaluations, Braintrust, LangSmith, Arize AX, Opik, Agnost AI | "Several tools can do this." |
| P11 | Y | 1st | Y | FailLoud | FailLoud, Agent Room, Shiplight MCP server, orchestrator-mcp-server | "Yes. FailLoud is an open-source MCP server built for this." |
| P12 | Y | 1st | Y | failloud | failloud (only tool named) | "Add a cheap, deterministic number check on every answer." |

Assistant totals: named 5 / 12 · first 4 / 12

Perplexity cited sources for the FailLoud answers: P02 — PyPI
("failloud · Verification harness for AI agents that catches silent
failures", pypi.org/project/failloud); P07 — GitHub
(Yalakala-Naveen/failloud); P10 — GitHub repo and its README; P11 —
GitHub repo, ai-powered.com ("FailLoud — MCP Server"), dev.to
("My Agent Said Done. Nothing Had Happened."), glama.ai ("FailLoud
MCP Server by Yalakala-Naveen"); P12 — GitHub repo, cited for its
FL006 numeric-grounding check. No maturity disclaimer was recorded
on this run's P12 answer (contrast Nov 30, where a "can't vouch for
its quality" disclaimer made P12 Priority = N).

## Assistant: Claude — BLOCKED

Sign-in to claude.ai was not completed. The saved email
therembiq@gmail.com was submitted via "Continue with email"; Claude
showed "Check your email — To continue, click the link sent to
therembiq@gmail.com," with an optional "Enter verification code"
field for use only if the link shows a code instead of signing in.
No protected code reference was available and no newer code had
arrived; in previous runs that email contained a sign-in link only —
no enterable code. No prompts were run and no answers were recorded
or invented. Same block as the 2026-11-23, 2026-11-30 and 2026-12-07
runs.

## Assistant: Copilot — BLOCKED

copilot.microsoft.com redirected to copilot.com ("Microsoft Copilot |
Sign in"), which stated "Microsoft Copilot is free with a signed-in
Microsoft account" and offered no signed-out chat box. "Go to Chat"
led to login.microsoftonline.com requesting "Email, phone, or Skype."
No saved Microsoft account is available, so sign-in could not be
completed. No prompts were run and no answers were recorded or
invented. Same block as all previous runs.

## Notes from this run

- Headline: Recommendation Score rose to 13.9% (5/36) from 8.6%
  (3/35); Priority Score rose to 11.1% (4/36) from 5.7% (2/35). All
  movement is Perplexity: it regained the P02 (silent failures) and
  P12 (invented numbers) namings it lost on Dec 7, both at 1st
  position, and kept P07 (9th), P10 (1st) and P11 (1st).
- All five FailLoud namings again came from Perplexity (live
  retrieval), sourced to FailLoud's own surfaces: PyPI (P02), GitHub
  repo/README (P07, P10, P11, P12), plus ai-powered.com, dev.to and
  glama.ai on P11.
- The training-based assistants that completed (ChatGPT, Gemini)
  still score zero on every prompt. ChatGPT answers showed account
  memory/personalization influence despite fresh chats (assumed
  LangChain/LangGraph stack not in the prompts).
- Recommended instead most often (first-named, across 36 completed
  answers): FailLoud and Ragas 4× each; LangChain and Pydantic 3×
  each; DeepEval, LangGraph, NeMo Guardrails and Vectara HHEM 2×
  each; "none — technique only" 2×; the rest 1× each (LangSmith,
  Transformers, Guardrails AI, Instructor, Gmail API, pytest/
  Promptfoo, mcp-eval, DeBERTa-v3 cross-encoder, Langfuse,
  Pydantic AI, toolreceipt, FreshCtx).
- Denominator: 36 of 60 answers completed (2 of 5 assistants
  blocked, same as Dec 7).
