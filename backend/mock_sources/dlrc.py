from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Property
from .state import ensure_up

router = APIRouter(prefix="/mock/dlrc", tags=["Mock systems"])

def fetch(property: Property):
    ensure_up("DLRC")
    if property.kind != "rural": return {"success": False, "message": "Rural RoR unavailable"}
    history = sorted(property.ownerships, key=lambda x: x.acquired_date)
    return {"success": True, "ror": {"khasra": property.khasra_no, "khewat": property.khewat_no,
            "village": property.locality, "land_area": property.area, "location_text": property.address,
            "mutation_entries": [{"holder": x.owner_name, "holder_addr": x.owner_address, "mutation_date": x.acquired_date,
                                  "mutation_no": x.deed_number, "mutation_type": x.event_type, "is_latest": bool(x.is_current)} for x in history]},
            "generated_on": "2026-12-01"}

@router.get("/ror/{upid}")
def ror(upid: str, db: Session = Depends(get_db)):
    p = db.query(Property).filter_by(upid=upid).first()
    if not p: raise HTTPException(404, "DLRC record not found")
    try: return fetch(p)
    except RuntimeError as e: raise HTTPException(503, str(e))
