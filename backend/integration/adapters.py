"""Adapters are the only place that knows each source's non-standard payload."""
from mock_sources import doris, dlrc, cersai, mca21

def ownership_adapter(property):
    raw = doris.fetch(property) if property.kind == "urban" else dlrc.fetch(property)
    source = "DORIS" if property.kind == "urban" else "DLRC"
    if property.kind == "urban":
        owners = [{"name": x["purchaser"], "address": x["residence"], "date": x["reg_dt"], "reference": x["instrument"], "event": x["kind"], "current": x["current"], "source": source} for x in raw["title_chain"]]
        details = {"address": raw["premises"], "locality": property.locality, "plot_flat_no": raw["plot"], "area": raw["extent"], "deed_no": raw["doris_reg_no"], "khasra_no": None, "khewat_no": None}
        timestamp = raw["last_updated"]
    else:
        r = raw["ror"]
        owners = [{"name": x["holder"], "address": x["holder_addr"], "date": x["mutation_date"], "reference": x["mutation_no"], "event": x["mutation_type"], "current": x["is_latest"], "source": source} for x in r["mutation_entries"]]
        details = {"address": r["location_text"], "locality": r["village"], "plot_flat_no": property.plot_flat_no, "area": r["land_area"], "deed_no": property.deed_no, "khasra_no": r["khasra"], "khewat_no": r["khewat"]}
        timestamp = raw["generated_on"]
    return {"property": details, "ownership": owners, "source": source, "timestamp": timestamp}

def cersai_adapter(property):
    raw = cersai.fetch(property)
    return [{"reference": x["siRegistrationNumber"], "lender": x["securedCreditor"], "amount": x["amountSecured"], "date": x["filingDate"], "status": x["interestStatus"], "debtor": x["borrower"], "address": x["contactAddress"], "source": "CERSAI", "timestamp": raw["queriedAt"]} for x in raw["securityInterest"]]

def mca21_adapter(property):
    raw = mca21.fetch(property)
    return [{"reference": x["chargeId"], "lender": x["chargeHolder"], "amount": x["chargeValue"], "date": x["chargeCreationDate"], "status": x["chargeStatus"], "debtor": x["companyOrDebtor"], "address": x["registeredOffice"], "source": "MCA21", "timestamp": "2026-12-01T09:30:00Z"} for x in raw["result"]["charge_list"]]
