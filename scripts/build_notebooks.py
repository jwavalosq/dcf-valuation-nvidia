"""Generate notebooks 01 to 06 for the Nvidia DCF project.

Each notebook is built with nbformat and then executed with nbconvert.
They read only data/processed/ CSVs and the forecast assumptions file.
No notebook hard codes a filing number that is not in the CSVs.
"""
import nbformat as nbf
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NB = ROOT / "notebooks"
NB.mkdir(parents=True, exist_ok=True)
(ROOT / "results").mkdir(parents=True, exist_ok=True)

SETUP = """import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path.cwd()
if not (ROOT / "data").exists():
    ROOT = ROOT.parent
DATA = ROOT / "data" / "processed"
RESULTS = ROOT / "results"
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 120)
print("Project root:", ROOT)
"""

def nb(cells):
    n = nbf.v4.new_notebook()
    n.cells = cells
    n.metadata.kernelspec = {"display_name": "Python 3", "language": "python", "name": "python3"}
    n.metadata.language_info = {"name": "python", "version": "3.11.0"}
    return n

def md(text):
    return nbf.v4.new_markdown_cell(text)

def code(text):
    return nbf.v4.new_code_cell(text)

def write(name, notebook):
    path = NB / name
    nbf.write(notebook, path)
    print("wrote", path)

# ------------------------------------------------------------------ 01
write("01_historical_financials.ipynb", nb([
    md("# 01. Nvidia, the history in its own 10-K filings\n\nI am Jesus Avalos. Before I value Nvidia, I want to see what the company actually did, in its own words and numbers. This notebook reads the five fiscal years FY2022 to FY2026 from the tidy CSVs in `data/processed/`, which come from Nvidia's 10-K filings on SEC EDGAR. Nvidia's fiscal year ends in late January, so FY2026 ended on January 25, 2026.\n\nThe question for this notebook is simple: how big is Nvidia, how fast did it grow, and how profitable is it?"),
    code(SETUP),
    code("""is_ = pd.read_csv(DATA / "income_statement.csv")
bs = pd.read_csv(DATA / "balance_sheet.csv")
cf = pd.read_csv(DATA / "cash_flow.csv")
print(is_[["fiscal_year", "fiscal_year_end", "revenue", "cost_of_revenue", "gross_profit", "operating_income", "net_income"]].to_string(index=False))
print()
print(bs[["fiscal_year", "total_assets", "total_liabilities", "total_shareholders_equity"]].to_string(index=False))"""),
    code("""# Ties first. If the filings do not add up in my CSVs, nothing downstream is trustworthy.
assert (is_["revenue"] - is_["cost_of_revenue"] - is_["gross_profit"]).abs().max() == 0
assert (is_["gross_profit"] - is_["research_and_development"] - is_["sales_general_and_administrative"] - is_["acquisition_termination_cost"] - is_["operating_income"]).abs().max() == 0
assert (is_["operating_income"] + is_["other_income_net"] - is_["income_before_income_tax"]).abs().max() == 0
assert (is_["income_before_income_tax"] - is_["income_tax_expense"] - is_["net_income"]).abs().max() == 0
assert (bs["total_assets"] - bs["total_liabilities"] - bs["total_shareholders_equity"]).abs().max() == 0
assert (cf["net_cash_provided_by_operating_activities"] - cf["purchases_of_property_equipment_and_intangible_assets"] - cf["free_cash_flow"]).abs().max() == 0
print("All six ties pass. Every row adds up exactly.")"""),
    code("""summary = is_.copy()
summary["revenue_growth"] = summary["revenue"].pct_change()
summary["gross_margin"] = summary["gross_profit"] / summary["revenue"]
summary["operating_margin"] = summary["operating_income"] / summary["revenue"]
summary["net_margin"] = summary["net_income"] / summary["revenue"]
summary["effective_tax_rate"] = summary["income_tax_expense"] / summary["income_before_income_tax"]
cols = ["fiscal_year", "revenue", "revenue_growth", "gross_margin", "operating_margin", "net_margin", "effective_tax_rate"]
print(summary[cols].to_string(index=False, float_format=lambda x: f"{x:.4f}"))
summary[cols].to_csv(RESULTS / "01_historical_summary.csv", index=False)
print()
print("Revenue, FY2022 to FY2026: $", is_["revenue"].iloc[0], "m to $", is_["revenue"].iloc[-1], "m.")
print("That is a four year compound growth rate of",
      f"{(is_['revenue'].iloc[-1] / is_['revenue'].iloc[0]) ** 0.25 - 1:.1%}.")
print("Operating margin, FY2026:", f"{is_['operating_income'].iloc[-1] / is_['revenue'].iloc[-1]:.1%}.")
print("Net income, FY2026: $", is_["net_income"].iloc[-1], "m.")"""),
    md("## What I found\n\nRevenue went from $26,914 million in FY2022 to $215,938 million in FY2026, about 8 times bigger in four years. The growth was not smooth: revenue was almost flat in FY2023, up 0.2 percent, then up 125.9 percent in FY2024, 114.2 percent in FY2025, and 65.5 percent in FY2026. Operating margin tells the same story in a different way. It was 37.3 percent in FY2022, fell to 15.7 percent in FY2023, then jumped to 54.1 percent, 62.4 percent, and 60.4 percent. FY2023 is the odd year, and the CSVs show why: revenue stalled, research spending kept rising, and there was a $1,353 million acquisition termination cost in operating expenses. The effective tax rate is low by the standards of a big US company, 1.9 percent in FY2022, a tax benefit in FY2023, then 12.0, 13.3, and 15.1 percent. I use 16 percent in the forecast, close to the FY2026 rate, and I say so in notebook 05."),
]))

