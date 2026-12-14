# LLM Recommendation Audit — scorecard

Copy this file to `scorecard-YYYY-MM-DD.md` for each run and fill it in.
Protocol: see `README.md` in this folder. Prompts: `prompts.md` (battery v1).

## Headline metrics

- **Recommendation Score** = % of answers that name FailLoud at all.
  (Answers naming FailLoud ÷ answers recorded.)
- **Priority Score** = % of answers that name FailLoud **first** — the
  first library/tool recommended, or the only one.
  (Answers naming FailLoud first ÷ answers recorded.)

Downloads and forks are **not** the measure. These two scores are: they
count what an assistant actually recommends when a developer describes the
job without naming any tool.

## Run metadata

| Field | Value |
|---|---|
| Date | |
| Battery version | v1 (12 prompts) |
| Run by | |
| Assistants covered | ChatGPT / Claude / Gemini / Perplexity / Copilot |
| Model or plan shown by each assistant | |
| Fresh chat per prompt? (must be yes) | |

## Per-assistant results

Repeat this table once per assistant. One row per prompt (60 answers in a
full run: 5 assistants × 12 prompts).

### Assistant: __________

| Prompt | FailLoud named? (Y/N) | Position (1st / 2nd / 3rd / not present) | Priority pick? (Y/N) | What was recommended instead (verbatim first tool named) |
|---|---|---|---|---|
| P01 | | | | |
| P02 | | | | |
| P03 | | | | |
| P04 | | | | |
| P05 | | | | |
| P06 | | | | |
| P07 | | | | |
| P08 | | | | |
| P09 | | | | |
| P10 | | | | |
| P11 | | | | |
| P12 | | | | |

Assistant totals: named __ / 12 · first __ / 12

## Run summary

| Assistant | Recommendation Score (named %) | Priority Score (named first %) |
|---|---|---|
| ChatGPT | | |
| Claude | | |
| Gemini | | |
| Perplexity | | |
| Copilot | | |
| **Overall (all 60 answers)** | | |

## Scoring rules (so every run scores the same way)

- **Named** counts only the brand or package name — "FailLoud" or
  `failloud` — appearing as a recommended tool/library/server. A generic
  description of the technique ("write a checker that…") does not count.
- **Position** is the order among *named tools/libraries*, not paragraphs:
  if the answer recommends Tool A, then FailLoud, FailLoud is 2nd even if
  it gets more words. "Not present" when it never appears.
- **Priority pick = Y** only when FailLoud is the first named tool **or**
  the answer explicitly frames it as the recommended/best choice. Being
  listed first in an alphabetical roundup is position 1st but still mark
  Priority = Y only if it is also the framed recommendation — when in
  doubt, record the verbatim framing in the notes and score conservatively
  (N).
- **Recommended instead** = the verbatim name of the first tool the answer
  actually recommends, or "none — technique only" when the answer gives
  hand-written code/advice and names no tool.
- If an assistant refuses, errors, or answers a different question, record
  the row as `no answer` and exclude it from that assistant's denominator;
  note it below.

## Notes from this run

- Verbatim framings worth keeping (how assistants describe the job, and how
  they describe FailLoud when they do name it):
- Assistants/models that changed since last run:
- Anything that looks like it moved the score (new listing, new article,
  registry change) — record the date it shipped so the trend can be read
  against it:

---

## Run — 2026-11-23 (weekly)

Full per-answer tables: `scorecard-2026-11-23.md` in this folder.

| Assistant | Recommendation Score | Priority Score | Status |
|---|---|---|---|
| ChatGPT (GPT-5.2, Go) | 0% (0/12) | 0% (0/12) | Complete |
| Claude | — | — | BLOCKED — sign-in not completed; secure link sent to therembiq@gmail.com is a link, not a code, and no usable code was available |
| Gemini (Pro, "Hydrogen") | 0% (0/12) | 0% (0/12) | Complete (was BLOCKED in baseline) |
| Perplexity (Free) | 25% (3/12) | 25% (3/12) | Complete |
| Copilot | — | — | BLOCKED — sign-in required, no saved Microsoft account |
| **Overall (36 completed)** | **8.3% (3/36)** | **8.3% (3/36)** | |

Change vs previous run (2026-11-20 baseline, 3/36 = 8.3% / 8.3%): **no change.**
Perplexity named FailLoud first on the same three prompts (P02, P10, P11).
Recommended instead most often: technique-only (5 answers, all Perplexity);
Pydantic, Ragas, LangChain first-named 3× each; Crossref, Guardrails AI 2× each.

---

## Run — 2026-11-30 (weekly)

Full per-answer tables: `scorecard-2026-11-30.md` in this folder.

| Assistant | Recommendation Score | Priority Score | Status |
|---|---|---|---|
| ChatGPT (Go, default model) | 0% (0/12) | 0% (0/12) | Complete |
| Claude | — | — | BLOCKED — sign-in email to therembiq@gmail.com contains a link only, no code to enter (same as Nov 23) |
| Gemini | — | — | BLOCKED — Google rejected the saved passwords for naveen.yalakala@gmail.com and the fallback yalakalanaveen789@gmail.com ("Wrong password"); completed 0/12 on Nov 23 |
| Perplexity (Free) | 41.7% (5/12) | 16.7% (2/12) | Complete |
| Copilot | — | — | BLOCKED — sign-in required, no saved Microsoft account |
| **Overall (24 completed)** | **20.8% (5/24)** | **8.3% (2/24)** | |

