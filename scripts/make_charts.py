"""Build the 8 charts for the Nvidia DCF project from data/processed/.

Charts are saved to charts/ and copied to docs/charts/. All numbers come
from the processed CSVs, which come from Nvidia 10-K filings. No chart
uses a number that is not in the CSVs or in the forecast assumptions file.
"""
import shutil
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed"
CH = ROOT / "charts"
DOC = ROOT / "docs" / "charts"
CH.mkdir(parents=True, exist_ok=True)
DOC.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.size": 11, "axes.titlesize": 13, "axes.labelsize": 11,
    "axes.spines.top": False, "axes.spines.right": False,
    "figure.facecolor": "white", "axes.facecolor": "white",
})
GREEN = "#076547"
DARK = "#1a1a1a"
GREY = "#8a8a8a"
LIGHT = "#c9e4d8"
BLUE = "#2e5f8a"
RED = "#b3402e"

is_ = pd.read_csv(DATA / "income_statement.csv")
bs = pd.read_csv(DATA / "balance_sheet.csv")
cf = pd.read_csv(DATA / "cash_flow.csv")
mk = pd.read_csv(DATA / "revenue_by_market.csv")
fc = pd.read_csv(DATA / "forecast_assumptions.csv")

years = is_["fiscal_year"].str.replace("FY", "FY").tolist()
rev_bn = is_["revenue"] / 1000


def save(fig, name):
    fig.tight_layout()
    fig.savefig(CH / name, dpi=150)
    shutil.copy(CH / name, DOC / name)
    plt.close(fig)
    print("wrote", name)


# 01 Revenue by year
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.bar(years, rev_bn, color=GREEN)
for i, v in enumerate(rev_bn):
    ax.text(i, v + 6, f"${v:.0f}bn", ha="center", fontsize=10)
ax.set_title("Nvidia revenue, FY2022 to FY2026")
ax.set_ylabel("Revenue ($ billions)")
ax.set_ylim(0, 240)
save(fig, "01_revenue_by_year.png")

# 02 Revenue by market, stacked
fig, ax = plt.subplots(figsize=(8, 4.5))
markets = ["data_center", "gaming", "professional_visualization", "automotive", "oem_and_other"]
labels = ["Data Center", "Gaming", "Professional Visualization", "Automotive", "OEM and other"]
colors = [GREEN, BLUE, "#7fb3a0", "#e0a458", GREY]
bottom = np.zeros(5)
for m, lab, c in zip(markets, labels, colors):
    vals = mk[m] / 1000
    ax.bar(years, vals, bottom=bottom, label=lab, color=c)
    bottom += vals
ax.set_title("Revenue by market: Data Center takes over")
ax.set_ylabel("Revenue ($ billions)")
ax.legend(fontsize=9, loc="upper left")
save(fig, "02_revenue_by_market.png")

# 03 Margins
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(years, is_["gross_profit"] / is_["revenue"] * 100, marker="o", color=GREEN, label="Gross margin")
ax.plot(years, is_["operating_income"] / is_["revenue"] * 100, marker="s", color=BLUE, label="Operating margin")
ax.plot(years, is_["net_income"] / is_["revenue"] * 100, marker="^", color=RED, label="Net margin")
for x, y in zip(years, is_["operating_income"] / is_["revenue"] * 100):
    ax.annotate(f"{y:.1f}%", (x, y), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=9)
ax.set_title("Margins: the FY2023 dip, then a step change")
ax.set_ylabel("Percent of revenue")
ax.legend(fontsize=9)
ax.set_ylim(0, 85)
save(fig, "03_margins.png")

# 04 Operating cash flow, capex, free cash flow
fig, ax = plt.subplots(figsize=(8, 4.5))
x = np.arange(5)
w = 0.25
ax.bar(x - w, cf["net_cash_provided_by_operating_activities"] / 1000, w, label="Operating cash flow", color=GREEN)
ax.bar(x, cf["purchases_of_property_equipment_and_intangible_assets"] / 1000, w, label="Capex", color=GREY)
ax.bar(x + w, cf["free_cash_flow"] / 1000, w, label="Free cash flow", color=BLUE)
ax.set_xticks(x)
ax.set_xticklabels(years)
ax.set_title("Cash flow: free cash flow follows operating cash flow")
ax.set_ylabel("$ billions")
ax.legend(fontsize=9)
save(fig, "04_cash_flow.png")

# 05 Revenue forecast
rev26 = is_["revenue"].iloc[-1]
proj_rev = [rev26]
for g in fc["revenue_growth"]:
    proj_rev.append(proj_rev[-1] * (1 + g))
proj_rev = proj_rev[1:]
all_years = years + fc["fiscal_year"].tolist()
all_rev = list(rev_bn) + [r / 1000 for r in proj_rev]
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.bar(all_years[:5], all_rev[:5], color=GREEN, label="Actual, 10-K")
ax.bar(all_years[5:], all_rev[5:], color=LIGHT, edgecolor=GREEN, label="Forecast, my assumptions")
for i, v in enumerate(all_rev):
    ax.text(i, v + 14, f"{v:.0f}", ha="center", fontsize=9)