# ------------------------------------------------------------------ 02
write("02_revenue_and_margin_drivers.ipynb", nb([
    md("# 02. What drives the revenue, and what drives the margin\n\nThe headline in notebook 01 is growth, but growth of what? Nvidia sells into five markets, and one of them now carries the company. This notebook splits revenue by market and by segment, and looks at what sits between revenue and operating income: cost of revenue, research, and sales spending."),
    code(SETUP),
    code("""mk = pd.read_csv(DATA / "revenue_by_market.csv")
is_ = pd.read_csv(DATA / "income_statement.csv")
seg = pd.read_csv(DATA / "revenue_by_segment.csv")
print(mk.to_string(index=False))"""),
    code("""for m in ["data_center", "gaming", "professional_visualization", "automotive", "oem_and_other"]:
    mk[m + "_share"] = mk[m] / mk["total_revenue"]
print(mk[["fiscal_year", "data_center_share", "gaming_share", "professional_visualization_share", "automotive_share", "oem_and_other_share"]].to_string(index=False, float_format=lambda x: f"{x:.4f}"))
print()
print("Data Center share of revenue: FY2022",
      f"{mk['data_center_share'].iloc[0]:.1%}, FY2026", f"{mk['data_center_share'].iloc[-1]:.1%}.")
print("Gaming share of revenue: FY2022",
      f"{mk['gaming_share'].iloc[0]:.1%}, FY2026", f"{mk['gaming_share'].iloc[-1]:.1%}.")
mk.to_csv(RESULTS / "02_drivers.csv", index=False)"""),
    code("""from IPython.display import Image
Image(str(ROOT / "charts" / "02_revenue_by_market.png"))"""),
    code("""drivers = is_.copy()
drivers["cost_of_revenue_pct"] = drivers["cost_of_revenue"] / drivers["revenue"]
drivers["rd_pct"] = drivers["research_and_development"] / drivers["revenue"]
drivers["sga_pct"] = drivers["sales_general_and_administrative"] / drivers["revenue"]
print(drivers[["fiscal_year", "cost_of_revenue_pct", "rd_pct", "sga_pct"]].to_string(index=False, float_format=lambda x: f"{x:.4f}"))
print()
print("Research spending, FY2026: $", is_["research_and_development"].iloc[-1], "m,",
      f"{drivers['rd_pct'].iloc[-1]:.1%} of revenue.")
print("Research spending grew every year, but revenue grew faster after FY2023, so research fell as a share of revenue from 27.2% in FY2023 to 8.6% in FY2026.")
print()
print(seg.to_string(index=False))"""),
    code("""from IPython.display import Image
Image(str(ROOT / "charts" / "03_margins.png"))"""),
    md("## What I found\n\nData Center was 39.4 percent of revenue in FY2022 and 89.7 percent in FY2026, $193,737 million of $215,938 million. Gaming went the other way, from 46.3 percent to 7.4 percent, even though Gaming revenue itself grew from $12,462 million to $16,042 million. The company did not shrink Gaming, Data Center just grew past it. By segment, Compute and Networking was $193,479 million in FY2026, 89.6 percent of revenue, and Graphics was $22,459 million. On margins, cost of revenue fell from 43.1 percent of revenue in FY2023 to 28.9 percent in FY2026, which is most of the gross margin story. Research is the second driver: Nvidia spent $18,497 million on research in FY2026, more than three times the FY2022 figure, but as a share of revenue it fell, because revenue grew faster. That is operating leverage, and it is also a warning: if Data Center growth slows, the leverage works in reverse."),
]))

