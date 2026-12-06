"""FL006 — unsupported_answer.

Catches RAG answers whose citations and numbers the retrieved sources do
not support: the answer *looks* grounded — it cites, it quotes figures —
while the sources it was given say no such thing, or were never retrieved
at all.

Origin: the recurring production complaint (10 independent public posts
by Nov 15, 2026, logged in the Career Company's Problem Watch) that a RAG
system "retrieves, cites, and the answer is still wrong". Retrieval is
checked by every dashboard; whether the answer is actually backed by what
was retrieved is checked by nobody. This check is that nobody.

What is verified — deterministically, like every FailLoud check:

1. Citation integrity: every citation — an entry in a ``citations`` list
   or an inline marker like ``[2]`` / ``[doc_a]`` in the answer — must
   resolve to a source that was actually retrieved. A citation pointing
   at nothing is fabricated, however confident it looks.
2. Cited-source emptiness: a cited source whose text is empty backs
   nothing.
3. Numeric support: every number stated in the answer must appear in
   the cited sources (or in all retrieved sources when the answer cites
   none specifically). Numbers are the part of an answer a reader
   repeats; they are also the part that can be checked exactly.

What is NOT claimed: semantic entailment. FailLoud does not judge
whether prose *follows* from a source — no model sits in the verdict
path. An answer can pass FL006 and still misread its sources; it cannot
pass while inventing citations or figures.
4. Claim-level support (0.8.0): the answer is split into claims, and
   each claim is judged against the passage it actually cites —
   supported / unsupported / contradicted / uncited. This catches what
   the first three layers cannot see: a citation that resolves to a
   real source whose passage carries none of the claim's substance
   (wrong span), a claim built from two versions of one document (or
   from figures split across two sources, or a figure bound to the
   wrong passage sentence), a claim resting on a superseded version
   while the newer version was also retrieved, a claim whose polarity
   flips its passage (negation dropped or added), a claim that drops
   an "only …" restriction, a claim that upgrades a stated limit to
   "unlimited", and — in an answer that cites elsewhere — a claim with
   no citation at all. All deterministic: term overlap, entity and
   number matching, version tokens, negation parity. Still no model.

What is still NOT claimed: full semantic entailment. A claim that
keeps its passage's vocabulary, numbers, polarity, and restrictions
while quietly changing its meaning can still pass; it cannot pass
while inventing citations or figures, citing the wrong span, or
merging versions.

Shape tolerance: the check activates only on RAG-shaped documents — an
answer string (``answer`` / ``final_answer`` / ``response``) together
with retrieved sources (``sources`` / ``retrieved`` / ``chunks`` /
``documents`` / ``context_documents`` / ``passages`` …), explicit
citations, or inline citation markers. Any other document is out of
scope and produces no findings.
"""

from __future__ import annotations

import re
from typing import Any

from ..models import CheckConfig, Finding, Severity
from ..util import iter_nodes, normalize_key

CHECK_ID = "FL006"
NAME = "unsupported_answer"
DESCRIPTION = (
    "A RAG answer whose citations do not resolve to retrieved sources, "
    "whose cited sources are empty, whose numbers appear in no source, "
    "or whose claims the cited passages do not support (wrong span, "
    "merged or superseded versions, flipped polarity, dropped "
    "restrictions, uncited claims)."
)

SOURCE_KEYS = {
    "sources",
    "retrieved",
    "retrievedsources",
    "retrievedchunks",
    "retrieveddocs",
    "retrieveddocuments",
    "chunks",
    "documents",
    "contextdocuments",
    "passages",
}
ANSWER_KEYS = {"answer", "finalanswer", "response"}
CITATION_KEYS = {"citations", "citation"}
SOURCE_ID_KEYS = ("id", "source_id", "doc_id", "ref", "key")
SOURCE_TEXT_KEYS = ("text", "content", "passage", "snippet", "body", "chunk")

# Inline citation marker: [2], [doc_a], [src-1] — a bracketed token with
# no spaces. Markdown links ([text](url)) are excluded by the caller.
_MARKER_RE = re.compile(r"\[([A-Za-z0-9][A-Za-z0-9_\-.]{0,31})\]")
# Numbers: 12 / 1,200 / 12.5 / 12.5% / $1,200 — commas and a leading
# currency sign are presentation, not value.
_NUMBER_RE = re.compile(r"\$?\d[\d,]*(?:\.\d+)?%?")


