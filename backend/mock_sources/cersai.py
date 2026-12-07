from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Property
from .state import ensure_up

router = APIRouter(prefix="/mock/cersai", tags=["Mock systems"])

def fetch(property: Property):
    ensure_up("CERSAI")
    rows = [e for e in property.encumbrances if e.source == "CERSAI"]
    return {"responseCode": "00", "securityInterest": [{"siRegistrationNumber": e.reference_no, "securedCreditor": e.lender,
            "assetId": property.source_record_id, "amountSecured": e.amount, "filingDate": e.registered_date,
            "interestStatus": e.status, "borrower": e.debtor_name, "contactAddress": e.debtor_address} for e in rows],
            "queriedAt": "2026-12-01T09:30:00Z"}

@router.get("/search/{upid}")
def search(upid: str, db: Session = Depends(get_db)):
    p = db.query(Property).filter_by(upid=upid).first()
    if not p: raise HTTPException(404, "Asset not found")
    try: return fetch(p)
    except RuntimeError as e: raise HTTPException(503, str(e))