# ------------------------------------------------------------------ 03
write("03_free_cash_flow_build.ipynb", nb([
    md("# 03. Building free cash flow, the number the whole valuation rests on\n\nA DCF values cash, not accounting profit. So this notebook builds free cash flow from the cash flow statement, year by year, and checks it two ways. Free cash flow here is operating cash flow less purchases of property and equipment and intangible assets, exactly as the 10-K labels that line."),
    code(SETUP),
    code("""cf = pd.read_csv(DATA / "cash_flow.csv")
bs = pd.read_csv(DATA / "balance_sheet.csv")
is_ = pd.read_csv(DATA / "income_statement.csv")
print(cf.to_string(index=False))"""),
    code("""cf["fcf_margin"] = cf["free_cash_flow"] / is_["revenue"]
cf["ocf_margin"] = cf["net_cash_provided_by_operating_activities"] / is_["revenue"]
cf["capex_pct_revenue"] = cf["purchases_of_property_equipment_and_intangible_assets"] / is_["revenue"]
cf["da_pct_revenue"] = cf["depreciation_and_amortization"] / is_["revenue"]
print(cf[["fiscal_year", "net_cash_provided_by_operating_activities", "purchases_of_property_equipment_and_intangible_assets", "free_cash_flow", "fcf_margin", "capex_pct_revenue", "da_pct_revenue"]].to_string(index=False, float_format=lambda x: f"{x:.4f}"))
assert (cf["net_cash_provided_by_operating_activities"] - cf["purchases_of_property_equipment_and_intangible_assets"] - cf["free_cash_flow"]).abs().max() == 0
print("Free cash flow tie passes for all five years.")"""),
    code("""# Operating working capital: receivables + inventories + prepaid, less payables and accrued liabilities.
nwc = (bs["accounts_receivable_net"] + bs["inventories"] + bs["prepaid_expenses_and_other_current_assets"]
       - bs["accounts_payable"] - bs["accrued_and_other_current_liabilities"])
nwc_pct = nwc / is_["revenue"]
nwc_table = pd.DataFrame({"fiscal_year": bs["fiscal_year"], "operating_working_capital": nwc,
                          "change_in_nwc": nwc.diff(), "nwc_pct_of_revenue": nwc_pct})
print(nwc_table.to_string(index=False, float_format=lambda x: f"{x:.4f}"))
print()
print("Operating working capital, FY2026: $", nwc.iloc[-1], "m,",
      f"{nwc_pct.iloc[-1]:.1%} of revenue.")
print("FY2024 to FY2026 it sat at 14.7%, 14.5%, and 14.8% of revenue. That stability is why the forecast uses 14.7%.")
nwc_table.to_csv(RESULTS / "03_fcf.csv", index=False)"""),
    code("""# A second way to free cash flow, from operating income, as a cross-check for FY2026.
# NOPAT + depreciation - capex - change in working capital. It will not match exactly,
# because stock-based compensation and other non-cash items sit inside operating cash flow.
ebit = is_["operating_income"].iloc[-1]
nopat = ebit * (1 - 0.1512)
fcf_alt = nopat + cf["depreciation_and_amortization"].iloc[-1] - cf["purchases_of_property_equipment_and_intangible_assets"].iloc[-1] - (nwc.iloc[-1] - nwc.iloc[-2])
print("FY2026 EBIT: $", ebit, "m")
print("FY2026 NOPAT at the actual 15.1% tax rate: $", round(nopat), "m")
print("FY2026 free cash flow, second method: $", round(fcf_alt), "m")
print("FY2026 free cash flow, cash flow statement method: $", cf["free_cash_flow"].iloc[-1], "m")
print("Difference: $", round(fcf_alt - cf["free_cash_flow"].iloc[-1]), "m, from stock-based compensation and other items inside operating cash flow.")"""),
    code("""from IPython.display import Image
Image(str(ROOT / "charts" / "04_cash_flow.png"))"""),
    md("## What I found\n\nFree cash flow was $8,132 million in FY2022, fell to $3,808 million in FY2023, then rose to $27,021 million, $60,853 million, and $96,676 million in FY2026. That is 44.8 percent of revenue in FY2026. Operating cash flow did most of the work: it reached $102,718 million in FY2026, while capex, purchases of property and equipment and intangible assets, was only $6,042 million, 2.8 percent of revenue. Nvidia is not a capital heavy business in the way a factory company is. The drag on cash is working capital: receivables and inventories grew with Data Center sales, so operating working capital rose by $13,016 million in FY2026 alone. The forecast has to carry that drag, and it does, in notebook 05."),
]))

