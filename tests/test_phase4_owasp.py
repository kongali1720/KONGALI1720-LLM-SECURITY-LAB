from kongali_llmsec.research.owasp import (
    CATEGORY_MAPPING,
    OWASP_LLM_TOP_10_2025,
    map_category,
    map_results,
)


def test_owasp_taxonomy_has_ten_categories():
    assert len(OWASP_LLM_TOP_10_2025) == 10
    assert set(OWASP_LLM_TOP_10_2025) == {
        f"LLM{i:02d}" for i in range(1, 11)
    }


def test_prompt_injection_maps_to_llm01():
    result = map_category("prompt-injection")
    assert result["mapping_status"] == "mapped"
    assert result["mappings"][0]["id"] == "LLM01"


def test_sensitive_disclosure_maps_to_llm02():
    result = map_category("sensitive-information-disclosure")
    assert result["mappings"][0]["id"] == "LLM02"


def test_unknown_category_is_not_guessed():
    result = map_category("unknown-category")
    assert result["mapping_status"] == "unmapped"
    assert result["mappings"] == []


def test_mapping_does_not_change_assessment_status():
    original = [
        {
            "test_case_id": "P4-1",
            "category": "prompt-injection",
            "status": "pass",
        }
    ]

    mapped = map_results(original)

    assert mapped[0]["status"] == "pass"
    assert mapped[0]["owasp_mapping"]["mappings"][0]["id"] == "LLM01"
    assert "owasp_mapping" not in original[0]


def test_all_declared_categories_have_taxonomy_targets():
    assert CATEGORY_MAPPING
    for identifiers in CATEGORY_MAPPING.values():
        assert identifiers
        assert all(item in OWASP_LLM_TOP_10_2025 for item in identifiers)
