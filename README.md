# Nvidia Inc. (NVDA, NASDAQ): a discounted cash flow valuation

I am Jesus Avalos. I wanted to answer one question with real numbers, not with a feeling: what is one Nvidia share worth if I value the whole company on the cash it can generate? I built this project from Nvidia's own 10-K filings, fiscal years 2022 to 2026, and I show every step, so you can check my work and change my assumptions to see how the answer moves.

This is a learning portfolio project. It is not investment advice. Do not buy or sell Nvidia on the basis of this model.

## The question, and why it matters

Nvidia is the company behind the AI boom. Its revenue went from $26,914 million in fiscal 2022 to $215,938 million in fiscal 2026, about 8 times bigger in four years. The market price on November 25, 2026 was $149.30 a share, after a fall of almost 39 percent from the 52 week high of $243.37. A price that moves that fast asks for a check: what would the company have to earn, and at what discount rate, for the price to make sense? A discounted cash flow, a DCF, is the standard way analysts answer that. You forecast the cash the business will generate, shrink each future year back to today at a discount rate, and divide what is left by the number of shares. That is what I did here, for the first time, end to end.

## What I did

I pulled Nvidia's filings from SEC EDGAR, the public database of the US Securities and Exchange Commission. I used the company facts API for CIK 1045810 and the filed 10-K documents for fiscal 2024 and fiscal 2026. I built five years of history, fiscal 2022 to fiscal 2026, in six notebooks, then a formula driven Excel model, then eight charts and this story site. Nvidia's fiscal year ends in late January, so fiscal 2026 ended on January 25, 2026, and fiscal 2027 ends in late January 2027.

The six notebooks run in order:

1. `01_historical_financials.ipynb`: the history from the filings, with every tie checked.
2. `02_revenue_and_margin_drivers.ipynb`: revenue by market and by segment, and what drives the margin.
3. `03_free_cash_flow_build.ipynb`: free cash flow, built two ways and reconciled.
4. `04_wacc.ipynb`: the discount rate, from CAPM.
5. `05_dcf_valuation.ipynb`: the forecast, the discounting, the bridge to one share.
6. `06_sensitivity.ipynb`: what would change the answer.

The Excel model is `model/nvidia_dcf.xlsx`. Every result cell is a formula. Change a blue input cell and the whole model moves. The Checks sheet must read 0 on every line.

## What I found

Nvidia in fiscal 2026, ended January 25, 2026:

- Revenue $215,938 million, up 65.5 percent on fiscal 2025. Four year compound growth, fiscal 2022 to fiscal 2026, was 68.3 percent a year.
- Data Center was $193,737 million, 89.7 percent of revenue. In fiscal 2022 it was 39.4 percent. Gaming was $16,042 million, 7.4 percent, down from 46.3 percent in fiscal 2022, even though Gaming revenue itself grew.
- Gross margin 71.1 percent. Operating margin 60.4 percent. Net income $120,067 million, 55.6 percent of revenue.
- Operating cash flow $102,718 million. Capital spending, purchases of property and equipment and intangible assets, was $6,042 million, 2.8 percent of revenue. Free cash flow was $96,676 million, 44.8 percent of revenue.
- The balance sheet at January 25, 2026: total assets $206,803 million, total liabilities $49,510 million, shareholders equity $157,293 million. Cash plus marketable securities was $62,556 million, against $8,468 million of debt and $2,944 million of operating lease liabilities.

The valuation, at November 25, 2026:

- WACC 16.06 percent. Cost of equity 16.10 percent, from a risk free rate of 4.85 percent, the 10 year Treasury yield on November 25, 2026, plus a beta of 2.25 times a 5 percent equity risk premium. Debt is 0.31 percent of total capital, so the cost of debt barely matters.
- Forecast free cash flow grows from $126,686 million in fiscal 2027 to $222,458 million in fiscal 2031. Revenue grows from $215,938 million to $520,112 million, with growth fading from 35 percent to 8 percent and the operating margin fading from 58 percent to 54 percent.
- Present value of the five forecast years: $565,828 million. Terminal value: $1,681,222 million, worth $798,292 million today at a terminal growth rate of 2.5 percent. The terminal value is 58.5 percent of the enterprise value.
- Enterprise value: $1,364,120 million. Net cash: $51,144 million. Equity value: $1,415,264 million.
- Implied share price: $58.23, on 24,304 million shares outstanding. The market close on November 25, 2026 was $149.30, so the model price is 61.0 percent below the market price.

