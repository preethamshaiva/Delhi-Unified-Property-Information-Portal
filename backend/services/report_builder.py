from integration.adapters import ownership_adapter, cersai_adapter, mca21_adapter
from services.entity_resolution import match_entities

def build_report(property, role):
    warnings, encumbrances = [], []
    try:
        title = ownership_adapter(property)
    except RuntimeError as exc:
        title = {"property": {"address": property.address, "locality": property.locality, "plot_flat_no": property.plot_flat_no, "area": property.area, "deed_no": property.deed_no, "khasra_no": property.khasra_no, "khewat_no": property.khewat_no}, "ownership": [], "source": "DORIS" if property.kind == "urban" else "DLRC", "timestamp": None}
        warnings.append(str(exc))
    for adapter, label in [(cersai_adapter, "CERSAI"), (mca21_adapter, "MCA21")]:
        try: encumbrances.extend(adapter(property))
        except RuntimeError as exc: warnings.append(str(exc))
    current = next((x for x in title["ownership"] if x["current"]), None)
    reviews = []
    if current:
        for e in encumbrances:
            resolution = match_entities(current["name"], current["address"], e["debtor"], e["address"])
            e["entity_match"] = resolution
            if resolution["needs_review"]: reviews.append({"reference": e["reference"], **resolution})
    active = [e for e in encumbrances if e["status"].lower() == "active"]
    status = "NEEDS REVIEW" if reviews else ("ENCUMBERED" if active else "CLEAR")
    if role == "citizen":
        for e in encumbrances: e["amount"] = None
    return {"upid": property.upid, "kind": property.kind, "property": title["property"], "ownership_chain": title["ownership"],
            "current_owner": current, "encumbrances": encumbrances, "status": status, "warnings": warnings,
            "review_items": reviews, "sources_checked": [title["source"], "CERSAI", "MCA21"], "generated_at": "2026-12-07T10:00:00Z"}
