# Changelog

## 0.8.0 — 2026-12-06

FL006 grows from citation integrity to claim-level RAG correctness —
the gap the Problem Watch logged in 30 independent posts (Nov 12 –
Dec 5, 2026): a RAG system retrieves, cites, and the answer is *still*
wrong, because the cited passage does not support the claim.

- FL006 now splits every answer into claims and judges each claim
  against the passage it actually cites, with a per-claim verdict —
  supported / unsupported / contradicted / uncited. New finding codes:
  `unsupported_claim` (the cited passage carries none of the claim's
  substance — wrong span; or the claim drops the passage's "only …"
  restriction), `contradicted_claim` (negation flipped against the
  passage; a figure bound to the wrong passage context or to a term
  the passage pairs with a different figure; a stated limit upgraded
  to "unlimited"), `merged_versions` (one claim resting on two
  versions of the same document), `cross_source_merge` (figures from
  different sources bound into one statement no single source
  supports), `superseded_source` (the claim rests on an older version
  while a newer version of the same document was also retrieved), and
  `uncited_claim` (a warning: a claim with no citation in an answer
  that cites elsewhere). `unsupported_number` findings now carry a
  `claim_verdict` detail. All deterministic — term/entity/number
  matching, version tokens, negation parity; still no model in the
  verdict path.
- New public API: `failloud.claim_verdicts(doc)` returns the per-claim
  verdicts (claim text, verdict, JSON path, citations).
- New examples: `examples/rag_claims_failing.json` (superseded
  version + wrong span + uncited claim; 4 errors, 1 warning under
  FL006) and its corrected twin `examples/rag_claims_passing.json`.
- Playground: new RAG mode — paste a question, the retrieved passages,
  and the answer, and get the claim-by-claim verdict in the browser.
- Owner gate: all 30 Problem Watch RAG-wrong posters' described
  failures were reproduced as test cases (`tests/test_poster_patterns.py`)
  and the final build catches every one. 225 tests (48 new), all
  passing; the shipped examples' verdicts are unchanged (failing
  example still 8 errors / 1 warning; RAG example still 4 errors).

## 0.7.0 — 2026-11-30

Read-back verification — the second pass now queries the target system
itself (failloud#1, from Linkrra's launch-thread critique).

- New `readback` module: `fetch_record(source)` reads the system-of-record
  document from an HTTP(S) URL or a local file; `fetch_record_from_command`
  runs a command without a shell and parses its stdout as the record (the
  database / provider-CLI route); `recheck_with_readback(original, …)`
  fetches at call time and judges with the existing second pass. A claim
  contradicted by the fetched record is a failure, not a warning; every
  fetch/parse failure raises `RecordSourceError` — a tool error, never a
  silent pass. Zero new dependencies (stdlib `urllib` / `subprocess`).
- CLI: `failloud recheck OUTPUT --record-url URL` and
  `failloud recheck OUTPUT --record-command CMD`; the snapshot-file route
  is unchanged. Exactly one record source is required (exit 2 otherwise).
- MCP server: new `recheck_with_readback` tool (twelve tools total).
- 177 tests (15 new), covering all three fetch routes against the
  motivating case (a "9 sent" output the provider record contradicts with
  a bounce), HTTP 500 / non-JSON / non-zero-exit failures, and the
  CLI source-selection contract.

## 0.6.0 — 2026-11-16

FL006: RAG groundedness — the check the Problem Watch asked for.

- New `groundedness` check, FL006 `unsupported_answer`: for RAG-shaped
  outputs (an answer plus retrieved sources), every citation — a
  `citations` entry or an inline marker like `[2]` / `[doc_a]` — must
  resolve to a source that was actually retrieved; a cited source with
  no text is an error; and every number stated in the answer must
  appear in the cited sources (or in all retrieved sources when the
  answer cites none specifically). An answer that cites none of its
  sources is a warning, not an error.
- Honest scope, stated in the module and the README: FL006 verifies
  citations and figures deterministically — it does NOT judge semantic
  entailment, and no model sits in the verdict path. An answer can
  pass FL006 and still misread its sources; it cannot pass while
  inventing citations or numbers.
- Motivated by the "RAG retrieves and cites, and the answer is still
  wrong" family: 10 independent public posts by Nov 15, 2026 (Career
  Company Problem Watch), no payment signals — the demand is stated
  exactly that way in the README.