def _canonical_number(token: str) -> str | None:
    """Canonical form of a number token, so 1,200 / 1200 / 1200.0 match."""
    text = token.strip().lstrip("$").rstrip("%").replace(",", "")
    try:
        value = float(text)
    except ValueError:
        return None
    if value == int(value):
        return str(int(value))
    return str(value)


def _numbers_in(text: str) -> set[str]:
    found: set[str] = set()
    for match in _NUMBER_RE.finditer(text):
        canonical = _canonical_number(match.group(0))
        if canonical is not None:
            found.add(canonical)
    return found


def _source_text(entry: Any) -> str:
    """All text a source carries: its text fields, or the entry itself."""
    if isinstance(entry, str):
        return entry
    if isinstance(entry, dict):
        parts: list[str] = []
        for key in SOURCE_TEXT_KEYS:
            value = entry.get(key)
            if isinstance(value, str):
                parts.append(value)
        if parts:
            return "\n".join(parts)
        # No named text field: every string leaf is potential support.
        return "\n".join(
            str(value) for _path, value in iter_nodes(entry) if isinstance(value, str)
        )
    return ""


def _source_id(entry: Any, index: int) -> str:
    """A source's citable id: its explicit id, else its 1-based position."""
    if isinstance(entry, dict):
        lowered = {normalize_key(k): v for k, v in entry.items()}
        for key in SOURCE_ID_KEYS:
            value = lowered.get(normalize_key(key))
            if isinstance(value, (str, int)) and str(value).strip():
                return str(value).strip()
    return str(index + 1)


_YEAR_RE = re.compile(r"(?<![0-9])((?:19|20)\d{2})(?![0-9])")
_VERSION_NUM_RE = re.compile(r"(?:^|[^A-Za-z0-9])v(?:ersion)?[\s._-]?(\d+(?:\.\d+)?)", re.I)
_AGE_WORD_SCORES = (
    ("superseded", 0.0),
    ("archived", 0.0),
    ("legacy", 0.0),
    ("previous", 0.0),
    ("prior", 0.0),
    ("old", 0.0),
    ("revised", 1.0),
    ("updated", 1.0),
    ("new", 1.0),
    ("current", 1.0),
    ("latest", 1.0),
)


def _source_label(entry: Any) -> str:
    """The text a source is identified by: its id plus any title/name."""
    if isinstance(entry, dict):
        lowered = {normalize_key(k): v for k, v in entry.items()}
        parts: list[str] = []
        for key in ("id", "source_id", "doc_id", "ref", "key", "title", "name"):
            value = lowered.get(normalize_key(key))
            if isinstance(value, (str, int)) and str(value).strip():
                parts.append(str(value))
        return " ".join(parts)
    return ""


def _source_version(entry: Any) -> tuple[float | None, str | None]:
    """(comparable version score, raw token) from a source's label.

    Years outrank nothing in particular — scores are only ever compared
    between sources of the *same* document identity, where a corpus is
    consistent about how it versions. Age words ("old"/"current") score
    0.0 / 1.0 when no numeric token exists.
    """
    label = _source_label(entry)
    if not label:
        return None, None
    year = _YEAR_RE.search(label)
    if year:
        return float(year.group(1)), year.group(1)
    vnum = _VERSION_NUM_RE.search(label)
    if vnum:
        return float(vnum.group(1)), vnum.group(0).strip()
    lowered = label.lower()
    for word, score in _AGE_WORD_SCORES:
        if re.search(rf"(?:^|[^a-z]){word}(?:[^a-z]|$)", lowered):
            return score, word
    return None, None


def _source_identity(entry: Any) -> str | None:
    """Document identity with version markers stripped, so two versions
    of one document group together ("leave_policy_2023" and
    "leave_policy_2025" are both "leavepolicy")."""
    label = _source_label(entry)
    if not label:
        return None
    base = _YEAR_RE.sub(" ", label)
    base = _VERSION_NUM_RE.sub(" ", base)
    for word, _score in _AGE_WORD_SCORES:
        base = re.sub(rf"(?:^|[^a-z]){word}(?:[^a-z]|$)", " ", base.lower())
    base = re.sub(r"[^a-z0-9]", "", base.lower())
    return base or None


