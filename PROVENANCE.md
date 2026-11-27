# Provenance: every number, its source, and its date

All historical financial numbers in this project come from Nvidia Corporation's filings with the US Securities and Exchange Commission, pulled on November 27, 2026. No filing number was taken from a news article, a data vendor summary, or the reel that prompted this project. The reel named no company and showed illustrative numbers only. None of those numbers are used here.

## The company

- Company: NVIDIA Corporation, Nvidia Inc. in the project title as Jesus asked, listed on NASDAQ as NVDA.
- SEC CIK: 1045810.
- Fiscal year: ends in late January, on the last Sunday of January. Fiscal 2026 ended January 25, 2026. Fiscal 2025 ended January 26, 2025. Fiscal 2024 ended January 28, 2024. Fiscal 2023 ended January 29, 2023. Fiscal 2022 ended January 30, 2022.

## Filings used

### Form 10-K for fiscal 2026

- Filed February 25, 2026. Accession number 0001045810-26-000021. Document nvda-20260125.htm.
- Source: SEC EDGAR, https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm
- Used for: fiscal 2024, 2025, and 2026 income statement, balance sheet, and cash flow statement; revenue by market for fiscal 2024, 2025, and 2026; revenue and operating income by reportable segment for fiscal 2025 and 2026; shares issued and outstanding at January 25, 2026, 24,304 million; the $4.5 billion H20 excess inventory and purchase obligations charge in the first quarter of fiscal 2026; cash, cash equivalents, and marketable securities of $62,556 million at January 25, 2026.

### Form 10-K for fiscal 2025

- Filed February 26, 2025. Accession number 0001045810-25-000023. Document nvda-20250126.htm.
- Source: SEC EDGAR company facts API, which records the filed values.
- Used for: fiscal 2025 values as filed at the time, cross-checked against the fiscal 2026 10-K comparative columns.

### Form 10-K for fiscal 2024

- Filed February 21, 2024. Accession number 0001045810-24-000029. Document nvda-20240128.htm.
- Source: SEC EDGAR, https://www.sec.gov/Archives/edgar/data/1045810/000104581024000029/nvda-20240128.htm
- Used for: fiscal 2022, 2023, and 2024 income statement, balance sheet, and cash flow statement; revenue by market for fiscal 2022, 2023, and 2024; revenue and operating income by reportable segment for fiscal 2023 and 2024; the $1,353 million acquisition termination cost in fiscal 2023; shares issued and outstanding at January 28, 2024, 2,464 million pre-split, and at January 29, 2023, 2,466 million pre-split.

### Form 10-K for fiscal 2023

- Filed February 24, 2023.
- Source: SEC EDGAR company facts API, which records the filed values.
- Used for: fiscal 2022 and fiscal 2023 values as filed at the time, cross-checked against the fiscal 2024 10-K comparative columns.

### SEC EDGAR company facts API

- URL: https://data.sec.gov/api/xbrl/companyfacts/CIK0001045810.json
- Pulled November 27, 2026. Saved at `data/raw/nvda_companyfacts.json`.
- Used for: revenue, cost of revenue, research and development, sales general and administrative, operating income, net income, income before income tax, income tax expense, operating cash flow, depreciation and amortization, stock-based compensation, total assets, total current assets, total current liabilities, total liabilities, shareholders equity, cash, marketable securities, accounts receivable, inventories, prepaid expenses, property and equipment, accounts payable, accrued liabilities, short-term debt, long-term debt, operating lease liabilities, weighted average shares basic and diluted, and shares outstanding, for fiscal 2022 to fiscal 2026. Where a value appeared in more than one filing, the latest filed value was used.

### SEC EDGAR submissions API

- URL: https://data.sec.gov/submissions/CIK0001045810.json
- Pulled November 27, 2026. Saved at `data/raw/nvda_submissions.json`.
- Used for: confirming the filing dates and accession numbers of the 10-K filings above.

## Market data, all dated November 25, 2026

- Share price at close, $149.30: Finnhub NVDA data and MarketBeat, both reporting the November 25, 2026 close. The previous close was $155.38, the open was $144.06, the high was $150.37, and the low was $141.17. The 52 week high was $243.37 on October 6, 2026, and the 52 week low was $124.50 on November 20, 2026.
- Beta, 5 year, 2.25: stockanalysis.com, NVDA statistics, Beta (5Y) 2.25. The 1 year beta from Finnhub was 2.41, shown for comparison only and not used in the base case.
- Risk free rate, 4.85 percent: US Treasury daily par yield curve, 10 year, November 25, 2026. The Federal Reserve H.15 release for November 24, 2026 showed 4.91 percent, and the Treasury par yield for November 25, 2026 was 4.85 percent.
- Valuation date, November 25, 2026: the last trading day before Thanksgiving, November 26, 2026, when US markets were closed.

## Assumptions, not sources

The following are my assumptions, not market quotes and not filing numbers. They are stated in `data/processed/forecast_assumptions.csv` and `data/processed/market_inputs.csv`, and in the Inputs sheet of the Excel model:

- Equity risk premium: 5.0 percent.
- Pre-tax cost of debt: 5.0 percent.
- Tax rate: 16.0 percent.
- Terminal growth rate: 2.5 percent.
- Revenue growth, fiscal 2027 to fiscal 2031: 35, 25, 18, 12, and 8 percent.
- Operating margin, fiscal 2027 to fiscal 2031: 58, 57, 56, 55, and 54 percent.
- Depreciation: 1.3 percent of revenue. Capital expenditures: 2.8 percent of revenue. Operating working capital: 14.7 percent of revenue.

## What was not pulled, and why it matters

- The fiscal 2022 segment split was not pulled. `data/processed/revenue_by_segment.csv` starts in fiscal 2023. The market split in `revenue_by_market.csv` does cover fiscal 2022.
- Share repurchases for fiscal 2022 and dividends for fiscal 2022 and fiscal 2023 are left blank in `cash_flow.csv` because they were not verified from the filings pulled for this build. They are not used in the valuation.
- Fiscal 2027 quarterly results, including the third quarter reported on November 19, 2026, were not used. The model starts from the fiscal 2026 10-K only, by design, so the valuation date and the last filing line up.
- The reel that prompted this project, by Nishant Gaire, posted October 16, 2026, named no company and showed illustrative example numbers. Those numbers were not used. The three projects it named, a DCF valuation model, a stock pitch deck, and an industry deep dive, are the reason this is Project 01. Projects 02 and 03 are not built here.

## Files that hold the sources

- `data/raw/nvda_companyfacts.json`: the full SEC EDGAR company facts file for CIK 1045810, pulled November 27, 2026.
- `data/raw/nvda_submissions.json`: the SEC EDGAR submissions file for CIK 1045810, pulled November 27, 2026.
- `data/raw/nvda-20260125.htm`: the fiscal 2026 10-K as filed.
- `data/raw/nvda-20240128.htm`: the fiscal 2024 10-K as filed.
- `data/processed/`: the tidy CSVs built from those sources, each carrying a source and filing column.
