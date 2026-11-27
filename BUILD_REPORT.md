# Build report: Nvidia DCF valuation

Built locally on November 27, 2026. Published at github.com/jwavalosq/dcf-valuation-nvidia, story site https://jwavalosq.github.io/dcf-valuation-nvidia/

## Headline result

Valuation date: November 25, 2026, the last trading day before Thanksgiving, November 26, 2026.

- WACC: 16.06 percent
- Terminal growth rate: 2.5 percent
- Present value of forecast free cash flow, fiscal 2027 to fiscal 2031: $565,828 million
- Terminal value: $1,681,222 million
- Present value of terminal value: $798,292 million
- Enterprise value: $1,364,120 million
- Net cash: $51,144 million
- Equity value: $1,415,264 million
- Implied share price: $58.23, on 24,304 million shares outstanding
- Market close, November 25, 2026: $149.30
- Implied price vs market price: 61.0 percent below the market
- WACC implied by the market price, at my cash flows and 2.5 percent terminal growth: 7.92 percent

The Excel model and the Python notebooks agree exactly: both give an implied share price of $58.23, an enterprise value of $1,364,120 million, and an equity value of $1,415,264 million.

## Exact inputs

### Historical financials, from the 10-K filings, $ millions

Fiscal years end in late January. Fiscal 2022 ended January 30, 2022. Fiscal 2023 ended January 29, 2023. Fiscal 2024 ended January 28, 2024. Fiscal 2025 ended January 26, 2025. Fiscal 2026 ended January 25, 2026.

Income statement:

| Item | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 |
|---|---|---|---|---|---|
| Revenue | 26,914 | 26,974 | 60,922 | 130,497 | 215,938 |
| Cost of revenue | 9,439 | 11,618 | 16,621 | 32,639 | 62,475 |
| Gross profit | 17,475 | 15,356 | 44,301 | 97,858 | 153,463 |
| Research and development | 5,268 | 7,339 | 8,675 | 12,914 | 18,497 |
| Sales, general and administrative | 2,166 | 2,440 | 2,654 | 3,491 | 4,579 |
| Acquisition termination cost | 0 | 1,353 | 0 | 0 | 0 |
| Operating income | 10,041 | 4,224 | 32,972 | 81,453 | 130,387 |
| Other income, net | -100 | -43 | 846 | 2,573 | 11,063 |
| Income before income tax | 9,941 | 4,181 | 33,818 | 84,026 | 141,450 |
| Income tax expense | 189 | -187 | 4,058 | 11,146 | 21,383 |
| Net income | 9,752 | 4,368 | 29,760 | 72,880 | 120,067 |

Balance sheet at fiscal year end:

| Item | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 |
|---|---|---|---|---|---|
| Cash and equivalents | 1,990 | 3,389 | 7,280 | 8,589 | 10,605 |
| Marketable securities | 19,218 | 9,907 | 18,704 | 34,621 | 51,951 |
| Accounts receivable, net | 4,650 | 3,827 | 9,999 | 23,065 | 38,466 |
| Inventories | 2,605 | 5,159 | 5,282 | 10,080 | 21,403 |
| Prepaid expenses and other current assets | 366 | 791 | 3,080 | 3,771 | 3,180 |
| Total current assets | 28,829 | 23,073 | 44,345 | 80,126 | 125,605 |
| Property and equipment, net | 2,778 | 3,807 | 3,914 | 6,283 | 10,383 |
| Total assets | 44,187 | 41,182 | 65,728 | 111,601 | 206,803 |
| Accounts payable | 1,783 | 1,193 | 2,699 | 6,310 | 9,812 |
| Accrued and other current liabilities | 2,552 | 4,120 | 6,682 | 11,737 | 21,352 |
| Short-term debt | 0 | 1,250 | 1,250 | 0 | 999 |
| Total current liabilities | 4,335 | 6,563 | 10,631 | 18,047 | 32,163 |
| Long-term debt | 10,946 | 9,703 | 8,459 | 8,463 | 7,469 |
| Long-term operating lease liabilities | 741 | 902 | 1,119 | 1,519 | 2,572 |
| Total liabilities | 17,575 | 19,081 | 22,750 | 32,274 | 49,510 |
| Total shareholders equity | 26,612 | 22,101 | 42,978 | 79,327 | 157,293 |