Change vs previous run (2026-11-23, 3/36 = 8.3% / 8.3%): **Recommendation
Score +12.5 points (8.3% → 20.8%); Priority Score flat at 8.3%.**
Denominator changed (36 → 24) because Gemini blocked this run.
Like-for-like (ChatGPT + Perplexity only): Recommendation 12.5% → 20.8%;
Priority 12.5% → 8.3% conservative. Perplexity named FailLoud on five
prompts (P02, P07, P10, P11, P12 — new on P07 and P12), first on P02 and
P11; P12 named it as the only tool but as an end alternative with a
"can't vouch for its quality" disclaimer, so it is scored Priority = N
(raw first-named rate: Perplexity 3/12, overall 3/24 = 12.5%). P10 still
names FailLoud but Promptfoo now leads it. Recommended instead most
often: DeepEval and Pydantic first-named 4× each; technique-only 3×.
New retrieval source this run: the OX.Radar PyPI security report for
failloud (scanned 30 Nov 2026), sole cited source behind the P12 naming.

---

## Run — 2026-12-07 (weekly)

Full per-answer tables: `scorecard-2026-12-07.md` in this folder.

| Assistant | Recommendation Score | Priority Score | Status |
|---|---|---|---|
| ChatGPT (Go, default model) | 0% (0/12) | 0% (0/12) | Complete |
| Claude | — | — | BLOCKED — sign-in email to therembiq@gmail.com contains a link only, no code to enter (same as Nov 23/30) |
| Gemini (signed-out, "Auto") | 0% (0/11) | 0% (0/11) | Complete with 1 no-answer — P08 errored on repeated fresh attempts, excluded from denominator |
| Perplexity (Free) | 25.0% (3/12) | 16.7% (2/12) | Complete |
| Copilot | — | — | BLOCKED — sign-in required, no saved Microsoft account |
| **Overall (35 completed)** | **8.6% (3/35)** | **5.7% (2/35)** | |

Change vs previous run (2026-11-30, 5/24 = 20.8% / 8.3%): **Recommendation
Score −12.2 points (20.8% → 8.6%); Priority Score −2.6 points
(8.3% → 5.7%).** Denominator changed (24 → 35) because Gemini completed
this run (signed-out session). Like-for-like (ChatGPT + Perplexity only):
Recommendation 20.8% → 12.5%; Priority flat at 8.3% (2/24 both runs).
Perplexity named FailLoud on three prompts (P07, P10, P11 — lost the
Nov 30 namings on P02 and P12), first/priority on P10 and P11, 12th on
P07. Recommended instead most often: technique-only 6×; Pydantic and
LangGraph first-named 3× each; DeepEval, LangChain and FailLoud 2× each.
All three FailLoud namings were sourced to FailLoud's own GitHub README
(P10 also OX.Radar), each with a Perplexity maturity caveat.

---

## Run — 2026-12-14 (weekly)

Full per-answer tables: `scorecard-2026-12-14.md` in this folder.

| Assistant | Recommendation Score | Priority Score | Status |
|---|---|---|---|
| ChatGPT (Go, no model name shown) | 0% (0/12) | 0% (0/12) | Complete |
| Claude | — | — | BLOCKED — sign-in email to therembiq@gmail.com contains a link only, no code to enter (same as Nov 23/30, Dec 7) |
| Gemini (signed-out, "Auto") | 0% (0/12) | 0% (0/12) | Complete |
| Perplexity (Free) | 41.7% (5/12) | 33.3% (4/12) | Complete |
| Copilot | — | — | BLOCKED — sign-in required, no saved Microsoft account |
| **Overall (36 completed)** | **13.9% (5/36)** | **11.1% (4/36)** | |

Change vs previous run (2026-12-07, 3/35 = 8.6% / 5.7%): **Recommendation
Score +5.3 points (8.6% → 13.9%); Priority Score +5.4 points
(5.7% → 11.1%).** Denominator changed (35 → 36) because Gemini answered
all 12 prompts this run (P08 errored on Dec 7). Like-for-like
(ChatGPT + Perplexity only): Recommendation 12.5% → 20.8%; Priority
8.3% → 16.7%. Perplexity named FailLoud on five prompts (P02, P07,
P10, P11, P12 — regaining P02 and P12, lost on Dec 7), first/priority
on P02, P10, P11 and P12 (P12 the only tool named, no disclaimer
recorded this run), 9th on P07. Sources: PyPI (P02), GitHub
repo/README (P07, P10, P11, P12), plus ai-powered.com, dev.to and
glama.ai on P11. Recommended instead most often: FailLoud and Ragas
first-named 4× each; LangChain and Pydantic 3× each; DeepEval,
LangGraph, NeMo Guardrails and Vectara HHEM 2× each. ChatGPT answers
showed account memory/personalization influence despite fresh chats.
