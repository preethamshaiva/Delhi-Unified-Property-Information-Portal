import re
from difflib import SequenceMatcher

def _compact(value: str) -> str:
    return re.sub(r"[^a-z0-9]", "", value.lower())

def _initials(value: str) -> str:
    return "".join(part[0] for part in re.findall(r"[a-z]+", value.lower()) if part)

def match_entities(owner_name: str, owner_address: str, debtor_name: str, debtor_address: str):
    """Conservative fuzzy linkage. Initial-only names deliberately receive review flags."""
    name_score = SequenceMatcher(None, _compact(owner_name), _compact(debtor_name)).ratio()
    initials = _initials(owner_name) == _initials(debtor_name)
    address_score = SequenceMatcher(None, _compact(owner_address), _compact(debtor_address)).ratio()
    score = round((name_score * .75 + address_score * .25) * 100, 1)
    # Abbreviations such as R. K. Sharma must not silently pass even if address aligns.
    abbreviated = len(re.findall(r"\b[A-Za-z]\.", debtor_name)) >= 1
    if initials and address_score > .65: score = max(score, 72.0)
    return {"confidence": score, "needs_review": score < 82 or abbreviated, "matched_owner": owner_name if score >= 55 else None}
