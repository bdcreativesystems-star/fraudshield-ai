from fastapi import APIRouter, Depends, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlalchemy.orm import Session
from sqlalchemy import desc, func
from app.database.db import get_db
from app.database.models import Transaction

router = APIRouter()

@router.get("/", response_class=HTMLResponse)
def home(request: Request, db: Session = Depends(get_db)):
    total = db.query(func.count(Transaction.id)).scalar() or 0
    flagged = db.query(func.count(Transaction.id)).filter(Transaction.decision == "review").scalar() or 0
    declined = db.query(func.count(Transaction.id)).filter(Transaction.decision == "decline").scalar() or 0

    recent = db.query(Transaction).order_by(desc(Transaction.id)).limit(25).all()

    # Estimated impact (demo): sum of fraud amounts that we "caught" (predicted fraud)
    prevented = db.query(func.sum(Transaction.amount)).filter(Transaction.predicted_label == 1).scalar() or 0.0

    # LexisNexis benchmark: $3 total cost per $1 fraud loss (ecomm/retail, U.S./Canada edition). :contentReference[oaicite:3]{index=3}
    total_cost_avoided_est = prevented * 3.0

    return request.app.state.templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request,
            "total": total,
            "flagged": flagged,
            "declined": declined,
            "recent": recent,
            "prevented": prevented,
            "avoided": total_cost_avoided_est,
        },
    )

@router.post("/decision/{tx_id}")
def set_decision(
    tx_id: int,
    decision: str = Form(...),
    notes: str = Form(""),
    db: Session = Depends(get_db)
):
    tx = db.query(Transaction).filter(Transaction.id == tx_id).first()
    if tx:
        tx.decision = decision
        tx.notes = notes
        db.commit()
    return RedirectResponse(url="/", status_code=303)