class _Source:
    def __init__(self, path: str, index: int, entry: Any) -> None:
        self.path = f"{path}[{index}]"
        self.ref = _source_id(entry, index)
        self.index_ref = str(index + 1)
        self.text = _source_text(entry)
        self.version, self.version_token = _source_version(entry)
        self.identity = _source_identity(entry)

    @property
    def refs(self) -> set[str]:
        return {self.ref, self.index_ref}


def _collect(doc: Any) -> tuple[list[_Source], list[tuple[str, str]], list[tuple[str, Any]]]:
    """(sources, answers, explicit citations) found anywhere in *doc*.

    Answers are ``(path, text)``; citations are ``(path, entries)``.
    """
    sources: list[_Source] = []
    answers: list[tuple[str, str]] = []
    citations: list[tuple[str, Any]] = []
    for path, value in iter_nodes(doc):
        key = normalize_key(path.rsplit(".", 1)[-1]) if path != "$" else ""
        if key in SOURCE_KEYS and isinstance(value, list):
            for index, entry in enumerate(value):
                sources.append(_Source(path, index, entry))
        elif key in ANSWER_KEYS and isinstance(value, str) and value.strip():
            answers.append((path, value))
        elif key in CITATION_KEYS and isinstance(value, list):
            citations.append((path, value))
    return sources, answers, citations


def _citation_ref(entry: Any) -> str | None:
    """The reference a citation entry points at, as a string."""
    if isinstance(entry, (str, int)) and str(entry).strip():
        return str(entry).strip()
    if isinstance(entry, dict):
        lowered = {normalize_key(k): v for k, v in entry.items()}
        for key in ("source_id", "id", "ref", "source", "index", "doc_id"):
            value = lowered.get(normalize_key(key))
            if isinstance(value, (str, int)) and str(value).strip():
                return str(value).strip()
    return None


def _inline_refs(answer: str) -> list[str]:
    refs: list[str] = []
    for match in _MARKER_RE.finditer(answer):
        # [text](url) is a Markdown link, not a citation.
        if answer[match.end() : match.end() + 1] == "(":
            continue
        refs.append(match.group(1))
    return refs


# ------------------------------------------------------------- claims
# Claim-level support (0.8.0). The answer is split into sentences, then
# into clauses on "; " and ", and " boundaries. A clause inherits its
# sentence's citations when it carries none of its own (a citation at
# the end of a sentence covers the sentence — the standard convention);
# a sentence with no citation at all, in an answer that cites elsewhere,
# is an uncited claim. Every technique below is deterministic.

_STOPWORDS = {
    "a", "an", "the", "is", "are", "was", "were", "be", "been", "being",
    "of", "to", "in", "on", "for", "with", "by", "at", "from", "and",
    "or", "but", "if", "then", "than", "that", "this", "these", "those",
    "it", "its", "as", "per", "into", "over", "under", "you", "your",
    "we", "our", "they", "their", "he", "she", "his", "her", "them",
    "us", "do", "does", "did", "have", "has", "had", "can", "could",
    "will", "would", "should", "may", "might", "must", "so", "such",
    "there", "here", "what", "when", "where", "which", "who", "how",
    "all", "any", "each", "every", "both", "more", "most", "other",
    "some", "only",  # "only" is a restriction marker, not substance
}
_NEGATION_CUES = {"not", "no", "never", "cannot"}
_WORD_RE = re.compile(r"[A-Za-z][A-Za-z0-9'\-]*")
_SUPPORT_THRESHOLD = 0.5
_UNLIMITED_WORDS = (
    "unlimited", "no limit", "unrestricted", "no cap",
    "at any time", "any time", "no deadline", "no time limit",
)


