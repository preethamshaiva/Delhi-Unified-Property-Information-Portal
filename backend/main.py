import io
from datetime import datetime
import qrcode
from fastapi import FastAPI, Depends, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from sqlalchemy.orm import Session
from database import get_db
from models import User, Property, AuditLog
from auth.security import create_token, hash_password, current_user, require_role
from services.resolver import resolve
from services.report_builder import build_report
from mock_sources import doris, dlrc, cersai, mca21
from mock_sources.state import availability

app = FastAPI(title="UPIP — Delhi Unified Property Information Portal", version="1.0.0")
# Vite may use either localhost or 127.0.0.1 during local demos.
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
for router in [doris.router, dlrc.router, cersai.router, mca21.router]: app.include_router(router)

class Login(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=3, max_length=100)
class Search(BaseModel):
    query: str = Field(min_length=2, max_length=150)
class SourceToggle(BaseModel):
    available: bool

@app.get("/api/health")
def health(): return {"ok": True, "demo_data": "All records are fictional"}

@app.post("/api/auth/login")
def login(body: Login, db: Session = Depends(get_db)):
    user = db.query(User).filter_by(username=body.username).first()
    if not user or user.password_hash != hash_password(body.password):
        raise HTTPException(401, "Invalid username or password")
    return {"token": create_token(user), "user": {"username": user.username, "name": user.display_name, "role": user.role}}

@app.get("/api/auth/me")
def me(user: User = Depends(current_user)):
    return {"username": user.username, "name": user.display_name, "role": user.role}

@app.post("/api/search")
def search(body: Search, user: User = Depends(current_user), db: Session = Depends(get_db)):
    p = resolve(db, body.query)
    db.add(AuditLog(username=user.username, query=body.query, upid=p.upid if p else None)); db.commit()
    if not p: raise HTTPException(404, "No fictional property matched that ID, registration number, Khasra/Khewat number, or plot + locality.")
    return build_report(p, user.role)

@app.get("/api/report/{upid}")
def report(upid: str, user: User = Depends(current_user), db: Session = Depends(get_db)):
    p = db.query(Property).filter_by(upid=upid).first()
    if not p: raise HTTPException(404, "Property not found")
    return build_report(p, user.role)

@app.get("/api/report/{upid}/pdf")
def pdf(upid: str, user: User = Depends(current_user), db: Session = Depends(get_db)):
    p = db.query(Property).filter_by(upid=upid).first()
    if not p: raise HTTPException(404, "Property not found")
    report = build_report(p, user.role); out = io.BytesIO(); c = canvas.Canvas(out, pagesize=A4); width, height = A4
    c.setFillColor("#123B5D"); c.rect(0, height-38*mm, width, 38*mm, fill=1, stroke=0); c.setFillColor("white")
    c.setFont("Helvetica-Bold", 16); c.drawString(18*mm, height-18*mm, "Delhi Unified Property Information Portal")
    c.setFont("Helvetica", 8); c.drawString(18*mm, height-25*mm, "UPIP consolidated report — DEMO DATA ONLY / NOT A LEGAL CERTIFICATE")
    y = height-48*mm; c.setFillColor("#111827"); c.setFont("Helvetica-Bold", 13); c.drawString(18*mm, y, f"Property report: {report['upid']}")
    y -= 8*mm; c.setFont("Helvetica", 9)
    for text in [f"Status: {report['status']}", f"Address: {report['property']['address']}", f"Current owner: {(report['current_owner'] or {}).get('name', 'Not available')}", f"Area: {report['property']['area']}"]:
        c.drawString(18*mm, y, text); y -= 6*mm
    y -= 3*mm; c.setFont("Helvetica-Bold", 11); c.drawString(18*mm, y, "Active encumbrances")
    y -= 6*mm; c.setFont("Helvetica", 8)
    active = [e for e in report['encumbrances'] if e['status'].lower() == 'active']
    if not active: c.drawString(18*mm, y, "No active encumbrance found in available mock sources.")
    for e in active:
        amount = "Restricted for citizen view" if e['amount'] is None else f"INR {e['amount']:,.0f}"
        c.drawString(18*mm, y, f"{e['source']} | {e['lender']} | {amount} | {e['reference']}"); y -= 5*mm
    c.setFont("Helvetica", 7); c.drawString(18*mm, 16*mm, f"Sources checked: {', '.join(report['sources_checked'])}. Generated {datetime.now().strftime('%d %b %Y %H:%M')}.")
    qr = qrcode.make(f"UPIP-DEMO-VERIFY:{upid}:{report['status']}"); image = io.BytesIO(); qr.save(image, format="PNG"); image.seek(0)
    c.drawImage(ImageReader(image), width-42*mm, 10*mm, 28*mm, 28*mm); c.save()
    return Response(out.getvalue(), media_type="application/pdf", headers={"Content-Disposition": f'attachment; filename="UPIP-{upid}.pdf"'})

@app.get("/api/official/dashboard")
def dashboard(user: User = Depends(require_role("government_official")), db: Session = Depends(get_db)):
    properties = db.query(Property).all(); statuses = [build_report(p, user.role)["status"] for p in properties]
    return {"total_searches": db.query(AuditLog).count(), "properties": len(properties), "clear": statuses.count("CLEAR"), "encumbered": statuses.count("ENCUMBERED"), "needs_review": statuses.count("NEEDS REVIEW")}

@app.get("/api/official/audit")
def audit(user: User = Depends(require_role("government_official")), db: Session = Depends(get_db)):
    rows = db.query(AuditLog).order_by(AuditLog.created_at.desc()).limit(100).all()
    return [{"username": r.username, "query": r.query, "upid": r.upid, "at": r.created_at.isoformat()} for r in rows]

@app.get("/api/official/reviews")
def reviews(user: User = Depends(require_role("government_official")), db: Session = Depends(get_db)):
    result=[]
    for p in db.query(Property).all():
        report=build_report(p, user.role)
        if report["review_items"]: result.append({"upid": p.upid, "address": p.address, "items": report["review_items"]})
    return result

@app.put("/api/official/sources/{source}")
def toggle_source(source: str, body: SourceToggle, user: User = Depends(require_role("government_official"))):
    source = source.upper()
    if source not in availability: raise HTTPException(404, "Unknown mock source")
    availability[source] = body.available
    return {"source": source, "available": body.available}
