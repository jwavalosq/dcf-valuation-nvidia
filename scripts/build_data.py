"""Build the tidy processed CSVs for the Nvidia DCF project.

Every number here comes from Nvidia's SEC 10-K filings, pulled from the
SEC EDGAR company facts API and the filed 10-K documents themselves.
Fiscal years end in late January. Amounts are in $ millions unless stated.
No number is invented. See PROVENANCE.md for the filing dates.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "processed"
OUT.mkdir(parents=True, exist_ok=True)

FY = ["FY2022", "FY2023", "FY2024", "FY2025", "FY2026"]
ENDS = ["2022-01-30", "2023-01-29", "2024-01-28", "2025-01-26", "2026-01-25"]


def write(name, header, rows):
    path = OUT / name
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print("wrote", path, len(rows), "rows")


# Income statement, $ millions. Gross profit, operating income, pre-tax income
# and net income are as reported. Gross profit = revenue - cost of revenue.
write(
    "income_statement.csv",
    ["fiscal_year", "fiscal_year_end", "revenue", "cost_of_revenue",
     "gross_profit", "research_and_development", "sales_general_and_administrative",
     "acquisition_termination_cost",
     "operating_income", "other_income_net", "income_before_income_tax",
     "income_tax_expense", "net_income",
     "source", "filing"],
    [
        ["FY2022", "2022-01-30", 26914, 9439, 17475, 5268, 2166, 0, 10041, -100, 9941, 189, 9752,
         "SEC EDGAR company facts, CIK 1045810", "10-K filed 2023-02-24"],
        ["FY2023", "2023-01-29", 26974, 11618, 15356, 7339, 2440, 1353, 4224, -43, 4181, -187, 4368,
         "SEC EDGAR company facts, CIK 1045810; FY2024 10-K cash flow statement, acquisition termination cost 1,353", "10-K filed 2023-02-24"],
        ["FY2024", "2024-01-28", 60922, 16621, 44301, 8675, 2654, 0, 32972, 846, 33818, 4058, 29760,
         "SEC EDGAR company facts, CIK 1045810", "10-K filed 2024-02-21"],
        ["FY2025", "2025-01-26", 130497, 32639, 97858, 12914, 3491, 0, 81453, 2573, 84026, 11146, 72880,
         "SEC EDGAR company facts, CIK 1045810", "10-K filed 2025-02-26"],
        ["FY2026", "2026-01-25", 215938, 62475, 153463, 18497, 4579, 0, 130387, 11063, 141450, 21383, 120067,
         "SEC EDGAR company facts, CIK 1045810", "10-K filed 2026-02-25"],
    ],
)

# Balance sheet at fiscal year end, $ millions.
write(
    "balance_sheet.csv",
    ["fiscal_year", "fiscal_year_end", "cash_and_equivalents", "marketable_securities",
     "accounts_receivable_net", "inventories", "prepaid_expenses_and_other_current_assets",
     "total_current_assets", "property_and_equipment_net", "total_assets",
     "accounts_payable", "accrued_and_other_current_liabilities",
     "short_term_debt", "total_current_liabilities", "long_term_debt",
     "long_term_operating_lease_liabilities", "total_liabilities",
     "total_shareholders_equity", "source", "filing"],
    [
        ["FY2022", "2022-01-30", 1990, 19218, 4650, 2605, 366, 28829, 2778, 44187,
         1783, 2552, 0, 4335, 10946, 741, 17575, 26612,
         "SEC EDGAR company facts, CIK 1045810", "10-K filed 2023-02-24"],
        ["FY2023", "2023-01-29", 3389, 9907, 3827, 5159, 791, 23073, 3807, 41182,
         1193, 4120, 1250, 6563, 9703, 902, 19081, 22101,
         "SEC EDGAR company facts, CIK 1045810", "10-K filed 2024-02-21"],
        ["FY2024", "2024-01-28", 7280, 18704, 9999, 5282, 3080, 44345, 3914, 65728,
         2699, 6682, 1250, 10631, 8459, 1119, 22750, 42978,
         "SEC EDGAR company facts, CIK 1045810", "10-K filed 2024-02-21"],
        ["FY2025", "2025-01-26", 8589, 34621, 23065, 10080, 3771, 80126, 6283, 111601,
         6310, 11737, 0, 18047, 8463, 1519, 32274, 79327,
         "SEC EDGAR company facts, CIK 1045810", "10-K filed 2025-02-26"],
        ["FY2026", "2026-01-25", 10605, 51951, 38466, 21403, 3180, 125605, 10383, 206803,
         9812, 21352, 999, 32163, 7469, 2572, 49510, 157293,
         "SEC EDGAR company facts, CIK 1045810; FY2026 10-K balance sheet", "10-K filed 2026-02-25"],
    ],
)

# Cash flow, $ millions. Capex is "Purchases related to property and
# equipment and intangible assets" as labelled in the 10-K cash flow statement.
write(
    "cash_flow.csv",
    ["fiscal_year", "fiscal_year_end", "net_cash_provided_by_operating_activities",
     "depreciation_and_amortization", "stock_based_compensation",
     "purchases_of_property_equipment_and_intangible_assets",
     "free_cash_flow", "payments_for_share_repurchases", "dividends_paid",
     "source", "filing"],
    [
        ["FY2022", "2022-01-30", 9108, 1174, 2004, 976, 8132, "", "",
         "SEC EDGAR company facts, CIK 1045810; FY2024 10-K cash flow statement", "10-K filed 2024-02-21"],
        ["FY2023", "2023-01-29", 5641, 1544, 2709, 1833, 3808, 10039, "",
         "SEC EDGAR company facts, CIK 1045810; FY2024 10-K cash flow statement", "10-K filed 2024-02-21"],
        ["FY2024", "2024-01-28", 28090, 1508, 3549, 1069, 27021, 9533, 395,
         "SEC EDGAR company facts, CIK 1045810; FY2024 10-K cash flow statement", "10-K filed 2024-02-21"],
        ["FY2025", "2025-01-26", 64089, 1864, 4737, 3236, 60853, 33706, 834,
         "SEC EDGAR company facts, CIK 1045810; FY2026 10-K cash flow statement", "10-K filed 2026-02-25"],
        ["FY2026", "2026-01-25", 102718, 2843, 6386, 6042, 96676, 40086, 974,
         "SEC EDGAR company facts, CIK 1045810; FY2026 10-K cash flow statement", "10-K filed 2026-02-25"],
    ],
)

# Revenue by market, $ millions, from the 10-K revenue tables.
write(
    "revenue_by_market.csv",
    ["fiscal_year", "fiscal_year_end", "data_center", "gaming",
     "professional_visualization", "automotive", "oem_and_other", "total_revenue",
     "source", "filing"],
    [
        ["FY2022", "2022-01-30", 10613, 12462, 2111, 566, 1162, 26914,
         "FY2024 10-K, revenue by market table", "10-K filed 2024-02-21"],
        ["FY2023", "2023-01-29", 15005, 9067, 1544, 903, 455, 26974,
         "FY2024 10-K, revenue by market table", "10-K filed 2024-02-21"],
        ["FY2024", "2024-01-28", 47525, 10447, 1553, 1091, 306, 60922,
         "FY2026 10-K, revenue by market table", "10-K filed 2026-02-25"],
        ["FY2025", "2025-01-26", 115186, 11350, 1878, 1694, 389, 130497,
         "FY2026 10-K, revenue by market table", "10-K filed 2026-02-25"],
        ["FY2026", "2026-01-25", 193737, 16042, 3191, 2349, 619, 215938,
         "FY2026 10-K, revenue by market table", "10-K filed 2026-02-25"],
    ],
)

# Revenue and operating income by reportable segment, $ millions.
# FY2022 segment split is not stated in these CSVs because the FY2023 10-K
# segment table was not pulled for this build. See PROVENANCE.md.
write(
    "revenue_by_segment.csv",
    ["fiscal_year", "fiscal_year_end", "compute_and_networking_revenue",
     "graphics_revenue", "compute_and_networking_operating_income",
     "graphics_operating_income", "total_revenue", "source", "filing"],
    [
        ["FY2023", "2023-01-29", 15068, 11906, 5083, "", 26974,
         "FY2024 10-K, reportable segments table", "10-K filed 2024-02-21"],
        ["FY2024", "2024-01-28", 47405, 13517, 32016, "", 60922,
         "FY2024 10-K, reportable segments table", "10-K filed 2024-02-21"],
        ["FY2025", "2025-01-26", 116193, 14304, 82875, 5085, 130497,
         "FY2026 10-K, reportable segments table", "10-K filed 2026-02-25"],
        ["FY2026", "2026-01-25", 193479, 22459, 130141, 9156, 215938,
         "FY2026 10-K, reportable segments table", "10-K filed 2026-02-25"],
    ],
)

# Shares, in millions. All share counts are split adjusted for the June 2024
# 10-for-1 stock split. FY2022 basic and diluted counts are the reported
# pre-split counts multiplied by 10, as the 10-K presents them.
write(
    "shares.csv",
    ["fiscal_year", "fiscal_year_end", "weighted_avg_shares_basic",
     "weighted_avg_shares_diluted", "shares_outstanding_at_year_end",
     "source", "filing"],
    [
        ["FY2022", "2022-01-30", 24960, 25350, "",
         "SEC EDGAR company facts, CIK 1045810; split adjusted, see PROVENANCE.md", "10-K filed 2023-02-24"],
        ["FY2023", "2023-01-29", 24870, 25070, 24660,
         "SEC EDGAR company facts, CIK 1045810; FY2024 10-K cover", "10-K filed 2024-02-21"],
        ["FY2024", "2024-01-28", 24690, 24940, 24640,
         "SEC EDGAR company facts, CIK 1045810; FY2024 10-K cover", "10-K filed 2024-02-21"],
        ["FY2025", "2025-01-26", 24555, 24804, 24477,
         "SEC EDGAR company facts, CIK 1045810; FY2025 10-K cover", "10-K filed 2025-02-26"],
        ["FY2026", "2026-01-25", 24359, 24514, 24304,
         "SEC EDGAR company facts, CIK 1045810; FY2026 10-K cover", "10-K filed 2026-02-25"],
    ],
)

# Market and WACC inputs, all dated. These are inputs to the model, not
# filing numbers. Sources are named in PROVENANCE.md.
write(
    "market_inputs.csv",
    ["input", "value", "unit", "as_of", "source"],
    [
        ["valuation_date", "2026-11-25", "date", "2026-11-25", "Last trading day before Thanksgiving, Nov 26, 2026"],
        ["share_price_close", 149.30, "USD per share", "2026-11-25", "Finnhub and MarketBeat, NVDA close Nov 25, 2026"],
        ["shares_outstanding_for_market_cap", 24304, "millions", "2026-01-25", "FY2026 10-K cover, shares issued and outstanding Jan 25, 2026"],
        ["risk_free_rate_10y_treasury", 0.0485, "decimal", "2026-11-25", "US Treasury daily par yield curve, 10 year, Nov 25, 2026"],
        ["beta_5y", 2.25, "decimal", "2026-11-25", "stockanalysis.com NVDA statistics, Beta (5Y) 2.25"],
        ["beta_1y_finnhub", 2.41, "decimal", "2026-11-25", "Finnhub NVDA data, beta 2.41, shown for comparison only"],
        ["equity_risk_premium_assumption", 0.05, "decimal", "2026-11-25", "Assumption, stated in BUILD_REPORT.md, not a market quote"],
        ["pre_tax_cost_of_debt_assumption", 0.05, "decimal", "2026-11-25", "Assumption, risk free rate plus a small spread, rounded"],
        ["tax_rate_assumption", 0.16, "decimal", "2026-11-25", "Assumption, near FY2026 effective rate 15.1 percent"],
        ["terminal_growth_rate", 0.025, "decimal", "2026-11-25", "Assumption, long run nominal growth, stated in BUILD_REPORT.md"],
    ],
)

# Forecast assumptions, FY2027 to FY2031. These are my assumptions, not filings.
write(
    "forecast_assumptions.csv",
    ["fiscal_year", "revenue_growth", "operating_margin", "tax_rate",
     "depreciation_pct_of_revenue", "capex_pct_of_revenue",
     "operating_working_capital_pct_of_revenue"],
    [
        ["FY2027", 0.35, 0.58, 0.16, 0.013, 0.028, 0.147],
        ["FY2028", 0.25, 0.57, 0.16, 0.013, 0.028, 0.147],
        ["FY2029", 0.18, 0.56, 0.16, 0.013, 0.028, 0.147],
        ["FY2030", 0.12, 0.55, 0.16, 0.013, 0.028, 0.147],
        ["FY2031", 0.08, 0.54, 0.16, 0.013, 0.028, 0.147],
    ],
)

print("done")