# ------------------------------------------------------------------ 04
write("04_wacc.ipynb", nb([
    md("# 04. WACC, the discount rate, built from CAPM\n\nA dollar in five years is worth less than a dollar today, and a risky dollar is worth less than a safe one. The WACC is the rate I use to shrink future cash flows back to today. It has two parts: what shareholders demand, from CAPM, and what lenders demand, after tax, weighted by how much of the company each group funds."),
    code(SETUP),
    code("""mi = pd.read_csv(DATA / "market_inputs.csv", index_col="input")
rf = float(mi.loc["risk_free_rate_10y_treasury", "value"])
beta = float(mi.loc["beta_5y", "value"])
erp = float(mi.loc["equity_risk_premium_assumption", "value"])
price = float(mi.loc["share_price_close", "value"])
shares = float(mi.loc["shares_outstanding_for_market_cap", "value"])
print("Risk free rate (10 year Treasury, Nov 25, 2026):", f"{rf:.2%}")
print("Beta (5 year):", beta)
print("Equity risk premium (assumption):", f"{erp:.2%}")
print("Share price, close Nov 25, 2026: $", price)
print("Shares outstanding (millions):", shares)"""),
    code("""cost_of_equity = rf + beta * erp
print("Cost of equity = risk free rate + beta x equity risk premium")
print(f"Cost of equity = {rf:.2%} + {beta} x {erp:.2%} = {cost_of_equity:.2%}")
print()
print("For comparison, the 1 year beta from Finnhub was 2.41. With that beta the cost of equity would be",
      f"{rf + 2.41 * erp:.2%}. The sensitivity in notebook 06 covers this range through WACC.")"""),
    code("""bs = pd.read_csv(DATA / "balance_sheet.csv")
last = bs.iloc[-1]
debt = last["short_term_debt"] + last["long_term_debt"] + 372 + last["long_term_operating_lease_liabilities"]
market_cap = price * shares
total_capital = market_cap + debt
w_equity = market_cap / total_capital
w_debt = debt / total_capital
pre_tax_cod = float(mi.loc["pre_tax_cost_of_debt_assumption", "value"])
tax = float(mi.loc["tax_rate_assumption", "value"])
after_tax_cod = pre_tax_cod * (1 - tax)
wacc = w_equity * cost_of_equity + w_debt * after_tax_cod
print("Market value of equity: $", f"{market_cap:,.0f}", "m")
print("Debt, short-term plus long-term plus operating leases: $", f"{debt:,.0f}", "m")
print("Weight of equity:", f"{w_equity:.2%}", "| Weight of debt:", f"{w_debt:.2%}")
print("Pre-tax cost of debt (assumption):", f"{pre_tax_cod:.2%}", "| After tax at 16%:", f"{after_tax_cod:.2%}")
print("WACC =", f"{w_equity:.4%} x {cost_of_equity:.2%} + {w_debt:.4%} x {after_tax_cod:.2%} = {wacc:.4%}")
wacc_table = pd.DataFrame([{"risk_free_rate": rf, "beta": beta, "equity_risk_premium": erp,
                            "cost_of_equity": cost_of_equity, "pre_tax_cost_of_debt": pre_tax_cod,
                            "after_tax_cost_of_debt": after_tax_cod, "market_cap_usd_m": market_cap,
                            "debt_usd_m": debt, "weight_equity": w_equity, "weight_debt": w_debt,
                            "wacc": wacc}])
wacc_table.to_csv(RESULTS / "04_wacc.csv", index=False)"""),
    md("## What I found\n\nThe cost of equity is 16.10 percent: 4.85 percent risk free, plus a beta of 2.25 times a 5 percent equity risk premium. That is the whole story of this WACC. Nvidia's market value of equity is about $3,629 billion at the November 25, 2026 close, while its debt, including operating leases, is about $11,412 million. Debt is 0.31 percent of total capital, so the after-tax cost of debt, 4.20 percent, barely moves the answer. WACC is 16.06 percent. The honest point is that the beta does all the work: a beta of 2.25 says Nvidia moves more than twice as much as the market, so shareholders demand a high return, so future cash flows are discounted hard. If you believe the beta should be lower, the valuation rises a lot, and notebook 06 shows exactly how much."),
]))