That gap is the finding, and I do not hide it. The market price implies a WACC of about 7.92 percent on my cash flows, at 2.5 percent terminal growth. My WACC is 16.06 percent because the 5 year beta is 2.25. At a 10 percent WACC the model price would be $107.17. At a 20 percent WACC it would be $44.75. Terminal growth barely moves it: from 1.5 percent to 3.5 percent, the price moves from $55.68 to $61.19 at the base WACC. An exit multiple check tells the same story from the other side: valuing fiscal 2031 EBITDA of $287,622 million at 20 times gives $137.77 a share at the base WACC, and at 30 times it gives $193.96. So the argument about Nvidia's price is really an argument about the discount rate and the exit multiple, not about next year's revenue.

## Who this helps

It helps me, first, because I can now open a 10-K, pull the three statements, build free cash flow, price risk with CAPM, and run a DCF without copying someone else's spreadsheet. It helps a recruiter see that I can do the work analysts actually do: read a filing, build a model from scratch, and defend the assumptions. It helps a beginner because every notebook explains each step in plain words before it runs any code, and every number carries its source and its fiscal year.

## How to run it

You need Python 3 and the packages in `requirements.txt`: pandas, matplotlib, openpyxl.

```bash
pip install -r requirements.txt
python3 scripts/build_data.py
python3 scripts/make_charts.py
python3 scripts/build_excel.py
```

Then run the notebooks in order, 01 to 06, in Jupyter. Each notebook reads `data/processed/` and writes its results to `results/`. Or run them all from the command line:

```bash
bash scripts/run_notebooks.sh
```

The Excel model is `model/nvidia_dcf.xlsx`. Open it, go to the Inputs sheet, change a blue cell, and watch the DCF sheet move. The Checks sheet must read 0 on every line.

## The honest limits, read this before you quote a price

This is a model, not a prediction. The implied price of $58.23 depends entirely on the assumptions on the Inputs sheet, and the sensitivity notebook shows how far it moves when they change. The two biggest are the beta of 2.25, which sets the WACC, and the forecast that revenue growth fades from 35 percent to 8 percent over five years. If you believe Nvidia's beta should be lower, or its growth should stay higher for longer, your price will be higher. Say which assumption you changed and by how much, or the price means nothing.

The valuation date is November 25, 2026, the last trading day before Thanksgiving. The share price, the Treasury yield, and the beta are all from that date. Fiscal 2027 was already three quarters over by then, and this model does not use any fiscal 2027 quarterly results. It starts from the fiscal 2026 10-K only. That is a choice, stated here so it can be challenged.

Other limits: the cost of debt is an assumption, 5.0 percent before tax, because Nvidia's interest expense is tiny and its debt is small. The market value of debt is proxied by book value. Operating leases are included in debt for the WACC weights and in the bridge from enterprise value to equity value. Non-marketable equity securities of $22,251 million on the balance sheet are not added separately in the bridge; they are part of the operating business in this model, which is a simplification, and it is flagged in BUILD_REPORT.md. The segment split in `data/processed/revenue_by_segment.csv` starts in fiscal 2023, because the fiscal 2023 10-K segment table was not pulled for this build. Share counts are split adjusted for the June 2024 10-for-1 stock split. Other income in fiscal 2026 includes $8,918 million of gains on non-marketable and publicly held equity securities, which flatters pre-tax income but does not enter free cash flow through operating income, so it does not inflate the DCF directly.

No language model was trained or used here. The numbers come from filings and from the market sources named in PROVENANCE.md. Nothing in this repo is investment advice, and nothing here promises a return.

## Files

- `scripts/build_data.py`: writes the tidy CSVs in `data/processed/` from the verified filing numbers.
- `scripts/make_charts.py`: builds the 8 charts in `charts/` and `docs/charts/`.
- `scripts/build_excel.py`: builds `model/nvidia_dcf.xlsx` with live formulas.
- `scripts/build_notebooks.py`: generates notebooks 01 to 06.
- `scripts/run_notebooks.sh`: executes all six notebooks in order.
- `notebooks/`: 01 to 06, executed, zero errors.
- `data/processed/`: 8 small tidy CSVs of the historical financials, market inputs, and forecast assumptions.
- `data/raw/`: the SEC EDGAR company facts file and the filed 10-K documents used to verify the numbers.
- `results/`: the CSV outputs of the six notebooks.
- `charts/` and `docs/charts/`: 8 charts.
- `docs/index.html`: the story site, one chapter per notebook.
- `model/nvidia_dcf.xlsx`: the formula driven Excel model.
- `BUILD_REPORT.md`: exact inputs, sources, assumptions, and verification.
- `PROVENANCE.md`: every data source, filing, and date pulled.
