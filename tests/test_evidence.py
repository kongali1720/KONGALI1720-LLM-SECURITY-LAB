from kongali_llmsec.evidence import validate_assessment


def valid_manifest():
    return {
        "schema_version": "1.0.0",
        "assessment_id": "TEST-001",
        "target": {},
        "authorization": {},
        "scanner": {},
        "started_at": "2026-12-26T00:00:00Z",
        "findings": [],
    }


def test_valid_manifest():
    assert validate_assessment(valid_manifest()) == []


def test_missing_required_field():
    data = valid_manifest()
    del data["assessment_id"]

    errors = validate_assessment(data)

    assert any("assessment_id" in error for error in errors)


def test_unsupported_schema():
    data = valid_manifest()
    data["schema_version"] = "9.0.0"

    errors = validate_assessment(data)

    assert any("schema_version" in error for error in errors)


def test_findings_must_be_list():
    data = valid_manifest()
    data["findings"] = {}

    errors = validate_assessment(data)

    assert any("findings" in error for error in errors)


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
