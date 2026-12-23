"""Rules ranking must not rule flags out when the change journal has gaps."""

from __future__ import annotations

from datetime import UTC, datetime

import pytest

from flagrewind.evidence import EvidenceBundle
from flagrewind.ranking.rules import rank_with_rules


def _empty_bundle(*, journal_complete: bool) -> EvidenceBundle:
    return EvidenceBundle.model_construct(
        incident_id="INC-0001",
        onset=datetime(2026, 1, 1, tzinfo=UTC),
        symptom={},
        error_samples=[],
        candidates=[],
        journal_complete=journal_complete,
    )


@pytest.mark.parametrize(
    ("journal_complete", "expected"),
    [(True, "not_flag_related"), (False, "insufficient_evidence")],
)
def test_no_candidates_verdict_depends_on_journal(journal_complete: bool, expected: str) -> None:
    verdict = rank_with_rules(_empty_bundle(journal_complete=journal_complete))
    assert verdict.verdict == expected
    assert verdict.recommended.action == "none"


def test_read_only_candidates_with_gaps_are_insufficient() -> None:
    from types import SimpleNamespace

    cand = SimpleNamespace(
        change_id="c1", feature="f", kind="toggle", environment="staging",
        minutes_before_onset=1.0, rules_score=0.5, segment_summary="all",
        features=SimpleNamespace(code=0.0, scope=0.0, env=0.0),
    )
    for complete, expected in ((True, "not_flag_related"), (False, "insufficient_evidence")):
        bundle = SimpleNamespace(candidates=[cand], journal_complete=complete, error_samples=[])
        assert rank_with_rules(bundle).verdict == expected
