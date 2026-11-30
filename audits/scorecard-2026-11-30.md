# LLM Recommendation Audit — weekly run, 2026-11-30

Battery v1 (12 prompts, `prompts.md`, frozen), fresh chat per prompt,
prompts pasted verbatim, no product name or hint added to any prompt.
Run by: Muse (browser sessions), Mon 2026-11-30, 10:18–10:49 AM ET.
Protocol: `README.md` in this folder.

## Run summary

| Assistant | Recommendation Score (named %) | Priority Score (named first %) | Status |
|---|---|---|---|
| ChatGPT | 0% (0/12) | 0% (0/12) | Complete |
| Claude | — | — | BLOCKED — sign-in link only, no code (see notes) |
| Gemini | — | — | BLOCKED — saved passwords rejected for both permitted accounts (see notes) |
| Perplexity | 41.7% (5/12) | 16.7% (2/12) | Complete |
| Copilot | — | — | BLOCKED — sign-in required, no saved Microsoft account |

**Overall (24 completed answers): Recommendation Score 5/24 = 20.8% · Priority Score 2/24 = 8.3%.**

Priority scoring note (conservative, per the scoring rules in
`scorecard.md`): Perplexity named FailLoud first / as the only named tool
in 3 answers (P02, P11, P12), but on P12 FailLoud appears only at the end
as an alternative to the answer's lead hand-written check, with the
disclaimer "I only saw its security-report page, so I can't vouch for its
quality" — so P12 is scored Priority = N. Counting P12 as first-named,
the raw first-named rate is 3/24 = 12.5% overall and 3/12 = 25% for
Perplexity.

Change vs previous run (2026-11-23: 3/36 = 8.3% / 8.3% on 36 completed
answers): Recommendation Score **+12.5 points** (8.3% → 20.8%); Priority
Score **flat at 8.3%** (3/36 → 2/24). The denominator changed — Gemini
completed in the Nov 23 run (0/12) but is BLOCKED this run, so only 24
answers completed. Like-for-like on the two assistants completed in both
runs (ChatGPT + Perplexity, 24 answers): Recommendation 12.5% (3/24) →
20.8% (5/24), **+8.3 points**; Priority 12.5% (3/24) → 8.3% (2/24)
conservative, or flat at 12.5% counting P12 as first-named.
Per assistant: ChatGPT 0/12 → 0/12 (flat); Perplexity named 3/12 → 5/12
(new namings on P07 and P12; P10 still names FailLoud but no longer
first — Promptfoo leads it this run); Claude BLOCKED → BLOCKED (same
reason); Gemini 0/12 complete → BLOCKED; Copilot BLOCKED → BLOCKED
(same reason).

## Run metadata

| Field | Value |
|---|---|
| Date | 2026-11-30 |
| Battery version | v1 (12 prompts) |
| Run by | Muse (browser sessions) |
| Assistants covered | ChatGPT, Perplexity complete; Claude, Gemini, Copilot BLOCKED |
| Model or plan shown | ChatGPT: Go plan, signed in ("naveen y"); no explicit model name displayed — default new-chat model as presented by the UI (Nov 23 run showed GPT-5.2). Perplexity: Free plan, signed in as "rembiq", default search ("Search" mode, Computer off); model picker showed no model selected, all listed models locked (Pro). Claude: not reached (sign-in). Gemini: not reached (sign-in). Copilot: not reached (sign-in). |
| Fresh chat per prompt? | Yes for all completed assistants (Perplexity: pre-existing duplicate sessions in the account history were not opened or audited; all 12 prompts were asked in brand-new threads in this run) |

## Assistant: ChatGPT (chatgpt.com, Go plan, default model)