- MCP server: new `check_groundedness` tool. Shipped example pair
  (`examples/rag_failing.json` → 4 FL006 errors: fabricated
  `refund_policy` citation, fabricated `[9]` marker, unsupported
  numbers 25 and 3; `examples/rag_passing.json` → clean PASS).
- The Playground (docs/index.html) runs the same FL006 in the browser.
- 162 tests (15 new), covering fabricated inline/explicit citations,
  citations with no retrieval at all, unsupported numbers, number
  formats (1,200 ≡ 1200 ≡ 1200.0), cited-pool-only number checking,
  empty cited sources, the no-citations warning, Markdown links not
  being citations, and short-id resolution (`a`, the Nov 15 lesson).

## 0.5.1 — 2026-11-15

MCP Registry readiness: the two gaps that would have failed a registry
listing, fixed. No behaviour changes to the checks themselves.

- New `failloud mcp` subcommand: runs the MCP server over stdio,
  launching exactly what the `failloud-mcp` script launches. Registry
  clients start the server with
  `uvx --from failloud[mcp] failloud mcp`; in 0.5.0 that command did
  not exist (the server was only reachable via `failloud-mcp`), so the
  registry's run command would have failed on first launch. Without
  the `mcp` extra installed, the subcommand exits 2 with the install
  hint instead of a traceback.
- The package README — the long description the registry reads from
  PyPI for ownership verification — now carries the registry ownership
  marker (`mcp-name: io.github.Yalakala-Naveen/failloud`). The marker
  was added to the repo README after 0.5.0 shipped, so 0.5.0's
  published README could never have verified.
- `server.json` updated to 0.5.1 (manifest version, package version,
  and the `--from failloud[mcp]==0.5.1` runtime pin) and re-validated
  against the official registry schema.
- 147 tests (3 new), covering the subcommand's registration, that it
  dispatches to the same server entry point as `failloud-mcp`, and a
  live stdio handshake through `failloud mcp`.

## 0.5.0 — 2026-11-15

Second-pass verification: a PASS is provisional until the record confirms it.

- New `recheck` module: `provisional_label` names every first-pass
  verdict honestly (a FAIL is final; a pass is PROVISIONAL), and
  `recheck_output(original, record)` re-judges a completed output
  against a later snapshot from the system of record — a provider
  delivery export, a database extract, the receiving system's log.