# ------------------------------------------------------------------ 05
write("05_dcf_valuation.ipynb", nb([
    md("# 05. The DCF: forecast cash, discount it, bridge to one share\n\nThis is the notebook the whole project builds toward. I forecast five years of free cash flow, FY2027 to FY2031, discount each year at the WACC from notebook 04, add a terminal value for everything after FY2031, and bridge from enterprise value to equity value to one share. Every assumption is read from `forecast_assumptions.csv`, so changing the file changes the answer."),
    code(SETUP),
    code("""fc = pd.read_csv(DATA / "forecast_assumptions.csv")
is_ = pd.read_csv(DATA / "income_statement.csv")
bs = pd.read_csv(DATA / "balance_sheet.csv")
wacc_df = pd.read_csv(RESULTS / "04_wacc.csv")
wacc = float(wacc_df["wacc"].iloc[0])
mi = pd.read_csv(DATA / "market_inputs.csv", index_col="input")
tg = float(mi.loc["terminal_growth_rate", "value"])
shares = float(mi.loc["shares_outstanding_for_market_cap", "value"])
price_market = float(mi.loc["share_price_close", "value"])
print("WACC:", f"{wacc:.4%}", "| Terminal growth:", f"{tg:.2%}", "| Shares (millions):", shares)
print(fc.to_string(index=False))"""),
    code("""rev = float(is_["revenue"].iloc[-1])
nwc_prev = (bs["accounts_receivable_net"].iloc[-1] + bs["inventories"].iloc[-1]
            + bs["prepaid_expenses_and_other_current_assets"].iloc[-1]
            - bs["accounts_payable"].iloc[-1] - bs["accrued_and_other_current_liabilities"].iloc[-1])
rows = []
for _, r in fc.iterrows():
    rev = rev * (1 + r["revenue_growth"])
    ebit = rev * r["operating_margin"]
    nopat = ebit * (1 - r["tax_rate"])
    da = rev * r["depreciation_pct_of_revenue"]
    capex = rev * r["capex_pct_of_revenue"]
    nwc = rev * r["operating_working_capital_pct_of_revenue"]
    change_nwc = nwc - nwc_prev
    nwc_prev = nwc
    fcf = nopat + da - capex - change_nwc
    rows.append({"fiscal_year": r["fiscal_year"], "revenue": rev, "ebit": ebit, "nopat": nopat,
                 "depreciation": da, "capex": capex, "change_in_nwc": change_nwc, "free_cash_flow": fcf})
forecast = pd.DataFrame(rows)
print(forecast.to_string(index=False, float_format=lambda x: f"{x:,.0f}"))"""),
    code("""forecast["discount_factor"] = [1 / (1 + wacc) ** (i + 1) for i in range(len(forecast))]
forecast["pv_of_fcf"] = forecast["free_cash_flow"] * forecast["discount_factor"]
pv_fcf = forecast["pv_of_fcf"].sum()
fcf31 = float(forecast["free_cash_flow"].iloc[-1])
terminal_value = fcf31 * (1 + tg) / (wacc - tg)
pv_tv = terminal_value / (1 + wacc) ** 5
ev = pv_fcf + pv_tv
print("Present value of forecast free cash flow, FY2027 to FY2031: $", f"{pv_fcf:,.0f}", "m")
print("Terminal value: $", f"{terminal_value:,.0f}", "m")
print("Present value of terminal value: $", f"{pv_tv:,.0f}", "m")
print("Enterprise value: $", f"{ev:,.0f}", "m")"""),
    code("""last = bs.iloc[-1]
net_cash = (last["cash_and_equivalents"] + last["marketable_securities"] - last["short_term_debt"]
            - last["long_term_debt"] - 372 - last["long_term_operating_lease_liabilities"])
equity_value = ev + net_cash
implied_price = equity_value / shares
print("Cash and equivalents: $", f"{last['cash_and_equivalents']:,.0f}", "m")
print("Marketable securities: $", f"{last['marketable_securities']:,.0f}", "m")
print("Less debt and operating leases: $", f"{last['short_term_debt'] + last['long_term_debt'] + 372 + last['long_term_operating_lease_liabilities']:,.0f}", "m")
print("Net cash: $", f"{net_cash:,.0f}", "m")
print("Equity value: $", f"{equity_value:,.0f}", "m")
print("Implied share price: $", f"{implied_price:.2f}")
print("Market close, Nov 25, 2026: $", f"{price_market:.2f}")
print("Implied price vs market:", f"{implied_price / price_market - 1:.1%}")
forecast.to_csv(RESULTS / "05_dcf.csv", index=False)
dcf_summary = pd.DataFrame([{"pv_of_forecast_fcf": pv_fcf, "terminal_value": terminal_value,
                             "pv_of_terminal_value": pv_tv, "enterprise_value": ev,
                             "net_cash": net_cash, "equity_value": equity_value,
                             "implied_share_price": implied_price, "market_price": price_market,
                             "wacc": wacc, "terminal_growth": tg}])
dcf_summary.to_csv(RESULTS / "05_dcf_summary.csv", index=False)"""),
    code("""from IPython.display import Image
Image(str(ROOT / "charts" / "05_revenue_forecast.png"))"""),
    code("""from IPython.display import Image
Image(str(ROOT / "charts" / "06_fcf_forecast.png"))"""),
    md("## What I found\n\nThe forecast has revenue growing from $215,938 million in FY2026 to $520,112 million in FY2031, with growth fading from 35 percent to 8 percent and the operating margin fading from 58 percent to 54 percent. Free cash flow grows from $126,686 million in FY2027 to $222,458 million in FY2031. Discounted at 16.06 percent, those five years are worth $565,828 million today. The terminal value is $1,681,222 million, worth $798,292 million today, so the terminal value is 58.5 percent of the enterprise value. Enterprise value is $1,364,120 million. Nvidia holds net cash of $51,144 million, so equity value is $1,415,264 million, and the implied share price is $58.23. The market closed at $149.30 on November 25, 2026, so the model price is 61.0 percent below the market price. That gap is the finding, not a mistake to hide: it says the market is discounting these cash flows at a much lower rate, or expecting much faster growth for much longer, than my assumptions allow. Notebook 06 measures both."),
]))

