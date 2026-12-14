from __future__ import annotations

import requests
import pandas as pd


API_URL = "http://127.0.0.1:8000/countries"
CSV_PATH = "exported_countries.csv"


def main() -> None:
    response = requests.get(API_URL, timeout=30)
    response.raise_for_status()

    data = response.json()
    dataframe = pd.DataFrame(
        data,
        columns=["country_name", "capital", "population", "area"],
    )
    print(dataframe)
    dataframe.to_csv(CSV_PATH, index=False)
    print(f"\nExported data to {CSV_PATH}")


if __name__ == "__main__":
    main()
