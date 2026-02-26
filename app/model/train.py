import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import average_precision_score, precision_recall_fscore_support
from sklearn.ensemble import RandomForestClassifier
import joblib
from pathlib import Path

DATA_PATH = Path("data/creditcard.csv")
MODEL_PATH = Path("app/model/fraud_model.pkl")

def main():
    if not DATA_PATH.exists():
        raise FileNotFoundError("Missing data/creditcard.csv. Download Kaggle dataset and place it there.")

    df = pd.read_csv(DATA_PATH)

    # Features: Time, V1..V28, Amount (Class is label)
    y = df["Class"].astype(int)
    X = df.drop(columns=["Class"])

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=250,
        random_state=42,
        class_weight="balanced_subsample",
        n_jobs=-1
    )
    model.fit(X_train, y_train)

    # Evaluate with PR-AUC (Average Precision)
    probs = model.predict_proba(X_test)[:, 1]
    pr_auc = average_precision_score(y_test, probs)

    # Choose a default threshold that keeps false positives reasonable
    threshold = 0.9
    preds = (probs >= threshold).astype(int)
    p, r, f1, _ = precision_recall_fscore_support(y_test, preds, average="binary", zero_division=0)

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump({"model": model, "threshold": threshold, "columns": list(X.columns)}, MODEL_PATH)

    print("Saved model to:", MODEL_PATH)
    print(f"PR-AUC (Average Precision): {pr_auc:.4f}")
    print(f"Threshold: {threshold}")
    print(f"Precision: {p:.4f} | Recall: {r:.4f} | F1: {f1:.4f}")

if __name__ == "__main__":
    main()