Cash flow:

| Item | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 |
|---|---|---|---|---|---|
| Net cash provided by operating activities | 9,108 | 5,641 | 28,090 | 64,089 | 102,718 |
| Depreciation and amortization | 1,174 | 1,544 | 1,508 | 1,864 | 2,843 |
| Stock-based compensation | 2,004 | 2,709 | 3,549 | 4,737 | 6,386 |
| Purchases of property, equipment and intangible assets | 976 | 1,833 | 1,069 | 3,236 | 6,042 |
| Free cash flow | 8,132 | 3,808 | 27,021 | 60,853 | 96,676 |
| Payments for share repurchases | not stated | 10,039 | 9,533 | 33,706 | 40,086 |
| Dividends paid | not stated | not stated | 395 | 834 | 974 |

Revenue by market:

| Market | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 |
|---|---|---|---|---|---|
| Data Center | 10,613 | 15,005 | 47,525 | 115,186 | 193,737 |
| Gaming | 12,462 | 9,067 | 10,447 | 11,350 | 16,042 |
| Professional Visualization | 2,111 | 1,544 | 1,553 | 1,878 | 3,191 |
| Automotive | 566 | 903 | 1,091 | 1,694 | 2,349 |
| OEM and other | 1,162 | 455 | 306 | 389 | 619 |
| Total | 26,914 | 26,974 | 60,922 | 130,497 | 215,938 |

Revenue and operating income by reportable segment:

| Segment | FY2023 | FY2024 | FY2025 | FY2026 |
|---|---|---|---|---|
| Compute and Networking revenue | 15,068 | 47,405 | 116,193 | 193,479 |
| Graphics revenue | 11,906 | 13,517 | 14,304 | 22,459 |
| Compute and Networking operating income | 5,083 | 32,016 | 82,875 | 130,141 |
| Graphics operating income | not stated | not stated | 5,085 | 9,156 |

Note: segment operating income sums to $139,297 million in fiscal 2026, against consolidated operating income of $130,387 million. The difference is unallocated corporate costs, which the 10-K does not allocate to segments. The fiscal 2022 segment split is not in this build; see the limits section.

Shares, in millions, split adjusted for the June 2024 10-for-1 stock split:

| Item | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 |
|---|---|---|---|---|---|
| Weighted average shares, basic | 24,960 | 24,870 | 24,690 | 24,555 | 24,359 |
| Weighted average shares, diluted | 25,350 | 25,070 | 24,940 | 24,804 | 24,514 |
| Shares outstanding at year end | not stated | 24,660 | 24,640 | 24,477 | 24,304 |

### Forecast assumptions, fiscal 2027 to fiscal 2031

| Item | FY2027 | FY2028 | FY2029 | FY2030 | FY2031 |
|---|---|---|---|---|---|
| Revenue growth | 35% | 25% | 18% | 12% | 8% |
| Operating margin | 58% | 57% | 56% | 55% | 54% |
| Tax rate | 16% | 16% | 16% | 16% | 16% |
| Depreciation, percent of revenue | 1.3% | 1.3% | 1.3% | 1.3% | 1.3% |
| Capital expenditures, percent of revenue | 2.8% | 2.8% | 2.8% | 2.8% | 2.8% |
| Operating working capital, percent of revenue | 14.7% | 14.7% | 14.7% | 14.7% | 14.7% |

Forecast results, $ millions:

| Item | FY2027 | FY2028 | FY2029 | FY2030 | FY2031 |
|---|---|---|---|---|---|
| Revenue | 291,516 | 364,395 | 429,987 | 481,585 | 520,112 |
| Operating income | 169,079 | 207,705 | 240,792 | 264,872 | 280,860 |
| NOPAT | 142,027 | 174,473 | 202,266 | 222,492 | 235,923 |
| Depreciation | 3,790 | 4,737 | 5,590 | 6,261 | 6,761 |
| Capital expenditures | 8,162 | 10,203 | 12,040 | 13,484 | 14,563 |
| Change in operating working capital | 10,968 | 10,713 | 9,642 | 7,585 | 5,663 |
| Free cash flow | 126,686 | 158,293 | 186,174 | 207,684 | 222,458 |

### WACC inputs

- Risk free rate: 4.85 percent, the 10 year Treasury yield on November 25, 2026, from the US Treasury daily par yield curve.
- Beta: 2.25, the 5 year beta from stockanalysis.com. The 1 year beta from Finnhub was 2.41, shown for comparison only.
- Equity risk premium: 5.0 percent, an assumption, not a market quote.
- Cost of equity: 16.10 percent, from CAPM, 4.85 percent plus 2.25 times 5.0 percent.
- Pre-tax cost of debt: 5.0 percent, an assumption, the risk free rate plus a small spread, rounded.
- Tax rate: 16.0 percent, near the fiscal 2026 effective rate of 15.1 percent.
- After-tax cost of debt: 4.20 percent.
- Market value of equity: $3,628,587 million, $149.30 times 24,304 million shares.
- Debt for the weights: $11,412 million, short-term debt $999 million plus long-term debt $7,469 million plus operating lease liabilities $2,944 million.
- Weight of equity: 99.69 percent. Weight of debt: 0.31 percent.
- WACC: 16.06 percent.

### Bridge from enterprise value to equity value, $ millions

- Enterprise value: $1,364,120 million
- Add cash and equivalents: $10,605 million
- Add marketable securities: $51,951 million
- Less short-term debt: $999 million
- Less long-term debt: $7,469 million
- Less operating lease liabilities: $2,944 million
- Net cash: $51,144 million
- Equity value: $1,415,264 million
- Shares outstanding: 24,304 million
- Implied share price: $58.23

## Verification

All checks were run on November 27, 2026, from a clean state:

1. All six notebooks were re-executed with nbconvert. Zero errors in all six. Error counts were read from the executed notebook files: 0 in each.
2. The income statement ties exactly in every year: revenue less cost of revenue equals gross profit; gross profit less research, sales, and the fiscal 2023 acquisition termination cost equals operating income; operating income plus other income equals income before tax; pre-tax income less tax equals net income.
3. The balance sheet ties exactly in every year: total assets equal total liabilities plus total shareholders equity. The Excel Checks sheet confirms this for all five years.
4. Free cash flow ties exactly in every year: operating cash flow less purchases of property, equipment and intangible assets equals free cash flow.
5. Revenue by market sums to total revenue in every year.
6. The Excel model was recalculated with LibreOffice headless. WACC 16.0627 percent, enterprise value $1,364,120 million, equity value $1,415,264 million, implied share price $58.23. All ten checks on the Checks sheet read 0.
7. The Python DCF in notebook 05 and the Excel DCF agree exactly: implied share price $58.2317 in both, enterprise value $1,364,120 million in both.
8. The sensitivity grids in notebook 06 and in the Excel model agree: at WACC 16.06 percent and terminal growth 2.5 percent, $58.23; at WACC 10 percent, $107.17; at WACC 20 percent, $44.75. The exit multiple grid agrees too: 20 times fiscal 2031 EBITDA gives $137.77 at the base WACC in both.
9. A grep for the em dash character across all text files in the project returned 0 matches.
10. No number in the headline findings lacks a source. Every historical number is traced to a 10-K filing in PROVENANCE.md. Every assumption is labelled as an assumption in the Inputs sheet and in this report.

