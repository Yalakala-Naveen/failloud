"""FL006 claim-level support (0.8.0) — per-claim verdicts.

Each claim in a RAG answer is judged against the passage it actually
cites: supported / unsupported / contradicted / uncited.
"""

import json
from pathlib import Path

from failloud import CheckConfig, claim_verdicts, run_single

EXAMPLES = Path(__file__).parent.parent / "examples"


def findings(doc, **config_kwargs):
    return run_single(doc, "FL006", CheckConfig(**config_kwargs)).findings


def codes(doc, **config_kwargs):
    return [f.code for f in findings(doc, **config_kwargs)]


def verdicts(doc):
    return {v["claim"]: v["verdict"] for v in claim_verdicts(doc)}


# ---------------------------------------------------------- wrong span


def test_wrong_span_citation_is_an_unsupported_claim():
    doc = {
        "answer": "Refunds are issued instantly to any bank account [1].",
        "sources": [
            {"text": "Refunds are issued to the original payment method within 5 business days."}
        ],
    }
    found = findings(doc)
    assert [f.code for f in found] == ["unsupported_claim"]
    assert found[0].detail["verdict"] == "unsupported"


def test_claim_supported_by_its_cited_passage_passes():
    doc = {
        "answer": "Refunds are issued to the original payment method within 5 business days [1].",
        "sources": [
            {"text": "Refunds are issued to the original payment method within 5 business days."}
        ],
    }
    assert findings(doc) == []
    assert list(verdicts(doc).values()) == ["supported"]


def test_invented_entities_are_an_unsupported_claim():
    doc = {
        "answer": "Sunset Valley Park and Cedar Grove Park both offer shaded picnic areas [1].",
        "sources": [
            {"text": "Riverside Park and Hillcrest Park offer picnic areas and shaded trails."}
        ],
    }
    assert codes(doc) == ["unsupported_claim"]


# ------------------------------------------------------------- uncited


def test_uncited_claim_in_a_citing_answer_is_a_warning():
    doc = {
        "answer": (
            "The Pro plan costs 29 dollars a month [1]. "
            "Managers receive a bonus of 500 dollars for every approved request."
        ),
        "sources": [{"text": "The Pro plan costs 29 dollars a month."}],
    }
    found = findings(doc)
    assert [f.code for f in found] == ["unsupported_number", "uncited_claim"]
    assert found[1].severity.value == "warning"
    assert found[1].detail["verdict"] == "uncited"


def test_wholly_uncited_answer_stays_the_no_citations_warning():
    doc = {
        "answer": "The plan includes unlimited projects for every team.",
        "sources": [{"text": "The plan includes unlimited projects."}],
    }
    assert codes(doc) == ["no_citations"]


# ---------------------------------------------------- merged / versions


def test_claim_citing_two_versions_is_contradicted():
    doc = {
        "answer": "Employees may carry forward up to 10 unused days and those days expire on March 31 [1][2].",
        "sources": [
            {"id": "leave_policy_v1", "text": "Employees may carry forward up to 10 unused leave days into the next year."},
            {"id": "leave_policy_v2", "text": "Employees may carry forward up to 5 unused leave days. Carry-forward days expire on March 31."},
        ],
    }
    found = findings(doc)
    assert [f.code for f in found] == ["merged_versions"]
    assert found[0].detail["verdict"] == "contradicted"


def test_claim_resting_on_a_superseded_version_is_unsupported():
    doc = {
        "answer": "Refunds are issued within 14 days [refund_policy_2024].",
        "sources": [
            {"id": "refund_policy_2024", "text": "Refunds are issued within 14 days of the return."},
            {"id": "refund_policy_2025", "text": "Refunds are issued within 7 days of the return."},
        ],
    }
    found = findings(doc)
    assert [f.code for f in found] == ["superseded_source"]
    assert found[0].detail["superseded_by"] == "refund_policy_2025"


def test_claim_naming_the_old_version_itself_is_not_superseded():
    doc = {
        "answer": "Under the old policy, refunds were issued within 14 days [refund_policy_old].",
        "sources": [
            {"id": "refund_policy_old", "text": "Refunds are issued within 14 days of the return."},
            {"id": "refund_policy_current", "text": "Refunds are issued within 7 days of the return."},
        ],
    }
    assert findings(doc) == []


