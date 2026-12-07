from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Property
from .state import ensure_up

router = APIRouter(prefix="/mock/mca21", tags=["Mock systems"])

def fetch(property: Property):
    ensure_up("MCA21")
    rows = [e for e in property.encumbrances if e.source == "MCA21"]
    return {"result": {"asset_lookup": property.upid, "charge_list": [{"chargeId": e.reference_no, "chargeHolder": e.lender,
            "chargeValue": e.amount, "chargeCreationDate": e.registered_date, "chargeStatus": e.status,
            "companyOrDebtor": e.debtor_name, "registeredOffice": e.debtor_address} for e in rows]}, "api_version": "mock-1.0"}

@router.get("/charges/{upid}")
def charges(upid: str, db: Session = Depends(get_db)):
    p = db.query(Property).filter_by(upid=upid).first()
    if not p: raise HTTPException(404, "Asset not found")
    try: return fetch(p)
    except RuntimeError as e: raise HTTPException(503, str(e))