## How the numbers were chosen, and what I would change first

Revenue growth fades from 35 percent to 8 percent because fiscal 2024 to fiscal 2026 growth of 125.9, 114.2, and 65.5 percent cannot continue at a company of this size, and the Data Center market is lumpy: a few cloud customers drive most of it. The operating margin fades from 58 percent to 54 percent because the fiscal 2026 margin of 60.4 percent already reflects a $4.5 billion H20 inventory charge in the first quarter of fiscal 2026, and because competition and pricing pressure are the normal direction for a 60 percent margin. The tax rate of 16 percent sits just above the fiscal 2026 effective rate of 15.1 percent and above the five year average, which is distorted by the fiscal 2022 and fiscal 2023 rates of 1.9 percent and a tax benefit. Depreciation at 1.3 percent of revenue matches fiscal 2026 at 1.32 percent. Capital spending at 2.8 percent of revenue matches fiscal 2026 at 2.80 percent. Operating working capital at 14.7 percent of revenue matches fiscal 2024 to fiscal 2026 at 14.7, 14.5, and 14.8 percent.

If I were to challenge one thing first, it would be the beta. A 5 year beta of 2.25 is high, and it is measured over a period when Nvidia's price moved violently. The 1 year beta from Finnhub was 2.41, higher still, so the direction is not obviously wrong, but a beta is an estimate, not a filing. The second thing I would challenge is the forecast growth fade. If Data Center demand stays at fiscal 2026 levels for two more years, the price rises a lot. Both challenges are measurable in notebook 06 and in the Excel sensitivity sheets.

## Limits, stated plainly

- This is a learning project, not investment advice. It does not recommend buying, selling, or holding Nvidia.
- The valuation date is November 25, 2026. The share price, Treasury yield, and beta are from that date. Fiscal 2027 quarterly results, including the third quarter reported on November 19, 2026, are not used. The model starts from the fiscal 2026 10-K only.
- The cost of debt is an assumption, because Nvidia's interest expense is tiny and its debt is small. The market value of debt is proxied by book value.
- Non-marketable equity securities of $22,251 million at January 25, 2026 are not added separately in the bridge. They are treated as part of the operating business in this model. That is a simplification.
- Other income in fiscal 2026 includes $8,918 million of gains on non-marketable and publicly held equity securities. Those gains lift pre-tax income and net income, but they do not enter free cash flow through operating income, so they do not inflate the DCF directly. They do make the net margin look higher than the operating business alone would suggest.
- The segment revenue and operating income split starts in fiscal 2023. The fiscal 2022 segment split was not pulled for this build.
- Share repurchases for fiscal 2022 and dividends for fiscal 2022 and fiscal 2023 are left blank in the cash flow CSV because they were not verified from the filings pulled for this build. They are not used anywhere in the valuation.
- The terminal value is 58.5 percent of the enterprise value. That means most of the answer comes from the assumption about growth after fiscal 2031, not from the five forecast years. That is normal for a DCF, and it is why the sensitivity notebook exists.
- No language model was trained or used. The numbers come from filings and the market sources named in PROVENANCE.md.

## Files created

- `README.md`, `BUILD_REPORT.md`, `PROVENANCE.md`, `requirements.txt`, `.gitignore`
- `data/processed/`: 8 CSVs
- `data/raw/`: SEC EDGAR company facts file, SEC submissions file, fiscal 2026 10-K, fiscal 2024 10-K
- `notebooks/`: 01 to 06, executed, zero errors
- `results/`: 8 CSVs
- `charts/` and `docs/charts/`: 8 PNGs each
- `docs/index.html`: story site
- `model/nvidia_dcf.xlsx`: formula driven Excel model, 11 sheets
- `scripts/`: `build_data.py`, `make_charts.py`, `build_excel.py`, `build_notebooks.py`, `run_notebooks.sh`
