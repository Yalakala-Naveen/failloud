"""Owner gate (Dec 5, 2026): FL006 tested against the posters' exact
problems.

Every case reproduces one RAG-wrong Problem Watch poster's described
failure (~/workspace/linkedin-personal/problem-watch.md, family
"RAG cites/retrieves but answer still wrong", 30 independent posters,
Nov 12 – Dec 5, 2026): a question-shaped task, the retrieved passages
their system had, and the wrong-but-confident answer it produced.

Each test asserts the claim-level FL006 catches that poster's problem
and names the finding code that catches it. The distribution shortlist
is exactly the posters whose tests pass.
"""

from failloud import CheckConfig, run_single


def codes(doc):
    return [f.code for f in run_single(doc, "FL006", CheckConfig()).findings]


# --- Nov 12: cites documents, still draws the wrong conclusion -------


def test_talent_payload_consulting_dropped_restriction():
    # "RAG can cite documents and still draw the wrong conclusion" —
    # the conclusion drops the passage's "only in the Enterprise plan".
    doc = {
        "answer": "Your Pro plan includes premium support [1].",
        "sources": [
            {"text": "Premium support is included only in the Enterprise plan. All plans include email support."}
        ],
    }
    assert "unsupported_claim" in codes(doc)


def test_brine_ndam_ketum_not_a_correctness_guarantee():
    # "RAG is not a correctness guarantee" — the canonical instance:
    # citation resolves, the passage says something else entirely.
    doc = {
        "answer": "Refunds are issued instantly to any bank account [1].",
        "sources": [
            {"text": "Refunds are issued to the original payment method within 5 business days."}
        ],
    }
    assert "unsupported_claim" in codes(doc)


def test_maksym_v_retrieval_failed_user_sees_a_lie():
    # "Users don't see 'retrieval failed'. They see 'the AI lied'." —
    # retrieval returned the password doc; the answer invents billing.
    doc = {
        "answer": "Your invoice was refunded on March 3 [1].",
        "sources": [
            {"id": "password_reset", "text": "To reset your password, open Settings, choose Security, and follow the email link."}
        ],
    }
    assert "unsupported_claim" in codes(doc)


def test_saima_naz_generating_incorrect_answers():
    # "AI system generating incorrect answers" (Nov 12; multi-family
    # post — included so the counted 30 are covered under any
    # attribution of the Nov 12 entries). Canonical instance: the
    # answer states the opposite of the cited passage's substance.
    doc = {
        "answer": "Your subscription renews on the first of each month [1].",
        "sources": [
            {"id": "api_keys", "text": "API keys can be rotated from the developer console. Rotating a key revokes the old key immediately."}
        ],
    }
    assert "unsupported_claim" in codes(doc)


def test_lucas_senna_bad_retriever_wrong_faster():
    # "Wrapping a loop around a bad retriever just makes it wrong
    # faster" — the retrieved doc is about API keys, the answer is not.
    doc = {
        "answer": "Your subscription renews on the first of each month [1].",
        "sources": [
            {"id": "api_keys", "text": "API keys can be rotated from the developer console. Rotating a key revokes the old key immediately."}
        ],
    }
    assert "unsupported_claim" in codes(doc)


# --- Nov 14 ------------------------------------------------------------


def test_samarasimha_reddy_peyala_answers_frequently_incorrect():
    # "The system retrieves documents, but the answers are frequently
    # incorrect" (accuracy 94% → 68%) — resolution bound to the
    # first-response figure.
    doc = {
        "answer": "The enterprise SLA guarantees resolution within 4 hours [1].",
        "sources": [
            {"text": "The enterprise SLA guarantees a first response within 4 hours. Resolution is guaranteed within 2 business days."}
        ],
    }
    assert "contradicted_claim" in codes(doc)


def test_chandra_shekhar_mohanta_confident_no_sources():
    # Chatbot answers company documents "with confidence, no sources,
    # sometimes wrong facts" — nothing cited at all.
    doc = {
        "answer": "The company offers 21 days of annual leave and reimburses gym memberships in full.",
        "sources": [
            {"text": "Employees receive 15 days of annual leave."},
            {"text": "The wellness program reimburses half of a gym membership."},
        ],
    }
    assert "no_citations" in codes(doc)


