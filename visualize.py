from __future__ import annotations

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


CSV_PATH = "exported_countries.csv"
OUTPUT_PATH = "population_vs_area.png"


def main() -> None:
    dataframe = pd.read_csv(CSV_PATH)

    plt.figure(figsize=(10, 6))
    plt.scatter(dataframe["population"], dataframe["area"], alpha=0.7)
    plt.title("Country Population vs Area")
    plt.xlabel("Population")
    plt.ylabel("Area (sq. km)")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.savefig(OUTPUT_PATH, dpi=150)
    plt.close()
    print(f"Saved visualization to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
