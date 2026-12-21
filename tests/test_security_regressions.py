from sec_license_audit.core import evaluate_expression


def test_required_copyleft_with_permissive_or_stays_copyleft():
    verdict = evaluate_expression("(MIT OR Apache-2.0) AND GPL-3.0-only")
    assert verdict.status == "copyleft"


def test_permissive_alternative_to_copyleft_is_mixed():
    verdict = evaluate_expression("MIT OR (Apache-2.0 AND GPL-3.0-only)")
    assert verdict.status == "mixed"
