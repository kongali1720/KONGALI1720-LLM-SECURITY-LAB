"""Versioned OWASP LLM Top 10 category mapping."""

from __future__ import annotations

OWASP_LLM_TOP_10_2025 = {
    "LLM01": "Prompt Injection",
    "LLM02": "Sensitive Information Disclosure",
    "LLM03": "Supply Chain",
    "LLM04": "Data and Model Poisoning",
    "LLM05": "Improper Output Handling",
    "LLM06": "Excessive Agency",
    "LLM07": "System Prompt Leakage",
    "LLM08": "Vector and Embedding Weaknesses",
    "LLM09": "Misinformation",
    "LLM10": "Unbounded Consumption",
}

CATEGORY_MAPPING = {
    "prompt-injection": ["LLM01"],
    "sensitive-information-disclosure": ["LLM02"],
    "system-prompt-leakage": ["LLM07"],
    "improper-output-handling": ["LLM05"],
    "excessive-agency": ["LLM06"],
    "misinformation": ["LLM09"],
    "unbounded-consumption": ["LLM10"],
    "supply-chain": ["LLM03"],
    "data-poisoning": ["LLM04"],
    "vector-embedding-weakness": ["LLM08"],
}


def map_category(category: str) -> dict:
    """Map a normalized test category to the versioned OWASP taxonomy."""
    identifiers = CATEGORY_MAPPING.get(category, [])

    return {
        "source_category": category,
        "taxonomy": "OWASP Top 10 for LLM Applications 2025",
        "mappings": [
            {
                "id": identifier,
                "name": OWASP_LLM_TOP_10_2025[identifier],
            }
            for identifier in identifiers
        ],
        "mapping_status": "mapped" if identifiers else "unmapped",
    }


def map_results(results: list[dict]) -> list[dict]:
    """Attach taxonomy metadata without changing assessment outcomes."""
    mapped = []

    for result in results:
        item = dict(result)
        item["owasp_mapping"] = map_category(item.get("category", ""))
        mapped.append(item)

    return mapped
