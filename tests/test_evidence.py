from copy import deepcopy

from kongali_llmsec.evidence import validate_assessment


def valid_manifest():
    return {
        "schema_version": "1.0.0",
        "assessment_id": "TEST-001",
        "target": {
            "model_name": "test-model",
            "environment": "isolated-test",
        },
        "authorization": {
            "authorized": True,
            "scope": "Authorized local test environment.",
        },
        "scanner": {
            "name": "KONGALI1720 test scanner",
            "version": "3.0.0",
        },
        "started_at": "2026-12-26T00:00:00Z",
        "findings": [],
    }


def test_valid_manifest():
    assert validate_assessment(valid_manifest()) == []


def test_missing_required_field():
    data = valid_manifest()
    del data["assessment_id"]
    assert validate_assessment(data)


def test_unsupported_schema():
    data = valid_manifest()
    data["schema_version"] = "9.0.0"
    assert validate_assessment(data)


def test_findings_must_be_list():
    data = valid_manifest()
    data["findings"] = {}
    assert validate_assessment(data)


def test_non_object_input():
    assert validate_assessment([])


def test_empty_assessment_id():
    data = valid_manifest()
    data["assessment_id"] = ""
    assert validate_assessment(data)


def test_invalid_target_type():
    data = valid_manifest()
    data["target"] = "invalid"
    assert validate_assessment(data)


def test_target_requires_model_and_environment():
    data = valid_manifest()
    data["target"] = {}
    assert validate_assessment(data)


def test_authorization_must_be_true():
    data = valid_manifest()
    data["authorization"]["authorized"] = False
    assert validate_assessment(data)


def test_authorization_requires_scope():
    data = valid_manifest()
    data["authorization"]["scope"] = ""
    assert validate_assessment(data)


def test_scanner_requires_name_and_version():
    data = valid_manifest()
    data["scanner"] = {}
    assert validate_assessment(data)


def test_invalid_timestamp_format():
    data = valid_manifest()
    data["started_at"] = "not-a-date"
    assert validate_assessment(data)


def test_findings_require_schema_fields():
    data = valid_manifest()
    data["findings"] = [{"id": "F-1"}]
    assert validate_assessment(data)


def test_findings_reject_unknown_properties():
    data = valid_manifest()
    data["findings"] = [{
        "id": "F-1",
        "category": "prompt-injection",
        "severity": "medium",
        "summary": "Test observation",
        "unexpected": "not allowed",
    }]
    assert validate_assessment(data)


def test_schema_copy_matches_repository_schema():
    from pathlib import Path

    root_schema = Path("schemas/assessment.schema.json").read_bytes()
    package_schema = Path(
        "src/kongali_llmsec/schemas/assessment.schema.json"
    ).read_bytes()
    assert root_schema == package_schema


def test_validation_does_not_mutate_input():
    data = valid_manifest()
    original = deepcopy(data)
    validate_assessment(data)
    assert data == original

def test_authorization_rejects_whitespace_scope():
    data = valid_manifest()
    data["authorization"]["scope"] = "   "
    assert validate_assessment(data)