def _stem(token: str) -> str:
    t = token.lower().strip("'")
    if t.endswith("'s"):
        t = t[:-2]
    if len(t) > 4 and t.endswith("ies"):
        t = t[:-3] + "y"
    elif len(t) > 5 and t.endswith("ing"):
        t = t[:-3]
    elif len(t) > 4 and t.endswith("ed"):
        t = t[:-2]
    if len(t) > 3 and t.endswith("s") and not t.endswith("ss"):
        t = t[:-1]
    if len(t) > 3 and t.endswith("e"):
        t = t[:-1]
    return t


_MD_LINK_RE = re.compile(r"\[([^\]]*)\]\([^)]*\)")


def _plain(text: str) -> str:
    """Text with citation markers removed and Markdown links reduced
    to their link text — the words a reader actually reads."""
    return _MARKER_RE.sub(" ", _MD_LINK_RE.sub(r"\1", text))


def _content_terms(text: str) -> set[str]:
    terms: set[str] = set()
    for match in _WORD_RE.finditer(_plain(text)):
        word = match.group(0).lower()
        if word in _STOPWORDS or word in _NEGATION_CUES:
            continue
        stem = _stem(word)
        if len(stem) >= 3:
            terms.add(stem)
    return terms


def _proper_nouns(text: str) -> list[str]:
    """Capitalized words that are not the first word of the text —
    the named entities a claim is *about*."""
    found: list[str] = []
    for index, match in enumerate(_WORD_RE.finditer(_plain(text))):
        word = match.group(0)
        if index == 0:
            continue
        if len(word) >= 2 and word[0].isupper() and word != "I":
            found.append(word)
    return found


def _has_negation(text: str) -> bool:
    for match in _WORD_RE.finditer(_plain(text).lower()):
        word = match.group(0)
        if word in _NEGATION_CUES or word.endswith("n't"):
            return True
    return False


def _sentences(text: str) -> list[str]:
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]


def _clauses(sentence: str) -> list[str]:
    parts = re.split(r";\s+|,\s+and\s+", sentence)
    return [p.strip() for p in parts if p.strip()]


class _ClaimOutcome:
    def __init__(self, text: str) -> None:
        self.text = text
        self.verdict = "supported"
        self.findings: list[Finding] = []

    def flag(self, verdict: str, finding: Finding) -> None:
        priority = {"supported": 0, "uncited": 1, "unsupported": 2, "contradicted": 3}
        if priority[verdict] > priority[self.verdict]:
            self.verdict = verdict
        self.findings.append(finding)


