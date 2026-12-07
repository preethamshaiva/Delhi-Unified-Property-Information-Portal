from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Property
from .state import ensure_up

router = APIRouter(prefix="/mock/doris", tags=["Mock systems"])

def fetch(property: Property):
    ensure_up("DORIS")
    if property.kind != "urban": return {"found": False, "reason": "Not an urban DORIS record"}
    history = sorted(property.ownerships, key=lambda x: x.acquired_date)
    # Intentionally DORIS-shaped, not the UPIP common shape.
    return {"doris_reg_no": property.deed_no, "premises": property.address, "plot": property.plot_flat_no,
            "extent": property.area, "last_updated": "2026-11-28T10:15:00Z",
            "title_chain": [{"purchaser": x.owner_name, "residence": x.owner_address, "reg_dt": x.acquired_date,
                             "instrument": x.deed_number, "kind": x.event_type, "current": bool(x.is_current)} for x in history]}

@router.get("/record/{upid}")
def record(upid: str, db: Session = Depends(get_db)):
    p = db.query(Property).filter_by(upid=upid).first()
    if not p: raise HTTPException(404, "DORIS record not found")
    try: return fetch(p)
    except RuntimeError as e: raise HTTPException(503, str(e))
