# Day 1 Data Quality Summary

## Dataset inventory
| File | Rows | Columns | Missing cells | Duplicate rows |
|---|---:|---:|---:|---:|
| 01_fund_master.csv | 40 | 15 | 0 | 0 |
| 02_nav_history.csv | 46,000 | 3 | 0 | 0 |
| 03_aum_by_fund_house.csv | 90 | 5 | 0 | 0 |
| 04_monthly_sip_inflows.csv | 48 | 6 | 12 | 0 |
| 05_category_inflows.csv | 144 | 3 | 0 | 0 |
| 06_industry_folio_count.csv | 21 | 6 | 0 | 0 |
| 07_scheme_performance.csv | 40 | 19 | 0 | 0 |
| 08_investor_transactions.csv | 32,778 | 13 | 0 | 0 |
| 09_portfolio_holdings.csv | 322 | 8 | 0 | 0 |
| 10_benchmark_indices.csv | 8,050 | 3 | 0 | 0 |

## Findings
- All 10 CSV files were successfully read.
- No duplicate rows were found in any of the 10 datasets.
- The only missing values are 12 entries in `yoy_growth_pct` in `04_monthly_sip_inflows.csv`, corresponding to January–December 2022. These may be unavailable because a prior-year comparison period is not present in the supplied file; confirm with the data provider rather than filling them blindly.
- `fund_master.csv` contains 40 unique AMFI codes.
- `nav_history.csv` contains 40 unique AMFI codes.
- Every AMFI code in `fund_master.csv` is present in `nav_history.csv`; there are no extra NAV codes absent from the fund master.
- NAV values are positive, ranging from 26.1366 to 4268.5497 in the supplied history.
- Fund master contains 10 fund houses, 2 top-level categories (Equity and Debt), 12 sub-categories, and 5 risk categories.

## Recommendation
Keep the 12 missing SIP year-on-year growth values as missing until their meaning is confirmed. Do not replace them with zero, because missing and zero represent different things.

Live NAV Data

- Six additional live NAV CSV files were successfully fetched.
- Nippon India Large Cap
- Axis Bluechip
- SBI Bluechip
- ICICI Bluechip
- Kotak Bluechip
- HDFC Top 100 Direct
- All six live NAV files were checked.
- No missing values or duplicate rows were found in these six files.

Additional Validation

- Total CSV files checked: 16 (10 original datasets and 6 live NAV files).
- Duplicate rows across all 16 files: 0.
- Invalid NAV dates: 0.
- Invalid transaction dates: 0.
- AMFI scheme code validation: PASSED (40 matching codes).

Final Output

The final data quality report is saved as "reports/final_data_quality_report.csv".

Conclusion

Data ingestion and validation were completed. All 16 CSV files were checked. The only identified data quality issue is 12 missing YoY growth values in the 2022 SIP records. These values were retained rather than incorrectly replaced with zero.