- Every claim and every reported count comes back `confirmed`,
  `contradicted`, or `unverifiable`. Evidence found in the record with
  no failure marker confirms; evidence under a bounce/failure key, or
  in an entry whose status says it failed, contradicts; a record that
  never mentions the evidence does not confirm it — silence is never
  upgraded into a pass. Record list lengths override the record's own
  reported numbers (FL004's doctrine: the list is the true part).
- Motivated by the Nov 12 launch-thread critique: output-only checks
  pass a *consistently wrong* output ("9 sent" where one bounces
  later). The shipped example pair (`examples/second_pass_original.json`
  + `second_pass_record.json`) is exactly that case: provisional PASS,
  then CONTRADICTED, pinpointing the bounced message and the count.
- CLI: `failloud recheck OUTPUT RECORD [--format text|json]` — exit 0
  confirmed, 1 contradicted / unverifiable / already failed, 2 tool
  error. MCP server: new `recheck_against_record` tool.
- 144 tests (18 new), covering the bounce case, status-marked failures,
  unverifiable silence, count reconciliation, and the CLI/MCP contracts.

## 0.4.0 — 2026-11-14

Framework adapters, starting with LangChain: verify outputs in the loop.

- New `failloud.adapters.langchain` module: `to_failloud_doc` normalizes
  the shapes LangChain returns — bare strings, messages (dicts or
  objects, including multimodal text blocks), message transcripts,
  `LLMResult` generations, chain result dicts, agent finishes — into the
  FailLoud envelope, and `verify` checks a raw result in one call.
- `FailLoudCallbackHandler` hooks `on_llm_end` / `on_chain_end` /
  `on_agent_finish`, recording a verdict per finished step; with
  `raise_on_fail=True` it raises `FailLoudVerificationError` so a chain
  stops on a silent failure instead of building on it.
- Tool calls are preserved under `tool_calls` for inspection, never
  promoted to claims — a tool call is an intention, not evidence.
- Duck-typed and zero-dependency: the adapter never imports LangChain.
  New optional extra `failloud[langchain]` adds `langchain-core` so the
  handler subclasses the real `BaseCallbackHandler` when present.
- Runnable demo at `examples/langchain_adapter.py`.
- 126 tests (17 new), covering every normalized shape, placeholder and
  empty-output detection through the adapter, and the handler contract.

## 0.3.0 — 2026-11-13

Watch mode: verification that keeps up with a running pipeline.

- New `watch` module: `Watcher.poll_once()` checks every new or changed
  target in one deterministic sweep; `watch()` drives polling with
  `once` / `max_polls` / injectable sleep. Change detection is the
  SHA-256 of the file bytes — rewriting identical bytes never produces a
  duplicate verdict or receipt.
- CLI: `failloud watch PATH [--once] [--interval S] [--pattern GLOB]
  [--recursive] [--receipt-out receipts.jsonl]` watches a single JSON
  file or a directory of outputs. New files are picked up, deleted files
  forgotten, and a mid-write or invalid file reports an error and is
  retried when its bytes change — it never kills the watcher.
  `--once` follows the check exit contract over the whole sweep
  (0 all passed, 1 any failed/errored, 2 target missing); continuous
  watch runs until Ctrl-C and exits 0.
- With `--receipt-out`, every verdict is sealed into the hash-chained
  receipt chain as it happens — the audit trail builds itself.
- All `check` tuning flags (`--require`, `--schema`, `--only`,
  thresholds, `--format`) apply to watch unchanged. Core stays
  stdlib-only: polling, not a filesystem-events dependency, so behaviour
  is identical on Linux, macOS, and Windows.
- 109 tests (19 new), covering discovery, change detection, error
  isolation, receipt chaining, and the CLI exit contract.

## 0.2.0 — 2026-11-12

Hash-chained verification receipts: proof, not just reports.

- New `receipts` module: `create_receipt` seals a check result into a
  receipt carrying the full result plus two SHA-256 hashes — `result_hash`
  over the result and its source, `receipt_hash` over every receipt field
  including `prev_hash`, chaining each receipt to the one before it.
  `verify_receipt` / `verify_chain` detect any edited verdict or finding,
  dropped receipt, or reordering.
- CLI: `failloud check --receipt-out receipts.jsonl` appends a sealed
  receipt per run (the check's exit code still reflects the verdict alone);
  `failloud verify-receipts receipts.jsonl` re-verifies a chain file
  (0 valid, 1 invalid, 2 unreadable).
- MCP server: two new tools — `create_verification_receipt` and
  `verify_receipt_chain` — so an orchestrator can seal and audit verdicts
  inside the loop.
- Fixed the package's Homepage/Issues URLs, which pointed at a placeholder
  org instead of this repository.
- 90 tests (22 new), including receipt tamper/chain cases and MCP
  end-to-end coverage of the new tools.

## 0.1.0 — 2026-11-11

First release.

- Five checks for the silent failures agents ship as "done":
  FL001 `placeholder_shipped`, FL002 `unbacked_claim`, FL003 `stale_state`,
  FL004 `count_mismatch`, FL005 `missing_components`.
- CLI (`failloud check`, `failloud checks`) with text / Markdown / JSON
  reports and a CI-friendly exit-code contract (0 pass, 1 fail, 2 tool error).
- Python API: `check_output`, `run_checks`, `run_single`, `CheckConfig`.
- MCP server (`failloud-mcp`) exposing every check as a tool, compatible
  with the 1.x and 2.x Python MCP SDKs.
- Worked examples: an output that commits all five failures, its corrected
  twin, and a JSON Schema for required-component enforcement.
- 68 tests, including a live MCP stdio end-to-end test.