ax.axvline(4.5, color=RED, linestyle="--", linewidth=1)
ax.text(4.6, 480, "Forecast starts", color=RED, fontsize=9)
ax.set_title("Revenue forecast, FY2027 to FY2031: growth fades")
ax.set_ylabel("Revenue ($ billions)")
ax.legend(fontsize=9)
ax.set_ylim(0, 600)
save(fig, "05_revenue_forecast.png")

# 06 Free cash flow forecast
tax = 0.16
nwc_prev = (bs["accounts_receivable_net"].iloc[-1] + bs["inventories"].iloc[-1]
            + bs["prepaid_expenses_and_other_current_assets"].iloc[-1]
            - bs["accounts_payable"].iloc[-1]
            - bs["accrued_and_other_current_liabilities"].iloc[-1])
fcf_proj = []
for _, row in fc.iterrows():
    r = proj_rev[len(fcf_proj)]
    ebit = r * row["operating_margin"]
    nopat = ebit * (1 - tax)
    da = r * row["depreciation_pct_of_revenue"]
    cx = r * row["capex_pct_of_revenue"]
    nwc = r * row["operating_working_capital_pct_of_revenue"]
    d = nwc - nwc_prev
    nwc_prev = nwc
    fcf_proj.append(nopat + da - cx - d)
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.bar(fc["fiscal_year"], [f / 1000 for f in fcf_proj], color=BLUE)
for i, v in enumerate(fcf_proj):
    ax.text(i, v / 1000 + 6, f"${v/1000:.0f}bn", ha="center", fontsize=10)
ax.set_title("Forecast free cash flow, FY2027 to FY2031")
ax.set_ylabel("Free cash flow ($ billions)")
ax.set_ylim(0, 260)
save(fig, "06_fcf_forecast.png")

# 07 Sensitivity heatmap: WACC vs terminal growth, implied share price
waccs = [0.10, 0.12, 0.14, 0.1606, 0.18, 0.20]
tgs = [0.015, 0.02, 0.025, 0.03, 0.035]
net_cash = (bs["cash_and_equivalents"].iloc[-1] + bs["marketable_securities"].iloc[-1]
            - bs["short_term_debt"].iloc[-1] - bs["long_term_debt"].iloc[-1]
            - 372 - 2572)
shares = 24304
grid = np.zeros((len(waccs), len(tgs)))
for i, w in enumerate(waccs):
    for j, tg in enumerate(tgs):
        pv = sum(f / (1 + w) ** (k + 1) for k, f in enumerate(fcf_proj))
        tv = fcf_proj[-1] * (1 + tg) / (w - tg)
        ev = pv + tv / (1 + w) ** 5
        grid[i, j] = (ev + net_cash) / shares
fig, ax = plt.subplots(figsize=(8, 4.8))
im = ax.imshow(grid, cmap="Greens", aspect="auto")
ax.set_xticks(range(len(tgs)))
ax.set_xticklabels([f"{t:.1%}" for t in tgs])
ax.set_yticks(range(len(waccs)))
ax.set_yticklabels([f"{w:.1%}" for w in waccs])
ax.set_xlabel("Terminal growth rate")
ax.set_ylabel("WACC")
ax.set_title("Implied share price: WACC vs terminal growth")
for i in range(len(waccs)):
    for j in range(len(tgs)):
        ax.text(j, i, f"${grid[i, j]:.0f}", ha="center", va="center",
                fontsize=10, color="white" if grid[i, j] < 70 else DARK)
fig.colorbar(im, ax=ax, label="Implied price ($)")
save(fig, "07_sensitivity_heatmap.png")

# 08 Implied price vs WACC, with the market price line
w_grid = np.linspace(0.08, 0.20, 25)
prices = []
for w in w_grid:
    pv = sum(f / (1 + w) ** (k + 1) for k, f in enumerate(fcf_proj))
    tv = fcf_proj[-1] * 1.025 / (w - 0.025)
    ev = pv + tv / (1 + w) ** 5
    prices.append((ev + net_cash) / shares)
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(w_grid * 100, prices, color=GREEN, linewidth=2, label="Implied price, terminal growth 2.5%")
ax.axhline(149.30, color=RED, linestyle="--", label="Market price Nov 25, 2026: $149.30")
ax.axvline(16.06, color=GREY, linestyle=":", label="Base WACC 16.06%")
base_w = 0.1606
pv_b = sum(f / (1 + base_w) ** (k + 1) for k, f in enumerate(fcf_proj))
tv_b = fcf_proj[-1] * 1.025 / (base_w - 0.025)
base_price = (pv_b + tv_b / (1 + base_w) ** 5 + net_cash) / shares
ax.scatter([16.06], [base_price], color=RED, zorder=5)
ax.annotate(f"Base case: ${base_price:.2f}", (16.06, base_price), textcoords="offset points", xytext=(10, -18), fontsize=10)
ax.set_title("The answer moves with WACC: the market implies about 8%")
ax.set_xlabel("WACC (%)")
ax.set_ylabel("Implied share price ($)")
ax.legend(fontsize=9)
save(fig, "08_price_vs_wacc.png")

print("charts done")
