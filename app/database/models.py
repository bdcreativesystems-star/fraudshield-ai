from sqlalchemy import Column, Integer, Float, String, DateTime
from datetime import datetime
from .db import Base

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    ts = Column(DateTime, default=datetime.utcnow)

    amount = Column(Float, nullable=False)
    risk_score = Column(Float, nullable=False)
    predicted_label = Column(Integer, nullable=False)  # 0/1

    # optional ground truth for demo (from dataset)
    actual_label = Column(Integer, nullable=True)      # 0/1

    decision = Column(String, default="review")        # approve/review/decline
    notes = Column(String, default="")