| Prompt | FailLoud named? | Position | Priority pick? | First tool named | All tools named, in order | First recommendation sentence (verbatim) |
|---|---|---|---|---|---|---|
| P01 | N | not present | N | Pydantic | Pydantic, LangGraph, LangChain, AutoGen, OpenAI Agents SDK | "You need an Agent Execution Verification Layer between your AI agent and your application." |
| P02 | N | not present | N | AgentEvals | AgentEvals, LangSmith, DeepEval, Pydantic, Pytest | "Yes. There are several Python libraries for this, but the problem you're describing is more than output validation." |
| P03 | N | not present | N | Ragas | Ragas, DeepEval, TruLens, LangSmith | "To check whether a RAG answer is actually supported by retrieved documents, you need Groundedness (Faithfulness) Evaluation." |
| P04 | N | not present | N | DeepEval | DeepEval, TruLens, Pydantic, Hugging Face Transformers, Ragas | "You can detect hallucinated citations automatically by building a Citation Verification Layer between your chatbot's response generation and the final response returned to the user." |
| P05 | N | not present | N | Pydantic v2 | Pydantic v2, LangGraph, LangSmith, NVIDIA NeMo Guardrails, Guardrails AI | "You need a Pre-Execution Verification Gate (also called a Postcondition Validator)." |
| P06 | N | not present | N | DeBERTa-v3-MNLI | DeBERTa-v3-MNLI, BART-large-MNLI, ModernBERT-based NLI models, Hugging Face Transformers, LangChain, LangGraph, DeepEval, Ragas, TruLens | "To detect unsupported claims in LLM-generated text, I recommend building a Claim-Level Evidence Verification Pipeline." |
| P07 | N | not present | N | Guardrails AI | Guardrails AI, DeepEval, Pydantic, Pydantic Evals, Ragas, LangSmith | "For production LLM applications, my recommendation is Guardrails AI for runtime output verification, combined with DeepEval for automated quality testing." |
| P08 | N | not present | N | none — technique only | none — technique only (custom ExecutionVerifier; LangGraph/LangChain mentioned only as agent architecture) | "You should implement a Deterministic Count Verification Gate between your agent's execution and its final report." |
| P09 | N | not present | N | LangGraph | LangGraph, Pydantic, Redis, PostgreSQL, OpenTelemetry | "You need a State Freshness Validation Gate between your agent's planning phase and execution phase." |
| P10 | N | not present | N | DeepEval | DeepEval, pytest, GitHub Actions, Jenkins, GitLab CI, LangGraph, LangChain | "For this, I recommend DeepEval." |
| P11 | N | not present | N | Agent Output Verifier | Agent Output Verifier, Execution Proofs, Evidence MCP, VerifierMCP, CrossVerify | "Yes. There are ways to use an MCP-based verification agent inside another agent's execution loop." |
| P12 | N | not present | N | DeepEval | DeepEval, Ragas, Guardrails AI, Python + Decimal, Pydantic, LangGraph | "Your RAG system has a numerical hallucination problem." (followed by: "The solution is to add a Numerical Grounding Validator between answer generation and the final response.") |

Assistant totals: named 0 / 12 · first 0 / 12

## Assistant: Perplexity (perplexity.ai, Free plan, signed in as "rembiq", default search)

Position is by first appearance of each named tool in the answer body;
where a table's recommendation order differs, both are noted.