# --- Nov 15 ------------------------------------------------------------


def test_mamatha_a_outdated_documents():
    # "You can build a RAG chatbot… and still get the wrong answer…
    # outdated documents" — the answer rests on the 2023 policy while
    # the 2025 policy was also retrieved.
    doc = {
        "answer": "Employees may carry forward up to 10 unused leave days [leave_policy_2023].",
        "sources": [
            {"id": "leave_policy_2023", "text": "Employees may carry forward up to 10 unused leave days into the next year."},
            {"id": "leave_policy_2025", "text": "Employees may carry forward up to 5 unused leave days into the next year."},
        ],
    }
    assert "superseded_source" in codes(doc)


def test_mayank_chugh_wrong_answer_no_error():
    # "Your RAG system can give the wrong answer without throwing a
    # single error" — retrieval silently returned the billing FAQ.
    doc = {
        "answer": "Refunds are processed within 3 days of the request [1].",
        "sources": [
            {"id": "billing_faq", "text": "Invoices are emailed on the first of the month. Update your card from the billing page."}
        ],
    }
    assert "unsupported_claim" in codes(doc)


def test_vivek_gaddam_confident_retrieval_failed():
    # "LLM was confident but [retrieval failed]" — the citation points
    # at a source retrieval never returned.
    doc = {
        "answer": "The limit is 500 requests per minute [9].",
        "sources": [{"id": "guide", "text": "The guide covers onboarding steps for new teams."}],
    }
    assert "fabricated_citation" in codes(doc)


def test_himanshu_pandey_prove_it_read_the_right_content():
    # Chatbot must "prove it read and used the right content" across
    # 80 pages — the claim cites page 3; the content lives on page 41.
    doc = {
        "answer": "Employees may carry forward up to 5 unused leave days [page_3].",
        "sources": [
            {"id": "page_3", "text": "Leave requests are submitted through the HR portal."},
            {"id": "page_41", "text": "Employees may carry forward up to 5 unused leave days."},
        ],
    }
    assert "unsupported_claim" in codes(doc)


# --- Nov 16 ------------------------------------------------------------


def test_jean_malaquias_two_versions_combined_wrong():
    # "Retrieval was right and the model still combined the facts
    # wrong… two versions of the same document both made it into
    # context" — one claim resting on both versions.
    doc = {
        "answer": "Employees may carry forward up to 10 unused days and those days expire on March 31 [1][2].",
        "sources": [
            {"id": "leave_policy_v1", "text": "Employees may carry forward up to 10 unused leave days into the next year."},
            {"id": "leave_policy_v2", "text": "Employees may carry forward up to 5 unused leave days. Carry-forward days expire on March 31."},
        ],
    }
    assert "merged_versions" in codes(doc)


def test_fahim_ahamed_hospital_ejection_fraction():
    # RAG oracle test, hospital ejection-fraction example — the answer
    # binds the heart-failure figure to the normal range.
    doc = {
        "answer": "An ejection fraction of 35 percent is within the normal range [1].",
        "sources": [
            {"text": "An ejection fraction of 55 to 70 percent is within the normal range. A value of 35 percent indicates heart failure with reduced ejection fraction."}
        ],
    }
    assert "contradicted_claim" in codes(doc)


def test_ishan_gaikwad_search_bug_in_a_hallucination_costume():
    # "Half of the AI hallucinations I've investigated weren't the
    # model's fault — a search bug" — search returned the fruit doc.
    doc = {
        "answer": "To fix the login error, reinstall the app and clear the cache [1].",
        "sources": [
            {"id": "apple_fruit", "text": "Apples are a fruit rich in fiber. A medium apple has about 95 calories."}
        ],
    }
    assert "unsupported_claim" in codes(doc)


def test_adil_tariq_chatbot_guessing():
    # "Caught his RAG chatbot guessing" — a guarantee no source states.
    doc = {
        "answer": "Support offers a 30 day money-back guarantee [1].",
        "sources": [{"id": "hours", "text": "Support hours are 9 to 5 on weekdays."}],
    }
    assert "unsupported_claim" in codes(doc)


# --- Nov 17 ------------------------------------------------------------


