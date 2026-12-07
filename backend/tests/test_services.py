import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from services.entity_resolution import match_entities
from services.resolver import normalize

def test_search_normalization():
    assert normalize(" A-14, SAKET ") == "a 14 saket"

def test_entity_match_exact_name_is_high_confidence():
    result = match_entities("Aditi Mehra", "A-14, Saket, Delhi", "Aditi Mehra", "A-14 Saket Delhi")
    assert result["confidence"] > 90
    assert not result["needs_review"]

def test_entity_match_abbreviation_is_reviewed():
    result = match_entities("Rakesh Kumar Sharma", "Village Alipur Narela", "R. K. Sharma", "Village Alipur Narela")
    assert result["needs_review"]