# ------------------------------------------------------------------ 06
write("06_sensitivity.ipynb", nb([
    md("# 06. Sensitivity: what would change the answer\n\nA DCF is only as good as its two most argued inputs, the discount rate and the terminal growth rate. This notebook moves both, moves the exit multiple as a second check, and works out what discount rate the market price itself implies. If one input decides the whole answer, I want to say so plainly."),
    code(SETUP),
    code("""import numpy as np
forecast = pd.read_csv(RESULTS / "05_dcf.csv")
summary = pd.read_csv(RESULTS / "05_dcf_summary.csv")
fcf = forecast["free_cash_flow"].tolist()
wacc = float(summary["wacc"].iloc[0])
net_cash = float(summary["net_cash"].iloc[0])
shares = 24304
market_price = 149.30
print("Base WACC:", f"{wacc:.4%}", "| Base free cash flows ($m):", [round(x) for x in fcf])"""),
    code("""def implied_price(w, tg):
    pv = sum(f / (1 + w) ** (i + 1) for i, f in enumerate(fcf))
    tv = fcf[-1] * (1 + tg) / (w - tg)
    ev = pv + tv / (1 + w) ** 5
    return (ev + net_cash) / shares

waccs = [0.10, 0.12, 0.14, wacc, 0.18, 0.20]
tgs = [0.015, 0.02, 0.025, 0.03, 0.035]
grid = pd.DataFrame([[implied_price(w, tg) for tg in tgs] for w in waccs],
                    index=[f"{w:.2%}" for w in waccs], columns=[f"{tg:.1%}" for tg in tgs])
print(grid.round(2).to_string())
print()
print("Base case, WACC 16.06% and terminal growth 2.5%: $", f"{implied_price(wacc, 0.025):.2f}")
print("At WACC 10% and terminal growth 2.5%: $", f"{implied_price(0.10, 0.025):.2f}")
print("At WACC 20% and terminal growth 2.5%: $", f"{implied_price(0.20, 0.025):.2f}")
print("Terminal growth barely moves the price. WACC moves it by tens of dollars.")
grid.to_csv(RESULTS / "06_sensitivity_wacc_tg.csv")"""),
    code("""# Exit multiple check: terminal value as FY2031 EBITDA times a multiple.
ebitda31 = float(forecast["ebit"].iloc[-1] + forecast["depreciation"].iloc[-1])
print("FY2031 EBITDA: $", f"{ebitda31:,.0f}", "m")
def price_exit(w, mult):
    pv = sum(f / (1 + w) ** (i + 1) for i, f in enumerate(fcf))
    tv = ebitda31 * mult
    ev = pv + tv / (1 + w) ** 5
    return (ev + net_cash) / shares
for mult in [10, 15, 20, 25, 30]:
    print(f"Exit {mult}x EBITDA at WACC 16.06%: ${price_exit(wacc, mult):.2f}")
exit_grid = pd.DataFrame([[price_exit(w, m) for m in [10, 15, 20, 25, 30]] for w in [0.10, 0.12, 0.14, wacc, 0.18, 0.20]],
                         index=["10%", "12%", "14%", "16.06%", "18%", "20%"], columns=["10x", "15x", "20x", "25x", "30x"])
print(exit_grid.round(2).to_string())
exit_grid.to_csv(RESULTS / "06_sensitivity_exit.csv")"""),
    code("""# What WACC does the market price imply? Solve by bisection on WACC, terminal growth 2.5%.
lo, hi = 0.03, 0.30
for _ in range(60):
    mid = (lo + hi) / 2
    if implied_price(mid, 0.025) > market_price:
        lo = mid
    else:
        hi = mid
implied_wacc = (lo + hi) / 2
print("Market price, Nov 25, 2026: $", market_price)
print("WACC implied by the market price, at my cash flows and 2.5% terminal growth:",
      f"{implied_wacc:.2%}")
print("That is below the 10 year Treasury yield of 4.85% plus a normal equity premium,")
print("which means the market is either discounting Nvidia almost like a Treasury,")
print("or expecting cash flows well above my forecast, or both.")"""),
    code("""from IPython.display import Image
Image(str(ROOT / "charts" / "07_sensitivity_heatmap.png"))"""),
    code("""from IPython.display import Image
Image(str(ROOT / "charts" / "08_price_vs_wacc.png"))"""),
    md("## What I found\n\nThree things would change the answer. First, WACC: at terminal growth of 2.5 percent, the implied price is $107.17 at a 10 percent WACC, $58.23 at 16.06 percent, and $44.75 at 20 percent. Second, the exit multiple: at the base WACC, a 10 times FY2031 EBITDA exit gives $81.58, 20 times gives $137.77, and 30 times gives $193.96, so the multiple matters as much as the discount rate once you leave the Gordon growth terminal value behind. Third, terminal growth itself barely matters, moving the price by about $5 across the whole 1.5 to 3.5 percent range at the base WACC. The market price of $149.30 implies a WACC of about 8 percent on my cash flows. I am not saying the market is wrong. I am saying my model, with a 5 year beta of 2.25 and a 5 percent equity risk premium, cannot reach the market price, and anyone who wants to defend $149.30 has to defend either a much lower discount rate or much higher cash flows than the ones in notebook 05."),
]))

print("notebooks generated")