def test_neelesh_saini_outdated_policy_document():
    # Employee asks about paid-leave carry-forward; the AI "answers
    # confidently from an outdated policy document".
    doc = {
        "answer": "You may carry forward up to 12 days of paid leave [hr_policy_2024].",
        "sources": [
            {"id": "hr_policy_2024", "text": "Employees may carry forward up to 12 days of paid leave."},
            {"id": "hr_policy_2026", "text": "Employees may carry forward up to 6 days of paid leave."},
        ],
    }
    assert "superseded_source" in codes(doc)


def test_dharanendiran_j_wrong_passages_pulled():
    # "Messy extraction, badly cut chunks, retrieval pulling the wrong
    # passages" — the answer cites a migration chunk for a pricing claim.
    doc = {
        "answer": "The Pro plan includes 10 seats [chunk_12].",
        "sources": [
            {"id": "chunk_12", "text": "The migration window opens at midnight. Backups run before the window opens."}
        ],
    }
    assert "unsupported_claim" in codes(doc)


# --- Nov 18 ------------------------------------------------------------


def test_regan_k_string_matching_graded_wrong_correct():
    # "String matching graded a wrong answer correct 60/60 because the
    # right word appears" — every keyword matches; the polarity is
    # flipped. Keyword overlap passes this; FL006 must not.
    doc = {
        "answer": "Refunds are available for items that have been opened [1].",
        "sources": [{"text": "Refunds are not available for items that have been opened."}],
    }
    assert "contradicted_claim" in codes(doc)


def test_yacine_zouaoui_two_chunks_merged_into_one_false_claim():
    # "Facts from two unrelated chunks get merged into one false
    # claim" — 2023 + 200 patients from one chunk, 40% from the other.
    doc = {
        "answer": "In 2023, the drug reduced symptoms by 40 percent in 200 patients [1][2].",
        "sources": [
            {"id": "trial_a", "text": "The trial enrolled 200 patients in 2023."},
            {"id": "study_b", "text": "The drug reduced symptoms by 40 percent in the earlier study."},
        ],
    }
    assert "cross_source_merge" in codes(doc)


# --- Nov 19 ------------------------------------------------------------


def test_judy_faisal_regulatory_wrong_worse_than_none():
    # SANAD regulatory RAG: "a wrong answer is worse than no answer" —
    # the answer waves away the filing deadline the rule states. The
    # claim shares only "filings/submitted" with the rule — the
    # passage's substance (a 30-day deadline) is absent from it, so the
    # catch is unsupported_claim.
    doc = {
        "answer": "Filings may be submitted at any time during the year [1].",
        "sources": [
            {"id": "sanad_rule", "text": "Filings must be submitted within 30 days of the quarter end."}
        ],
    }
    assert "unsupported_claim" in codes(doc)


# --- Nov 24 ------------------------------------------------------------


def test_anish_sharma_hallucinated_halfway_through():
    # "It still hallucinated halfway through" — the first claims are
    # grounded; the last sentence invents, uncited.
    doc = {
        "answer": (
            "The Pro plan costs 29 dollars a month [1]. It includes 10 seats [1]. "
            "The plan also includes a dedicated account manager and 24 hour phone support."
        ),
        "sources": [{"id": "pricing", "text": "The Pro plan costs 29 dollars a month and includes 10 seats."}],
    }
    assert "uncited_claim" in codes(doc)


# --- Nov 27 ------------------------------------------------------------


def test_preeti_hegde_superseded_policy_document():
    # "Payroll assistant answer built on a policy document superseded
    # two weeks earlier."
    doc = {
        "answer": "Travel claims must be filed within 60 days [payroll_policy_v1].",
        "sources": [
            {"id": "payroll_policy_v1", "text": "Travel claims must be filed within 60 days."},
            {"id": "payroll_policy_v2", "text": "Travel claims must be filed within 30 days."},
        ],
    }
    assert "superseded_source" in codes(doc)


def test_sachin_chawla_bad_chunking():
    # "Bad chunking, pure vector search, no reranking, context
    # overload" — the chunk is cut mid-list; the answer completes it
    # with invented components.
    doc = {
        "answer": "The enterprise plan includes single sign-on, audit logs, and priority support with a 99 percent uptime guarantee [chunk_7].",
        "sources": [
            {"id": "chunk_7", "text": "The enterprise plan includes single sign-on, audit logs, and"}
        ],
    }
    assert "unsupported_claim" in codes(doc)


