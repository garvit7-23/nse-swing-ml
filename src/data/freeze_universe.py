from pathlib import Path
from datetime import date

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[2]

SOURCE_FILE = (
    PROJECT_ROOT
    / "data"
    / "reference"
    / "nifty100_universe_source.csv"
)

OUTPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "reference"
    / "nifty100_universe_2026.csv"
)

SOURCE_URL = (
    "https://www.niftyindices.com/indices/equity/"
    "broad-based-indices/nifty-100"
)

# Set this to the actual date on which you downloaded the source CSV.
SNAPSHOT_DATE = "2026-12-08"


def main() -> None:
    df = pd.read_csv(SOURCE_FILE, dtype=str)

    df = df.rename(
        columns={
            "Company Name": "company_name",
            "Symbol": "symbol",
            "Series": "series",
            "ISIN Code": "isin",
            "Industry": "industry",
        }
    )

    columns = [
        "symbol",
        "company_name",
        "industry",
        "series",
        "isin",
    ]

    df = df[columns].copy()

    for column in columns:
        df[column] = df[column].str.strip()

    df.insert(0, "snapshot_date", SNAPSHOT_DATE)
    df["source"] = SOURCE_URL

    df = df.sort_values("symbol").reset_index(drop=True)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False)

    print(f"Frozen universe saved to: {OUTPUT_FILE}")
    print(f"Total constituents: {len(df)}")
    print(f"Unique symbols: {df['symbol'].nunique()}")
    print(f"Unique ISINs: {df['isin'].nunique()}")
    print(f"Snapshot date: {SNAPSHOT_DATE}")


if __name__ == "__main__":
    main()