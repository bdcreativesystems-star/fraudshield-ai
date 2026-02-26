import joblib
from pathlib import Path

MODEL_PATH = Path("app/model/fraud_model.pkl")

_bundle = None

def load_bundle():
    global _bundle
    if _bundle is None:
        if not MODEL_PATH.exists():
            raise FileNotFoundError("Model not found. Run: python -m app.model.train")
        _bundle = joblib.load(MODEL_PATH)
    return _bundle

def score(features: dict):
    bundle = load_bundle()
    model = bundle["model"]
    cols = bundle["columns"]
    threshold = bundle["threshold"]

    # order features to match training
    x = [features[c] for c in cols]
    prob = float(model.predict_proba([x])[0][1])
    pred = 1 if prob >= threshold else 0
    return prob, pred, threshold