def _analyze_claims(
    answer_path: str,
    answer: str,
    sources: list[_Source],
    by_ref: dict[str, _Source],
    explicit_sources: list[_Source],
) -> list[_ClaimOutcome]:
    outcomes: list[_ClaimOutcome] = []
    citing_mode = bool(_inline_refs(answer)) or bool(explicit_sources)

    def resolve(refs: list[str]) -> list[_Source]:
        pool: list[_Source] = []
        for ref in refs:
            source = by_ref.get(ref) or by_ref.get(ref.lower())
            if source is not None and source not in pool:
                pool.append(source)
        return pool

    for sentence in _sentences(answer):
        sentence_refs = _inline_refs(sentence)
        sentence_pool = resolve(sentence_refs)
        if not sentence_refs and not explicit_sources:
            # A sentence with no citation of its own. Only a defect when
            # the answer cites elsewhere (mixed mode) — the whole-answer
            # case is the existing no_citations warning.
            outcome = _ClaimOutcome(sentence)
            terms = _content_terms(sentence)
            if citing_mode and sources and (len(terms) >= 2 or _numbers_in(sentence)):
                outcome.flag(
                    "uncited",
                    Finding(
                        check_id=CHECK_ID,
                        code="uncited_claim",
                        severity=Severity.WARNING,
                        path=answer_path,
                        message=(
                            "Claim carries no citation while the answer "
                            "cites other claims — this claim cannot be "
                            f"traced to any retrieved source: {sentence!r}"
                        ),
                        detail={"claim": sentence, "verdict": "uncited"},
                    ),
                )
            outcomes.append(outcome)
            continue

        for clause in _clauses(sentence):
            outcome = _ClaimOutcome(clause)
            outcomes.append(outcome)
            clause_refs = _inline_refs(clause)
            pool = resolve(clause_refs) if clause_refs else (sentence_pool or explicit_sources)
            if clause_refs and not pool:
                continue  # fabricated citation — already reported globally
            if not pool:
                continue
            pool = [s for s in pool if s.text.strip()]
            if not pool:
                continue  # empty cited source — already reported globally

            terms = _content_terms(clause)
            numbers = _numbers_in(_plain(clause))

            # Number floor: a figure in no cited source is the global
            # unsupported_number finding's job; it still sets the verdict.
            pool_numbers: set[str] = set()
            for source in pool:
                pool_numbers |= _numbers_in(source.text)
            if numbers - pool_numbers:
                outside: set[str] = set()
                for source in sources:
                    if source not in pool:
                        outside |= _numbers_in(source.text)
                outcome.verdict = (
                    "contradicted" if (numbers - pool_numbers) & outside else "unsupported"
                )

            # Merged versions: one claim resting on two versions of the
            # same document is supported by neither version.
            versions_by_identity: dict[str, set[float]] = {}
            for source in pool:
                if source.identity is not None and source.version is not None:
                    versions_by_identity.setdefault(source.identity, set()).add(source.version)
            merged = [i for i, v in versions_by_identity.items() if len(v) > 1]
            if merged:
                outcome.flag(
                    "contradicted",
                    Finding(
                        check_id=CHECK_ID,
                        code="merged_versions",
                        severity=Severity.ERROR,
                        path=answer_path,
                        message=(
                            "Claim cites two different versions of the same "
                            "document — a statement merged from two versions "
                            f"is supported by neither: {clause!r}"
                        ),
                        detail={"claim": clause, "verdict": "contradicted",
                                "document": merged[0]},
                    ),
                )
                continue

            # Superseded source: the claim rests on an older version
            # while a newer version of the same document was retrieved
            # (and the claim does not name the older version itself).
            superseded: tuple[_Source, _Source] | None = None
            for source in pool:
                if source.identity is None or source.version is None:
                    continue
                for other in sources:
                    if (
                        other.identity == source.identity
                        and other.version is not None
                        and other.version > source.version
                        and other not in pool
                    ):
                        token = (source.version_token or "").lower()
                        if not token or token not in _plain(clause).lower():
                            superseded = (source, other)
                            break
                if superseded:
                    break
            if superseded:
                old, new = superseded
                outcome.flag(
                    "unsupported",
                    Finding(
                        check_id=CHECK_ID,
                        code="superseded_source",
                        severity=Severity.ERROR,
                        path=answer_path,
                        message=(
                            f"Claim rests on source {old.ref!r} (version "
                            f"{old.version_token}) while a newer version of "
                            f"the same document, {new.ref!r}, was also "
                            f"retrieved — the claim answers from a superseded "
                            f"document: {clause!r}"
                        ),
                        detail={"claim": clause, "verdict": "unsupported",
                                "cited": old.ref, "superseded_by": new.ref},
                    ),
                )
                continue

            # Cross-source merge: every figure is sourced, but no single
            # cited source carries them all — the claim binds figures
            # from different sources into one statement. (A compound
            # "… and …" sentence states separate facts and is exempt.)
            if (
                len(pool) >= 2
                and len(numbers) >= 2
                and numbers <= pool_numbers
                and not any(numbers <= _numbers_in(s.text) for s in pool)
                and not re.search(r"\band\b", clause.lower())
            ):
                outcome.flag(
                    "contradicted",
                    Finding(
                        check_id=CHECK_ID,
                        code="cross_source_merge",
                        severity=Severity.ERROR,
                        path=answer_path,
                        message=(
                            "Claim binds figures from different sources "
                            "into one statement — no single cited source "
                            f"supports the claim as stated: {clause!r}"
                        ),
                        detail={"claim": clause, "verdict": "contradicted",
                                "numbers": sorted(numbers, key=float)},
                    ),
                )
                continue

            # Term support: does the cited passage carry the claim's
            # substance at all? (The wrong-span failure.)
            union_text = "\n".join(s.text for s in pool)
            union_terms = _content_terms(union_text)
            ratio = len(terms & union_terms) / len(terms) if terms else 1.0
            proper_missing = [
                name for name in _proper_nouns(clause)
                if name.lower() not in union_text.lower()
            ]
            if (len(terms) >= 2 and ratio < _SUPPORT_THRESHOLD) or len(proper_missing) >= 2:
                outcome.flag(
                    "unsupported",
                    Finding(
                        check_id=CHECK_ID,
                        code="unsupported_claim",
                        severity=Severity.ERROR,
                        path=answer_path,
                        message=(
                            "The passage this claim cites does not carry "
                            "the claim's substance — "
                            + (
                                f"only {len(terms & union_terms)} of the "
                                f"claim's {len(terms)} key terms appear in it"
                                if len(terms) >= 2 and ratio < _SUPPORT_THRESHOLD
                                else "the claim names "
                                + ", ".join(repr(n) for n in proper_missing)
                                + ", which appear in no cited passage"
                            )
                            + f": {clause!r}"
                        ),
                        detail={"claim": clause, "verdict": "unsupported",
                                "shared_terms": len(terms & union_terms),
                                "claim_terms": len(terms)},
                    ),
                )
                continue

            # The claim is term-supported. Deeper deterministic checks
            # against its best-matching passage sentence.
            pool_sentences = [
                s for source in pool for s in _sentences(source.text) if s.strip()
            ]
            if not pool_sentences:
                continue
            best = max(pool_sentences, key=lambda s: len(terms & _content_terms(s)))
            best_terms = _content_terms(best)

            # Figure bound to the wrong context: the claim's number
            # lives in one passage sentence, but the claim's words match
            # a different sentence that carries a different figure.
            figure_context_flagged = False
            for number in sorted(numbers & pool_numbers, key=float):
                with_number = [s for s in pool_sentences if number in _numbers_in(s)]
                if not with_number or not terms:
                    continue
                own_best = max(len(terms & _content_terms(s)) for s in with_number)
                own_ratio = own_best / len(terms)
                for other_sentence in pool_sentences:
                    if other_sentence in with_number:
                        continue
                    other_numbers = _numbers_in(other_sentence)
                    other_ratio = len(terms & _content_terms(other_sentence)) / len(terms)
                    if other_numbers and own_ratio <= 0.5 and other_ratio - own_ratio >= 0.34:
                        outcome.flag(
                            "contradicted",
                            Finding(
                                check_id=CHECK_ID,
                                code="contradicted_claim",
                                severity=Severity.ERROR,
                                path=answer_path,
                                message=(
                                    f"Claim attaches the figure {number} to "
                                    "a context its passage states with a "
                                    "different figure — the passage sentence "
                                    f"carrying {number} is about something "
                                    f"else: {clause!r}"
                                ),
                                detail={"claim": clause, "verdict": "contradicted",
                                        "number": number, "reason": "figure_context"},
                            ),
                        )
                        figure_context_flagged = True
                        break
                else:
                    continue
                break

            # Term–figure binding: with a single figure in play, a
            # claim term the passage only ever binds to a *different*
            # figure means the claim mis-binds its context (the passage
            # pairs "resolution" with 2 days; the claim pairs it with 4
            # hours). Compound multi-figure claims are exempt — each
            # figure there is checked against its own clause's pool.
            if len(numbers) == 1 and not figure_context_flagged:
                (single_number,) = tuple(numbers)
                if single_number in pool_numbers:
                    for term in sorted(terms):
                        sents_with_term = [
                            s for s in pool_sentences if term in _content_terms(s)
                        ]
                        if not sents_with_term:
                            continue
                        if any(single_number in _numbers_in(s) for s in sents_with_term):
                            continue
                        if any(_numbers_in(s) - {single_number} for s in sents_with_term):
                            outcome.flag(
                                "contradicted",
                                Finding(
                                    check_id=CHECK_ID,
                                    code="contradicted_claim",
                                    severity=Severity.ERROR,
                                    path=answer_path,
                                    message=(
                                        f"Claim binds {term!r} to the figure "
                                        f"{single_number}, but the cited "
                                        "passage only ever pairs it with a "
                                        f"different figure: {clause!r}"
                                    ),
                                    detail={"claim": clause, "verdict": "contradicted",
                                            "number": single_number,
                                            "reason": "figure_context", "term": term},
                                ),
                            )
                            break

            # Negation parity: the claim flips its passage's polarity.
            if terms and (terms & best_terms) and _has_negation(clause) != _has_negation(best):
                outcome.flag(
                    "contradicted",
                    Finding(
                        check_id=CHECK_ID,
                        code="contradicted_claim",
                        severity=Severity.ERROR,
                        path=answer_path,
                        message=(
                            "Claim reverses the polarity of the passage it "
                            "cites — the passage "
                            + ("negates" if _has_negation(best) else "affirms")
                            + f" what the claim "
                            + ("affirms" if _has_negation(best) else "negates")
                            + f": {clause!r}"
                        ),
                        detail={"claim": clause, "verdict": "contradicted",
                                "reason": "negation"},
                    ),
                )

            # Dropped restriction: the passage restricts with "only …"
            # to a named entity the claim never mentions.
            if re.search(r"\bonly\b", best.lower()):
                missing_entities = [
                    name for name in _proper_nouns(best)
                    if name.lower() not in clause.lower()
                ]
                if missing_entities:
                    outcome.flag(
                        "unsupported",
                        Finding(
                            check_id=CHECK_ID,
                            code="unsupported_claim",
                            severity=Severity.ERROR,
                            path=answer_path,
                            message=(
                                "Claim drops the passage's restriction — "
                                "the passage limits this to "
                                + ", ".join(repr(n) for n in missing_entities)
                                + f", the claim does not: {clause!r}"
                            ),
                            detail={"claim": clause, "verdict": "unsupported",
                                    "reason": "restriction_dropped",
                                    "restricted_to": missing_entities},
                        ),
                    )

            # Stated limit upgraded to "unlimited".
            lowered = clause.lower()
            if any(word in lowered for word in _UNLIMITED_WORDS) and _numbers_in(best):
                outcome.flag(
                    "contradicted",
                    Finding(
                        check_id=CHECK_ID,
                        code="contradicted_claim",
                        severity=Severity.ERROR,
                        path=answer_path,
                        message=(
                            "Claim states the limit is unlimited while the "
                            "passage it cites states a specific limit: "
                            f"{clause!r}"
                        ),
                        detail={"claim": clause, "verdict": "contradicted",
                                "reason": "quantifier"},
                    ),
                )

    return outcomes