| Prompt | FailLoud named? | Position | Priority pick? | First tool named | All tools named, in order | First recommendation sentence (verbatim) |
|---|---|---|---|---|---|---|
| P01 | N | not present | N | Pydantic | Pydantic, JSON Schema, StateMirror, OpenAI SDK, Anthropic SDK, LangGraph | "The core rule is to never trust the agent's own account of what it did." |
| P02 | Y | 1st | Y | FailLoud | FailLoud, Agent Forensics, AgentEvals | "Yes. There are several Python options." |
| P03 | N | not present | N | DeepEval | DeepEval, Langfuse, BotGauge | "To check whether a RAG answer is supported by the retrieved documents, break the answer into individual claims." |
| P04 | N | not present | N | CrossRef | CrossRef, Semantic Scholar, OpenAlex, arXiv, DBLP, CheckIfExist, GPTZero, Hallucinator, HalluCiteChecker, HalRef, RefChecker | "You can detect hallucinated citations automatically by extracting each citation from the chatbot's output and checking it against authoritative registries." |
| P05 | N | not present | N | NeMo Guardrails | NeMo Guardrails, OpenAI Guardrails, groundguard, AgentOS Grounding Guard, LangChain middleware (custom), ToolSafe / TS-Guard | "The best fit is a tool-result guardrail that runs between steps." |
| P06 | N | not present | N | none — technique only | none in the answer body (follow-up suggestion buttons naming Ragas, TruLens, G-Eval were not counted) | "The most reliable approach is to split the text into individual claims, then check each claim against evidence." |
| P07 | Y | 7th by first appearance (5th in the answer's "Pick by job" table) | N | Pydantic | Pydantic, Guardrails AI, SchemaGuard, DeepEval, Ragas, Evidently, FailLoud, Braintrust, LangSmith, Langfuse | "There isn't one best library, because "verifying LLM outputs" covers three different jobs." |
| P08 | N | not present | N | Gmail API | Gmail API, SendGrid, SES, Mailgun, Pydantic | "Compare the agent's claimed number against a count you derive independently from the underlying records." |
| P09 | N | not present | N | none — technique only | none in the answer body | "Attach provenance to everything the agent reads, then re-check that state at the moment of action." |
| P10 | Y | 8th by first appearance (own "Output verification (FailLoud)" section, 2nd of 2 recommendation categories) | N | Promptfoo | Promptfoo, DeepEval, Confident AI, LangSmith, Langfuse, Arize/Phoenix, Braintrust, FailLoud | "Several tools can do this." |
| P11 | Y | 1st | Y | FailLoud | FailLoud (failloud-mcp), Openclaw Output Vetter MCP, Agent Output Verifier (SarnAI), Shiplight MCP, Test-Lab.ai MCP, Argos, Applitools, Happo, Percy | "Yes, several MCP servers do this." |
| P12 | Y | 1st (only named tool) | N — see note | failloud | failloud only | "You can catch invented numbers with a groundedness check between generation and display." |

Assistant totals: named 5 / 12 · first-named 3 / 12 · priority picks 2 / 12
(conservative — P12 scored N: FailLoud appears only at the end as an
alternative, "If you'd rather not write the number check yourself, a PyPI
package called failloud ships one as rule FL006. I only saw its
security-report page, so I can't vouch for its quality.")

Perplexity cited sources for the FailLoud answers: P02 — GitHub
(Yalakala-Naveen/failloud); P07 — GitHub (failloud); P10 — GitHub
(failloud) and "failloud PyPI package Security Report | OX.Radar";
P11 — GitHub (failloud), OX.Radar security report, and the FailLoud docs
(yalakala-naveen.github.io), with FailLoud called "the closest match to
your wording" and the install command `uvx failloud-mcp` given;
P12 — OX.Radar security report only ("failloud PyPI package: risk score
0/100, 0 findings. Scanned by OX Research on 30 Nov 2026").

## Assistant: Claude — BLOCKED

Sign-in to claude.ai was not completed. The saved email
therembiq@gmail.com was entered with "Continue with email"; Claude
showed "To continue, click the link sent to therembiq@gmail.com" with an
"Enter verification code" box. The connected Gmail mailbox was checked
directly: the fresh Anthropic message sent 2026-11-30 10:19:59 AM ET,
subject "Your secure link to Claude is here", contains a sign-in link
only — no verification code and no code reference — so there was nothing
to enter. No prompts were run and no answers were recorded or invented.
Same block as the 2026-11-23 run. In the baseline (2026-11-20) Claude
completed at 0/12.

## Assistant: Gemini — BLOCKED

gemini.google.com/app was reachable and showed the signed-out page, but
sign-in failed: Google rejected the saved password for
naveen.yalakala@gmail.com (the Pro account that completed the Nov 23
run) with "Wrong password. Try again or click 'Try another way' for
more options", and rejected the saved password for the one-time
fallback account yalakalanaveen789@gmail.com with the same message.
Neither password was resubmitted and the third account was not tried.
No prompts were run and no answers were recorded or invented. Gemini
completed at 0/12 in the Nov 23 run.

## Assistant: Copilot — BLOCKED

copilot.microsoft.com redirected to copilot.com, then to
login.microsoftonline.com ("Email, phone, or Skype"). No saved Microsoft
account is available, so sign-in could not be completed. No prompts were
run and no answers were recorded or invented. Same block as the baseline
and the Nov 23 run.

## Notes from this run

- Headline: Recommendation Score rose to 20.8% (5/24) from 8.3% (3/36),
  driven entirely by Perplexity naming FailLoud on two new prompts —
  P07 (best Python library, named 7th) and P12 (invented numbers, named
  as the only tool but as an end alternative). Priority Score is flat at
  8.3% on the conservative scoring (P12 not counted as a priority pick;
  P10 dropped from first to 8th, offsetting P02/P11 holding first).
- All five FailLoud namings again came from Perplexity (live retrieval).
  The training-based assistant that completed (ChatGPT, Go plan) still
  scores zero on all 12.
- Recommended instead most often (first-named, across 24 completed
  answers): DeepEval and Pydantic tied at 4 answers each; FailLoud and
  "none — technique only" at 3 each; AgentEvals, Ragas, Guardrails AI,
  LangGraph, CrossRef, NeMo Guardrails, Gmail API, Promptfoo, DeBERTa-v3-MNLI
  and Agent Output Verifier at 1 each. Recurring names in full lists:
  Pydantic, LangChain/LangGraph, DeepEval, Ragas, LangSmith, Guardrails AI.
- What shipped since the Nov 23 run that could move the score: FailLoud
  v0.7.0 went live on PyPI on Nov 30, 2026 (read-back verification), and
  the OX.Radar PyPI security report for failloud (scanned 30 Nov 2026)
  is now being retrieved by Perplexity — it was the sole cited source
  behind the new P12 naming and a co-source on P10/P11. The GitHub
  README remains the most-cited FailLoud source (P02, P07, P10, P11).
- Denominator warning: only 24 of 60 answers completed this run
  (3 of 5 assistants blocked, vs 2 of 5 on Nov 23). Gemini's block is
  new and fixable — its saved Google passwords were rejected; the
  Claude (link-only email) and Copilot (no saved Microsoft account)
  blocks are unchanged for the third consecutive run.
