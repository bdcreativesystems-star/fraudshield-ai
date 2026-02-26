# 🛡️ FraudShield AI — Risk Command Center

Real-time fraud detection and analyst review dashboard built with **FastAPI, SQLite, and a machine learning model**.

This project simulates how fintech and payment companies score transactions, route risky activity to analysts, and measure cost savings from prevented fraud.

---

## 🚀 Features

- 🔍 Machine learning fraud scoring
- ⚡ Real-time transaction processing
- 👩‍💻 Analyst review queue workflow
- ✅ Approve / Review / Decline decision system
- 💰 Fraud cost savings estimation
- 📊 KPI metrics dashboard
- 🧠 Risk threshold logic
- 🗂️ Clean modular backend architecture

---

## 🧱 Tech Stack

**Backend**
- FastAPI
- SQLAlchemy
- SQLite

**Machine Learning**
- Scikit-learn
- Pandas
- Joblib

**Frontend**
- Jinja2 templates
- Custom CSS dashboard UI

---


---

## ⚙️ How It Works

1. Transactions are ingested from the dataset
2. The ML model assigns a **risk score**
3. A decision engine:
   - Approves low-risk
   - Sends medium-risk to analyst review
   - Declines high-risk
4. The dashboard displays:
   - KPIs
   - Review queue
   - Cost savings

---

## ▶️ Run Locally

### 1️⃣ Clone the repo

```bash
git clone https://github.com/bdcreativesystems-star/fraudshield-ai.git
cd fraudshield-ai
