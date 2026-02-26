from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.db import get_db
from app.database.models import Transaction
from app.services.risk_engine import score

router = APIRouter()

@router.post("/score")
def score_transaction(payload: dict, db: Session = Depends(get_db)):
    risk, pred, threshold = score(payload)

    # Amount is part of Kaggle dataset
    amount = float(payload.get("Amount", 0.0))
    actual = payload.get("Class", None)
    actual_label = int(actual) if actual is not None else None

    decision = "review" if risk >= threshold else "approve"

    tx = Transaction(
        amount=amount,
        risk_score=risk,
        predicted_label=pred,
        actual_label=actual_label,
        decision=decision,
    )
    db.add(tx)
    db.commit()
    db.refresh(tx)

    return {
        "transaction_id": tx.id,
        "risk_score": risk,
        "predicted_label": pred,
        "decision": decision,
        "threshold": threshold,
    }