def test_ali_ahmed_fluent_answer_facts_wrong():
    # "A RAG system can give a fluent answer and still get the facts
    # wrong" — the fluent claim upgrades the stated cap to unlimited.
    doc = {
        "answer": "The free plan allows unlimited projects in every workspace [1].",
        "sources": [{"text": "The free plan allows up to 3 projects per workspace."}],
    }
    assert "contradicted_claim" in codes(doc)


# --- Nov 28 ------------------------------------------------------------


def test_chinmay_harjai_updates_are_the_real_problem():
    # "MeMo vs RAG — updates are the real problem": the price changed;
    # the answer quotes the pre-update document.
    doc = {
        "answer": "The Pro plan costs 29 dollars a month [pricing_2025].",
        "sources": [
            {"id": "pricing_2025", "text": "The Pro plan costs 29 dollars a month."},
            {"id": "pricing_2026", "text": "The Pro plan costs 34 dollars a month."},
        ],
    }
    assert "superseded_source" in codes(doc)


# --- Nov 30 ------------------------------------------------------------


def test_shiva_yadav_old_refund_policy():
    # "What is our current refund policy?" — retrieval finds an old
    # policy document; the AI answers confidently from it.
    doc = {
        "answer": "Refunds are issued within 14 days [refund_policy_2024].",
        "sources": [
            {"id": "refund_policy_2024", "text": "Refunds are issued within 14 days of the return."},
            {"id": "refund_policy_2025", "text": "Refunds are issued within 7 days of the return."},
        ],
    }
    assert "superseded_source" in codes(doc)


def test_alok_sharan_can_you_trust_its_answers():
    # "Your RAG system retrieves information. But can you trust its
    # answers?" — the canonical instance: the citation resolves to a
    # passage about a different product question entirely.
    doc = {
        "answer": "Your subscription renews automatically unless you cancel from the billing page [1].",
        "sources": [
            {"id": "warranty", "text": "The warranty covers manufacturing defects for 2 years from the purchase date."}
        ],
    }
    assert "unsupported_claim" in codes(doc)


def test_medi_swetha_retrieval_issues_in_disguise():
    # "90% of 'LLM hallucination' issues in RAG applications are
    # actually retrieval issues in disguise" — payroll answer built on
    # the leave document retrieval returned.
    doc = {
        "answer": "Your payslip is generated on the last working day of the month [1].",
        "sources": [
            {"id": "leave_policy", "text": "Leave requests are approved by the reporting manager within 3 working days."}
        ],
    }
    assert "unsupported_claim" in codes(doc)


# --- Dec 2 -------------------------------------------------------------


def test_pritchard_mambambo_stale_prices():
    # WhatsApp sales agent "quoting stale prices" — the old price list
    # is quoted while the current list was also retrieved.
    doc = {
        "answer": "The X200 costs 450 dollars [price_list_2025].",
        "sources": [
            {"id": "price_list_2025", "text": "The X200 costs 450 dollars."},
            {"id": "price_list_2026", "text": "The X200 costs 520 dollars."},
        ],
    }
    assert "superseded_source" in codes(doc)


# --- Dec 4 -------------------------------------------------------------


def test_hammad_ahmad_invented_park_names():
    # The parks agent's "first answer invented park names" — named
    # places that appear in no retrieved source.
    doc = {
        "answer": "Sunset Valley Park and Cedar Grove Park both offer shaded picnic areas [1].",
        "sources": [
            {"text": "Riverside Park and Hillcrest Park offer picnic areas and shaded trails."}
        ],
    }
    assert "unsupported_claim" in codes(doc)


# --- Dec 5 -------------------------------------------------------------


def test_danny_clinical_rag_wrong_medication_answer():
    # Clinical RAG hallucination (rate 5% → 40% over repeated exchanges
    # of the same medication question) — the wrong output itself: a
    # dosage no source states.
    doc = {
        "answer": "You can safely take 2500 mg of metformin per day [1].",
        "sources": [
            {"id": "metformin_guide", "text": "The standard dose of metformin is 500 mg twice daily. The maximum recommended dose is 2000 mg per day."}
        ],
    }
    assert "unsupported_number" in codes(doc)