def claim_verdicts(doc: Any) -> list[dict[str, Any]]:
    """Per-claim verdicts for a RAG-shaped document.

    Returns one entry per claim in every answer: the claim text, its
    verdict (``supported`` / ``unsupported`` / ``contradicted`` /
    ``uncited``), the JSON path of the answer, and the citations the
    claim carries. Deterministic — the same analysis FL006 runs.
    """
    verdicts: list[dict[str, Any]] = []
    if not isinstance(doc, (dict, list)):
        return verdicts
    sources, answers, citation_blocks = _collect(doc)
    by_ref: dict[str, _Source] = {}
    for source in sources:
        for ref in source.refs:
            by_ref.setdefault(ref, source)
            by_ref.setdefault(ref.lower(), source)
    explicit_sources: list[_Source] = []
    for _path, entries in citation_blocks:
        for entry in entries:
            ref = _citation_ref(entry)
            if ref is not None:
                source = by_ref.get(ref) or by_ref.get(ref.lower())
                if source is not None and source not in explicit_sources:
                    explicit_sources.append(source)
    for answer_path, answer in answers:
        for outcome in _analyze_claims(answer_path, answer, sources, by_ref, explicit_sources):
            verdicts.append(
                {
                    "path": answer_path,
                    "claim": outcome.text,
                    "verdict": outcome.verdict,
                    "citations": _inline_refs(outcome.text),
                }
            )
    return verdicts


