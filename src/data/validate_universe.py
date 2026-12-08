from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[2]
SOURCE_FILE = PROJECT_ROOT / "data" / "reference" / "nifty100_universe_source.csv"

REQUIRED_COLUMNS = {
    "Company Name",
    "Industry",
    "Symbol",
    "Series",
    "ISIN Code",
}


def main() -> None:
    if not SOURCE_FILE.exists():
        raise FileNotFoundError(f"Universe source file not found: {SOURCE_FILE}")

    df = pd.read_csv(SOURCE_FILE, dtype=str)

    missing_columns = REQUIRED_COLUMNS - set(df.columns)
    if missing_columns:
        raise ValueError(f"Missing expected columns: {sorted(missing_columns)}")

    print(f"Source file: {SOURCE_FILE}")
    print(f"Rows: {len(df)}")
    print(f"Columns: {df.columns.tolist()}")

    # Remove accidental whitespace around identifiers and text fields.
    for column in REQUIRED_COLUMNS:
        df[column] = df[column].str.strip()

    # Check required values.
    required_value_columns = ["Company Name", "Symbol", "Series", "ISIN Code"]
    missing_counts = df[required_value_columns].isna().sum()

    print("\nMissing values:")
    print(missing_counts.to_string())

    print("\nBlank values:")
    for column in required_value_columns:
        blank_count = df[column].fillna("").eq("").sum()
        print(f"{column}: {blank_count}")

    # Check uniqueness.
    print("\nDuplicate checks:")
    print(f"Duplicate symbols: {df['Symbol'].duplicated().sum()}")
    print(f"Duplicate ISINs: {df['ISIN Code'].duplicated().sum()}")

    duplicate_symbols = df[df["Symbol"].duplicated(keep=False)]
    duplicate_isins = df[df["ISIN Code"].duplicated(keep=False)]

    if not duplicate_symbols.empty:
        print("\nDuplicate symbol rows:")
        print(duplicate_symbols.to_string(index=False))

    if not duplicate_isins.empty:
        print("\nDuplicate ISIN rows:")
        print(duplicate_isins.to_string(index=False))

    # Check the expected NSE equity series.
    series_counts = df["Series"].value_counts(dropna=False)
    print("\nSeries distribution:")
    print(series_counts.to_string())

    # Check whether the expected universe size is satisfied.
    print("\nExpected universe size: 100")
    print(f"Actual row count: {len(df)}")
    print(f"Unique symbols: {df['Symbol'].nunique(dropna=True)}")
    print(f"Unique ISINs: {df['ISIN Code'].nunique(dropna=True)}")

    # This first pass validates only; it does not create the frozen output.
    # We will create that once the source and capture date are confirmed.


if __name__ == "__main__":
    main()