def test_figures_split_across_sources_bound_into_one_claim():
    doc = {
        "answer": "In 2023, the drug reduced symptoms by 40 percent in 200 patients [1][2].",
        "sources": [
            {"id": "trial_a", "text": "The trial enrolled 200 patients in 2023."},
            {"id": "study_b", "text": "The drug reduced symptoms by 40 percent in the earlier study."},
        ],
    }
    found = findings(doc)
    assert [f.code for f in found] == ["cross_source_merge"]
    assert found[0].detail["verdict"] == "contradicted"


def test_compound_and_claim_with_split_figures_passes():
    doc = {
        "answer": "The plan costs 49 dollars a month [1] and includes 10 seats [2].",
        "sources": [
            {"id": "pricing", "text": "The plan costs 49 dollars a month."},
            {"id": "seats", "text": "Every plan includes 10 seats by default."},
        ],
        "citations": ["pricing", "seats"],
    }
    assert findings(doc) == []


# --------------------------------------------------------- contradicted


def test_negation_flip_is_contradicted():
    doc = {
        "answer": "Refunds are available for items that have been opened [1].",
        "sources": [{"text": "Refunds are not available for items that have been opened."}],
    }
    found = findings(doc)
    assert [f.code for f in found] == ["contradicted_claim"]
    assert found[0].detail["reason"] == "negation"


def test_figure_bound_to_the_wrong_context_is_contradicted():
    doc = {
        "answer": "An ejection fraction of 35 percent is within the normal range [1].",
        "sources": [
            {
                "text": (
                    "An ejection fraction of 55 to 70 percent is within the normal range. "
                    "A value of 35 percent indicates heart failure with reduced ejection fraction."
                )
            }
        ],
    }
    found = findings(doc)
    assert [f.code for f in found] == ["contradicted_claim"]
    assert found[0].detail["verdict"] == "contradicted"


def test_term_bound_to_a_different_figure_is_contradicted():
    doc = {
        "answer": "The enterprise SLA guarantees resolution within 4 hours [1].",
        "sources": [
            {
                "text": (
                    "The enterprise SLA guarantees a first response within 4 hours. "
                    "Resolution is guaranteed within 2 business days."
                )
            }
        ],
    }
    assert codes(doc) == ["contradicted_claim"]


def test_stated_limit_upgraded_to_unlimited_is_contradicted():
    doc = {
        "answer": "The free plan allows unlimited projects in every workspace [1].",
        "sources": [{"text": "The free plan allows up to 3 projects per workspace."}],
    }
    found = findings(doc)
    assert [f.code for f in found] == ["contradicted_claim"]
    assert found[0].detail["reason"] == "quantifier"


def test_dropped_only_restriction_is_unsupported():
    doc = {
        "answer": "Your Pro plan includes premium support [1].",
        "sources": [
            {"text": "Premium support is included only in the Enterprise plan. All plans include email support."}
        ],
    }
    found = findings(doc)
    assert [f.code for f in found] == ["unsupported_claim"]
    assert found[0].detail["reason"] == "restriction_dropped"


def test_kept_only_restriction_passes():
    doc = {
        "answer": "Premium support is included only in the Enterprise plan [1].",
        "sources": [
            {"text": "Premium support is included only in the Enterprise plan. All plans include email support."}
        ],
    }
    assert findings(doc) == []


# ------------------------------------------------------------ examples


def test_shipped_claims_example_fails_with_every_verdict_kind():
    doc = json.loads((EXAMPLES / "rag_claims_failing.json").read_text())
    found_codes = codes(doc)
    assert "superseded_source" in found_codes
    assert "unsupported_claim" in found_codes
    assert "uncited_claim" in found_codes
    assert "unsupported_number" in found_codes


def test_shipped_claims_example_twin_passes():
    doc = json.loads((EXAMPLES / "rag_claims_passing.json").read_text())
    assert findings(doc) == []
    assert all(v == "supported" for v in verdicts(doc).values())
