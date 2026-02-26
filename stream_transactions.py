import time
import pandas as pd
import requests

DATA_PATH = "data/creditcard.csv"
API_URL = "http://127.0.0.1:8000/api/score"  # change if your docs show a different path

def main(n=200, delay=0.15):
    df = pd.read_csv(DATA_PATH)

    # sample to simulate live traffic
    sample = df.sample(n=n, random_state=42)

    for _, row in sample.iterrows():
        payload = row.drop(labels=["Class"]).to_dict()
        # include truth label for demo (optional; your API may ignore it)
        payload["Class"] = int(row["Class"])

        r = requests.post(API_URL, json=payload, timeout=10)
        if r.status_code != 200:
            print("❌", r.status_code, r.text)
        else:
            print("✅", r.json())
        time.sleep(delay)

if __name__ == "__main__":
    main()