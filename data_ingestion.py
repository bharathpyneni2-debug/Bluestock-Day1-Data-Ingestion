"""
Bluestock Fintech Capstone - Day 1
Loads all 10 CSV files, prints shape/dtypes/head, and creates a data quality report.
Run from the project root: python data_ingestion.py
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
REPORTS = ROOT / "reports"

def main():
    REPORTS.mkdir(parents=True, exist_ok=True)
    csv_files = sorted(RAW.glob("*.csv"))
    if not csv_files:
        raise FileNotFoundError(f"No CSV files found in {RAW}")

    report_rows = []
    dataframes = {}

    for file_path in csv_files:
        df = pd.read_csv(file_path)
        dataframes[file_path.name] = df

        print("\\n" + "=" * 80)
        print(f"FILE: {file_path.name}")
        print("SHAPE:", df.shape)
        print("\\nDATA TYPES:")
        print(df.dtypes)
        print("\\nFIRST FIVE ROWS:")
        print(df.head())
        print("\\nMISSING VALUES:")
        print(df.isna().sum())
        print("\\nDUPLICATE ROWS:", df.duplicated().sum())

        report_rows.append({
            "file": file_path.name,
            "rows": df.shape[0],
            "columns": df.shape[1],
            "missing_cells": int(df.isna().sum().sum()),
            "duplicate_rows": int(df.duplicated().sum())
        })

    report = pd.DataFrame(report_rows)
    report.to_csv(REPORTS / "data_quality_summary.csv", index=False)
    print("\\nSaved:", REPORTS / "data_quality_summary.csv")

    # Validate AMFI scheme codes when the relevant files are present.
    master_file = next((p for p in RAW.glob("*fund_master.csv")), None)
    nav_file = next((p for p in RAW.glob("*nav_history.csv")), None)
    if master_file and nav_file:
        master = pd.read_csv(master_file)
        nav = pd.read_csv(nav_file)
        master_codes = set(master["amfi_code"].dropna().astype(int))
        nav_codes = set(nav["amfi_code"].dropna().astype(int))
        missing_in_nav = sorted(master_codes - nav_codes)
        extra_in_nav = sorted(nav_codes - master_codes)
        print("\\nAMFI CODE VALIDATION")
        print("Codes in fund_master:", len(master_codes))
        print("Codes in nav_history:", len(nav_codes))
        print("Master codes missing from NAV history:", missing_in_nav)
        print("NAV codes absent from fund master:", extra_in_nav)

        with open(REPORTS / "amfi_validation.txt", "w", encoding="utf-8") as f:
            f.write("AMFI Scheme Code Validation\\n")
            f.write(f"Codes in fund_master: {len(master_codes)}\\n")
            f.write(f"Codes in nav_history: {len(nav_codes)}\\n")
            f.write(f"Master codes missing from NAV history: {missing_in_nav}\\n")
            f.write(f"NAV codes absent from fund master: {extra_in_nav}\\n")
def main():

    # Fund Master Exploration
    master = pd.read_csv(RAW / "01_fund_master.csv")

    print("\n--- FUND MASTER ---")
    print(master["fund_house"].unique())
    print(master["category"].unique())
    print(master["sub_category"].unique())
    print(master["risk_category"].unique())

    # AMFI Scheme Code Validation
    fund_master = pd.read_csv(RAW / "01_fund_master.csv")
    nav_history = pd.read_csv(RAW / "02_nav_history.csv")

    master_codes = set(fund_master["amfi_code"])
    nav_codes = set(nav_history["amfi_code"])

    missing_codes = master_codes - nav_codes
    extra_codes = nav_codes - master_codes

    print("\n--- AMFI CODE VALIDATION ---")
    print("Total Fund Master Codes:", len(master_codes))
    print("Total NAV Codes:", len(nav_codes))
    print("Missing AMFI Codes:", missing_codes)
    print("Extra AMFI Codes:", extra_codes)

    if not missing_codes and not extra_codes:
        print("AMFI Validation: PASSED")
    else:
        print("AMFI Validation: CHECK REQUIRED")

    # Missing Value Check
    sip = pd.read_csv(RAW / "04_monthly_sip_inflows.csv")

    print("\n--- MISSING VALUE DETAILS ---")
    print(sip.isnull().sum())

    print("\n--- ROWS WITH MISSING VALUES ---")
    print(sip[sip.isnull().any(axis=1)])

    # Duplicate Record Check
    print("\n--- DUPLICATE RECORD CHECK ---")

    for file in RAW.glob("*.csv"):
        df = pd.read_csv(file)
        print(file.name, ":", df.duplicated().sum(), "duplicates")

    # Data Type Validation
    print("\n--- DATA TYPE VALIDATION ---")

    for file in RAW.glob("*.csv"):
        df = pd.read_csv(file)
        print("\nFile:", file.name)
        print(df.dtypes)

    # Date Format Validation
    print("\n--- DATE FORMAT VALIDATION ---")

    nav = pd.read_csv(RAW / "02_nav_history.csv")
    nav["date"] = pd.to_datetime(nav["date"], errors="coerce")

    print("NAV Date Type:", nav["date"].dtype)
    print("Invalid NAV Dates:", nav["date"].isna().sum())

    transactions = pd.read_csv(RAW / "08_investor_transactions.csv")
    transactions["transaction_date"] = pd.to_datetime(
        transactions["transaction_date"], errors="coerce"
    )

    print("Transaction Date Type:", transactions["transaction_date"].dtype)
    print("Invalid Transaction Dates:", transactions["transaction_date"].isna().sum())

    # Final Data Quality Report

    report_data = []

    for file in RAW.glob("*.csv"):
        df = pd.read_csv(file)

        report_data.append({
            "file": file.name,
            "rows": len(df),
            "columns": len(df.columns),
            "missing_cells": int(df.isnull().sum().sum()),
            "duplicate_rows": int(df.duplicated().sum())
        })

    report = pd.DataFrame(report_data)

    REPORTS.mkdir(parents=True, exist_ok=True)

    report.to_csv(
        REPORTS / "final_data_quality_report.csv",
        index=False
    )

    print("\n--- FINAL DATA QUALITY REPORT ---")
    print(report)
    print("\nReport saved successfully!")
if __name__ == "__main__":
    main()
