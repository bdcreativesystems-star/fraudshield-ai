from pathlib import Path
from kaggle.api.kaggle_api_extended import KaggleApi

def main():
    out_dir = Path("data")
    out_dir.mkdir(exist_ok=True)

    api = KaggleApi()
    api.authenticate()  # reads C:\Users\<you>\.kaggle\kaggle.json

    print("Authenticated. Downloading dataset...")
    api.dataset_download_files(
        "mlg-ulb/creditcardfraud",
        path=str(out_dir),
        unzip=True
    )
    print("Done. Check ./data for creditcard.csv")

if __name__ == "__main__":
    main()