from models import Property

def normalize(value: str) -> str:
    return " ".join("".join(ch.lower() if ch.isalnum() else " " for ch in value).split())

def resolve(db, query: str):
    """Resolve any approved standard search key to precisely one canonical UPID."""
    q = normalize(query)
    # Compare canonicalized values on both sides. This accepts practical forms like
    # "DORIS/2019/000992" and "DORIS 2019 000992" without weakening identity matching.
    exact = [p for p in db.query(Property).all() if q in {
        normalize(p.upid), normalize(p.deed_no or ""), normalize(p.khasra_no or ""), normalize(p.khewat_no or "")
    }]
    if len(exact) == 1: return exact[0]
    # plot + locality is intentionally flexible: e.g. "A-14, Saket".
    candidates = [p for p in db.query(Property).all() if normalize(p.plot_flat_no) in q and normalize(p.locality) in q]
    if len(candidates) == 1: return candidates[0]
    return None