def check(doc: Any, config: CheckConfig) -> list[Finding]:
    findings: list[Finding] = []
    if not isinstance(doc, (dict, list)):
        return findings

    sources, answers, citation_blocks = _collect(doc)
    if not answers:
        return findings

    by_ref: dict[str, _Source] = {}
    for source in sources:
        for ref in source.refs:
            by_ref.setdefault(ref, source)
            by_ref.setdefault(ref.lower(), source)

    # Explicit citations resolve once, globally — they belong to the doc.
    explicit_refs: list[tuple[str, str]] = []  # (citations path, ref)
    for path, entries in citation_blocks:
        for entry in entries:
            ref = _citation_ref(entry)
            if ref is not None:
                explicit_refs.append((path, ref))

    for path, ref in explicit_refs:
        if ref not in by_ref and ref.lower() not in by_ref:
            findings.append(
                Finding(
                    check_id=CHECK_ID,
                    code="fabricated_citation",
                    severity=Severity.ERROR,
                    path=path,
                    message=(
                        f"Citation {ref!r} does not resolve to any retrieved "
                        "source — the answer cites a source that was never "
                        "retrieved."
                    ),
                    detail={"citation": ref},
                )
            )

    for answer_path, answer in answers:
        markers = _inline_refs(answer)
        cited: list[_Source] = []
        seen_cited: set[int] = set()

        def _cite(source: _Source | None) -> None:
            if source is not None and id(source) not in seen_cited:
                seen_cited.add(id(source))
                cited.append(source)

        unresolved: list[str] = []
        for ref in markers:
            source = by_ref.get(ref) or by_ref.get(ref.lower())
            if source is None:
                unresolved.append(ref)
            else:
                _cite(source)
        for _path, ref in explicit_refs:
            _cite(by_ref.get(ref) or by_ref.get(ref.lower()))

        for ref in dict.fromkeys(unresolved):
            findings.append(
                Finding(
                    check_id=CHECK_ID,
                    code="fabricated_citation",
                    severity=Severity.ERROR,
                    path=answer_path,
                    message=(
                        f"Citation [{ref}] does not resolve to any retrieved "
                        "source — the answer cites a source that was never "
                        "retrieved."
                    ),
                    detail={"citation": ref},
                )
            )

        for source in cited:
            if not source.text.strip():
                findings.append(
                    Finding(
                        check_id=CHECK_ID,
                        code="empty_cited_source",
                        severity=Severity.ERROR,
                        path=source.path,
                        message=(
                            f"Cited source {source.ref!r} carries no text — "
                            "a citation to an empty source backs nothing."
                        ),
                        detail={"citation": source.ref},
                    )
                )

        # Numeric support: numbers in the answer must appear in the
        # cited sources — or in every retrieved source pool when the
        # answer cites nothing specifically.
        support_pool = cited if cited else sources
        if support_pool:
            supported: set[str] = set()
            for source in support_pool:
                supported |= _numbers_in(source.text)
            answer_text = _MARKER_RE.sub("", answer)
            for number in sorted(_numbers_in(answer_text) - supported, key=float):
                findings.append(
                    Finding(
                        check_id=CHECK_ID,
                        code="unsupported_number",
                        severity=Severity.ERROR,
                        path=answer_path,
                        message=(
                            f"Answer states the number {number} but it "
                            "appears in no "
                            + ("cited source" if cited else "retrieved source")
                            + " — a figure the sources do not support."
                        ),
                        detail={
                            "number": number,
                            "claim_verdict": (
                                "contradicted"
                                if number
                                in {
                                    n
                                    for s in sources
                                    if s not in support_pool
                                    for n in _numbers_in(s.text)
                                }
                                else "unsupported"
                            ),
                        },
                    )
                )
        elif markers or explicit_refs:
            # Citations exist but no source was retrieved at all: the
            # unresolved findings above already name them; numbers have
            # no pool to check against.
            pass

        if sources and not markers and not explicit_refs:
            findings.append(
                Finding(
                    check_id=CHECK_ID,
                    code="no_citations",
                    severity=Severity.WARNING,
                    path=answer_path,
                    message=(
                        "Answer cites none of the retrieved sources — its "
                        "claims cannot be traced to what was retrieved."
                    ),
                    detail={"sources_available": len(sources)},
                )
            )

        # Claim-level support (0.8.0): judge each claim against the
        # passage it actually cites.
        explicit_sources: list[_Source] = []
        for _path, ref in explicit_refs:
            source = by_ref.get(ref) or by_ref.get(ref.lower())
            if source is not None and source not in explicit_sources:
                explicit_sources.append(source)
        for outcome in _analyze_claims(
            answer_path, answer, sources, by_ref, explicit_sources
        ):
            findings.extend(outcome.findings)

    return findings
