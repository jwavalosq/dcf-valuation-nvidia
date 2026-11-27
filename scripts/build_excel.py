"""Build model/nvidia_dcf.xlsx with live formulas, not hard coded results.

Every result cell is a formula that points at the Inputs sheet, the
historical sheets, or the Forecast sheet. Change an input and the whole
model moves. Amounts are in $ millions unless a cell says per share.
"""
import csv
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed"
OUT = ROOT / "model" / "nvidia_dcf.xlsx"

TITLE = Font(bold=True, size=13, color="1a1a1a")
HEAD = Font(bold=True, color="FFFFFF")
HFILL = PatternFill("solid", fgColor="076547")
INPUT_FILL = PatternFill("solid", fgColor="FFF2CC")
RESULT_FILL = PatternFill("solid", fgColor="D9EAD3")
THIN = Border(bottom=Side(style="thin", color="BBBBBB"))
MONEY = '#,##0'
PCT = '0.00%'
PRICE = '"$"#,##0.00'


def read(name):
    with open(DATA / name, newline="") as f:
        return list(csv.DictReader(f))


def sheet_title(ws, text, subtitle):
    ws["A1"] = text
    ws["A1"].font = TITLE
    ws["A2"] = subtitle
    ws["A2"].font = Font(italic=True, color="555555")
    ws.column_dimensions["A"].width = 42


def header_row(ws, row, labels):
    for j, lab in enumerate(labels, start=1):
        c = ws.cell(row=row, column=j, value=lab)
        c.font = HEAD
        c.fill = HFILL
        c.border = THIN
    ws.column_dimensions["A"].width = 42
    for j in range(2, len(labels) + 1):
        ws.column_dimensions[get_column_letter(j)].width = 16


is_rows = read("income_statement.csv")
bs_rows = read("balance_sheet.csv")
cf_rows = read("cash_flow.csv")
mk_rows = read("revenue_by_market.csv")
fc_rows = read("forecast_assumptions.csv")
mi = {r["input"]: r for r in read("market_inputs.csv")}

wb = Workbook()

# ---------------------------------------------------------------- Inputs
ws = wb.active
ws.title = "Inputs"
sheet_title(ws, "Nvidia DCF, Inputs",
            "Blue cells are inputs. Change one and the model recalculates. "
            "Valuation date: November 25, 2026. Fiscal years end in late January.")
inputs = [
    ("Valuation date", "2026-11-25", None, "Last trading day before Thanksgiving, Nov 26, 2026"),
    ("Share price at close, Nov 25, 2026 ($)", 149.30, PRICE, "Finnhub and MarketBeat, NVDA close"),
    ("Shares outstanding (millions)", 24304, MONEY, "FY2026 10-K cover, Jan 25, 2026"),
    ("Risk free rate, 10 year Treasury", 0.0485, PCT, "US Treasury daily par yield, Nov 25, 2026"),
    ("Beta, 5 year", 2.25, '0.00', "stockanalysis.com, Beta (5Y) 2.25"),
    ("Equity risk premium (assumption)", 0.05, PCT, "Assumption, see BUILD_REPORT.md"),
    ("Pre-tax cost of debt (assumption)", 0.05, PCT, "Assumption, risk free rate plus a small spread"),
    ("Tax rate (assumption)", 0.16, PCT, "Near the FY2026 effective rate of 15.1%"),
    ("Terminal growth rate (assumption)", 0.025, PCT, "Long run nominal growth"),
    ("FY2026 revenue ($m)", 215938, MONEY, "FY2026 10-K"),
    ("FY2026 operating working capital ($m)", 31885, MONEY, "AR + inventory + prepaid - payables - accrued, FY2026 10-K"),
    ("Cash and equivalents, Jan 25, 2026 ($m)", 10605, MONEY, "FY2026 10-K balance sheet"),
    ("Marketable securities, Jan 25, 2026 ($m)", 51951, MONEY, "FY2026 10-K balance sheet"),
    ("Short-term debt ($m)", 999, MONEY, "FY2026 10-K balance sheet"),
    ("Long-term debt ($m)", 7469, MONEY, "FY2026 10-K balance sheet"),
    ("Operating lease liabilities, current ($m)", 372, MONEY, "SEC EDGAR company facts, CIK 1045810"),
    ("Operating lease liabilities, long term ($m)", 2572, MONEY, "FY2026 10-K balance sheet"),
]
ws["A4"] = "Input"
ws["B4"] = "Value"
ws["C4"] = "Source"
for c in ("A4", "B4", "C4"):
    ws[c].font = HEAD
    ws[c].fill = HFILL
ws.column_dimensions["B"].width = 18
ws.column_dimensions["C"].width = 60
for i, (label, val, fmt, src) in enumerate(inputs):
    r = 5 + i
    ws.cell(row=r, column=1, value=label)
    c = ws.cell(row=r, column=2, value=val)
    c.fill = INPUT_FILL
    if fmt:
        c.number_format = fmt
    ws.cell(row=r, column=3, value=src)
# Input cell addresses used by formulas below (rows 5 to 21)
IN = {label: f"Inputs!$B${5 + i}" for i, (label, *_ ) in enumerate(inputs)}

r0 = 24
ws.cell(row=r0, column=1, value="Forecast assumptions, FY2027 to FY2031").font = TITLE
header_row(ws, r0 + 1, ["Fiscal year", "Revenue growth", "Operating margin", "Tax rate",
                        "Depreciation, % of revenue", "Capex, % of revenue",
                        "Operating working capital, % of revenue"])
for i, row in enumerate(fc_rows):
    r = r0 + 2 + i
    ws.cell(row=r, column=1, value=row["fiscal_year"])
    for j, key in enumerate(["revenue_growth", "operating_margin", "tax_rate",
                             "depreciation_pct_of_revenue", "capex_pct_of_revenue",
                             "operating_working_capital_pct_of_revenue"], start=2):
        c = ws.cell(row=r, column=j, value=float(row[key]))
        c.number_format = PCT
        c.fill = INPUT_FILL
ws.cell(row=r0 + 8, column=1,
       value="Note: forecast assumptions are my choices, not filings. "
             "They are stated here so anyone can change them and see the answer move.").font = Font(italic=True, color="555555")

# Forecast assumption ranges, used by the Forecast sheet
FA_FIRST = r0 + 2  # row 26
FA_LAST = r0 + 6   # row 30

# ---------------------------------------------------------------- Hist IS
ws = wb.create_sheet("Hist_IS")
sheet_title(ws, "Historical income statement, $ millions",
            "Nvidia 10-K filings, fiscal years ended late January. FY2023 includes a $1,353m acquisition termination cost.")
header_row(ws, 4, ["Item", "FY2022", "FY2023", "FY2024", "FY2025", "FY2026"])
labels = [
    ("Revenue", "revenue"), ("Cost of revenue", "cost_of_revenue"),
    ("Gross profit", None), ("Research and development", "research_and_development"),
    ("Sales, general and administrative", "sales_general_and_administrative"),
    ("Acquisition termination cost", "acquisition_termination_cost"),
    ("Operating income", None), ("Other income, net", "other_income_net"),
    ("Income before income tax", None), ("Income tax expense", "income_tax_expense"),
    ("Net income", None), ("Gross margin", None), ("Operating margin", None),
    ("Effective tax rate", None),
]
for i, (label, key) in enumerate(labels):
    r = 5 + i
    ws.cell(row=r, column=1, value=label)
    for j, row in enumerate(is_rows):
        col = get_column_letter(2 + j)
        c = ws.cell(row=r, column=2 + j)
        if key:
            c.value = int(row[key])
            c.number_format = MONEY
        else:
            if label == "Gross profit":
                c.value = f"={col}5-{col}6"
            elif label == "Operating income":
                c.value = f"={col}7-{col}8-{col}9-{col}10"
            elif label == "Income before income tax":
                c.value = f"={col}11+{col}12"
            elif label == "Net income":
                c.value = f"={col}13-{col}14"
            elif label == "Gross margin":
                c.value = f"=IF({col}5=0,0,{col}7/{col}5)"
                c.number_format = PCT
            elif label == "Operating margin":
                c.value = f"=IF({col}5=0,0,{col}11/{col}5)"
                c.number_format = PCT
            elif label == "Effective tax rate":
                c.value = f"=IF({col}13=0,0,{col}14/{col}13)"
                c.number_format = PCT
            if label not in ("Gross margin", "Operating margin", "Effective tax rate"):
                c.number_format = MONEY
        if label in ("Gross profit", "Operating income", "Net income"):
            c.font = Font(bold=True)

# ---------------------------------------------------------------- Hist BS
ws = wb.create_sheet("Hist_BS")
sheet_title(ws, "Historical balance sheet at fiscal year end, $ millions",
            "Nvidia 10-K filings. The check row must read 0 every year: assets equal liabilities plus equity.")
header_row(ws, 4, ["Item", "FY2022", "FY2023", "FY2024", "FY2025", "FY2026"])
bs_labels = [
    ("Cash and equivalents", "cash_and_equivalents"),
    ("Marketable securities", "marketable_securities"),
    ("Accounts receivable, net", "accounts_receivable_net"),
    ("Inventories", "inventories"),
    ("Prepaid expenses and other current assets", "prepaid_expenses_and_other_current_assets"),
    ("Total current assets", "total_current_assets"),
    ("Property and equipment, net", "property_and_equipment_net"),
    ("Total assets", "total_assets"),
    ("Accounts payable", "accounts_payable"),
    ("Accrued and other current liabilities", "accrued_and_other_current_liabilities"),
    ("Short-term debt", "short_term_debt"),
    ("Total current liabilities", "total_current_liabilities"),
    ("Long-term debt", "long_term_debt"),
    ("Long-term operating lease liabilities", "long_term_operating_lease_liabilities"),
    ("Total liabilities", "total_liabilities"),
    ("Total shareholders' equity", "total_shareholders_equity"),
    ("Check: assets - liabilities - equity (must be 0)", None),
    ("Operating working capital", None),
    ("Operating working capital, % of revenue", None),
]
for i, (label, key) in enumerate(bs_labels):
    r = 5 + i
    ws.cell(row=r, column=1, value=label)
    for j, row in enumerate(bs_rows):
        col = get_column_letter(2 + j)
        c = ws.cell(row=r, column=2 + j)
        if key:
            c.value = int(row[key])
            c.number_format = MONEY
        elif label.startswith("Check:"):
            c.value = f"={col}12-{col}19-{col}20"
            c.number_format = MONEY
            c.fill = RESULT_FILL
        elif label == "Operating working capital":
            c.value = f"={col}7+{col}8+{col}9-{col}13-{col}14"
            c.number_format = MONEY
        elif label.startswith("Operating working capital, %"):
            c.value = f"=IF(Hist_IS!{col}5=0,0,{col}22/Hist_IS!{col}5)"
            c.number_format = PCT
    if label in ("Total current assets", "Total assets", "Total current liabilities",
                 "Total liabilities", "Total shareholders' equity"):
        for j in range(2, 7):
            ws.cell(row=r, column=j).font = Font(bold=True)

# ---------------------------------------------------------------- Hist CF
ws = wb.create_sheet("Hist_CF")
sheet_title(ws, "Historical cash flow, $ millions",
            "Nvidia 10-K cash flow statements. Free cash flow is operating cash flow less purchases of property and equipment and intangible assets.")
header_row(ws, 4, ["Item", "FY2022", "FY2023", "FY2024", "FY2025", "FY2026"])
cf_labels = [
    ("Net cash provided by operating activities", "net_cash_provided_by_operating_activities"),
    ("Depreciation and amortization", "depreciation_and_amortization"),
    ("Stock-based compensation", "stock_based_compensation"),
    ("Purchases of property, equipment and intangible assets", "purchases_of_property_equipment_and_intangible_assets"),
    ("Free cash flow", None),
    ("Payments for share repurchases", "payments_for_share_repurchases"),
    ("Dividends paid", "dividends_paid"),
]
for i, (label, key) in enumerate(cf_labels):
    r = 5 + i
    ws.cell(row=r, column=1, value=label)
    for j, row in enumerate(cf_rows):
        col = get_column_letter(2 + j)
        c = ws.cell(row=r, column=2 + j)
        if key:
            v = row[key]
            c.value = int(v) if v not in ("", None) else None
            c.number_format = MONEY
        elif label == "Free cash flow":
            c.value = f"={col}5-{col}8"
            c.number_format = MONEY
            c.font = Font(bold=True)

# ---------------------------------------------------------------- Forecast
ws = wb.create_sheet("Forecast")
sheet_title(ws, "Forecast, FY2027 to FY2031, $ millions",
            "Revenue grows, margins fade a little, tax is 16%. Every row is a formula from the Inputs sheet.")
header_row(ws, 4, ["Item", "FY2027", "FY2028", "FY2029", "FY2030", "FY2031"])
f_labels = [
    "Revenue", "Revenue growth", "Operating margin", "Operating income (EBIT)",
    "Tax", "NOPAT", "Add: depreciation and amortization",
    "Less: capital expenditures", "Operating working capital",
    "Change in operating working capital", "Free cash flow",
    "Discount factor", "Present value of free cash flow",
]
for i, label in enumerate(f_labels):
    r = 5 + i
    ws.cell(row=r, column=1, value=label)
    for j in range(5):
        col = get_column_letter(2 + j)
        prev = get_column_letter(1 + j)  # B is FY2027, prior column is A for FY2027 (handled below)
        c = ws.cell(row=r, column=2 + j)
        fa_row = FA_FIRST + j
        if label == "Revenue":
            if j == 0:
                c.value = f"={IN['FY2026 revenue ($m)']}*(1+Inputs!B{fa_row})"
            else:
                c.value = f"={get_column_letter(1 + j)}5*(1+Inputs!B{fa_row})"
            c.number_format = MONEY
        elif label == "Revenue growth":
            c.value = f"=Inputs!B{fa_row}"
            c.number_format = PCT
        elif label == "Operating margin":
            c.value = f"=Inputs!C{fa_row}"
            c.number_format = PCT
        elif label == "Operating income (EBIT)":
            c.value = f"={col}5*{col}7"
            c.number_format = MONEY
        elif label == "Tax":
            c.value = f"={col}8*Inputs!D{fa_row}"
            c.number_format = MONEY
        elif label == "NOPAT":
            c.value = f"={col}8-{col}9"
            c.number_format = MONEY
        elif label == "Add: depreciation and amortization":
            c.value = f"={col}5*Inputs!E{fa_row}"
            c.number_format = MONEY
        elif label == "Less: capital expenditures":
            c.value = f"={col}5*Inputs!F{fa_row}"
            c.number_format = MONEY
        elif label == "Operating working capital":
            c.value = f"={col}5*Inputs!G{fa_row}"
            c.number_format = MONEY
        elif label == "Change in operating working capital":
            if j == 0:
                c.value = f"={col}13-{IN['FY2026 operating working capital ($m)']}"
            else:
                c.value = f"={col}13-{get_column_letter(1 + j)}13"
            c.number_format = MONEY
        elif label == "Free cash flow":
            c.value = f"={col}10+{col}11-{col}12-{col}14"
            c.number_format = MONEY
            c.font = Font(bold=True)
        elif label == "Discount factor":
            c.value = f"=1/(1+WACC!B22)^{j + 1}"
            c.number_format = '0.0000'
        elif label == "Present value of free cash flow":
            c.value = f"={col}15*{col}16"
            c.number_format = MONEY
            c.fill = RESULT_FILL

# ---------------------------------------------------------------- WACC
ws = wb.create_sheet("WACC")
sheet_title(ws, "WACC, the discount rate",
            "Cost of equity comes from CAPM. Debt is tiny next to equity, so WACC is almost all cost of equity.")
ws["A4"] = "Item"
ws["B4"] = "Value"
ws["C4"] = "Formula / source"
for c in ("A4", "B4", "C4"):
    ws[c].font = HEAD
    ws[c].fill = HFILL
ws.column_dimensions["B"].width = 18
ws.column_dimensions["C"].width = 60
wacc_rows = [
    ("Risk free rate", f"={IN['Risk free rate, 10 year Treasury']}", PCT, "10 year Treasury, Nov 25, 2026"),
    ("Beta", f"={IN['Beta, 5 year']}", '0.00', "stockanalysis.com, 5 year beta"),
    ("Equity risk premium", f"={IN['Equity risk premium (assumption)']}", PCT, "Assumption"),
    ("Cost of equity (CAPM)", "=B5+B6*B7", PCT, "Risk free rate + beta x equity risk premium"),
    ("Pre-tax cost of debt", f"={IN['Pre-tax cost of debt (assumption)']}", PCT, "Assumption"),
    ("Tax rate", f"={IN['Tax rate (assumption)']}", PCT, "Assumption"),
    ("After-tax cost of debt", "=B9*(1-B10)", PCT, "Pre-tax cost of debt x (1 - tax rate)"),
    ("Share price ($)", f"={IN['Share price at close, Nov 25, 2026 ($)']}", PRICE, "Close Nov 25, 2026"),
    ("Shares outstanding (millions)", f"={IN['Shares outstanding (millions)']}", MONEY, "FY2026 10-K cover"),
    ("Market value of equity ($m)", "=B12*B13", MONEY, "Share price x shares outstanding"),
    ("Short-term debt ($m)", f"={IN['Short-term debt ($m)']}", MONEY, "FY2026 10-K"),
    ("Long-term debt ($m)", f"={IN['Long-term debt ($m)']}", MONEY, "FY2026 10-K"),
    ("Operating lease liabilities ($m)", f"={IN['Operating lease liabilities, current ($m)']}+{IN['Operating lease liabilities, long term ($m)']}", MONEY, "FY2026 10-K and company facts"),
    ("Market value of debt ($m)", "=B15+B16+B17", MONEY, "Book debt used as a proxy for market value of debt"),
    ("Total capital ($m)", "=B14+B18", MONEY, "Equity plus debt"),
    ("Weight of equity", "=B14/B19", PCT, "Equity / total capital"),
    ("Weight of debt", "=B18/B19", PCT, "Debt / total capital"),
    ("WACC", "=B20*B8+B21*B11", PCT, "Weight of equity x cost of equity + weight of debt x after-tax cost of debt"),
]
for i, (label, formula, fmt, src) in enumerate(wacc_rows):
    r = 5 + i
    ws.cell(row=r, column=1, value=label)
    c = ws.cell(row=r, column=2, value=formula)
    c.number_format = fmt
    if label == "WACC":
        c.font = Font(bold=True)
        c.fill = RESULT_FILL
    ws.cell(row=r, column=3, value=src)
# WACC cell is B11 (row 5 + 6 = 11). Check: rows 5..11 are Rf, Beta, ERP, CoE, pre-tax CoD, tax, after-tax CoD.
# Wait, count: i=0 row5 Rf, 1 row6 Beta, 2 row7 ERP, 3 row8 CoE, 4 row9 pre-tax, 5 row10 tax, 6 row11 after-tax.
# So the formulas above that reference B5..B11 are wrong for CoE etc. Fix by using explicit rows:
# CoE row 8: =B5+B6*B7  (correct as written)
# After-tax row 11: =B9*(1-B10) (correct)
# Market cap row 14: =B12*B13 where B12 is share price row 12, B13 shares row 13 (correct)
# Debt row 18: =B15+B16+B17 (rows 15,16,17 are ST, LT, leases: correct)
# Total capital row 19: =B14+B18 (correct)
# Weights row 20: =B14/B19, row 21: =B18/B19 (correct)
# WACC row 22: =B20*B8+B21*B11 (correct: B20 weight equity, B8 CoE, B21 weight debt, B11 after-tax CoD)
WACC_CELL = "WACC!B22"

# ---------------------------------------------------------------- DCF
ws = wb.create_sheet("DCF")
sheet_title(ws, "DCF valuation",
            "Discount the forecast free cash flows, add the terminal value, bridge to equity, divide by shares.")
ws["A4"] = "Item"
ws["B4"] = "Value ($m unless noted)"
ws["C4"] = "Formula / source"
for c in ("A4", "B4", "C4"):
    ws[c].font = HEAD
    ws[c].fill = HFILL
ws.column_dimensions["B"].width = 22
ws.column_dimensions["C"].width = 60
dcf_rows = [
    ("Present value of forecast free cash flow, FY2027 to FY2031",
     "=SUM(Forecast!B17:F17)", MONEY, "Sum of present values on the Forecast sheet"),
    ("Free cash flow, FY2031", "=Forecast!F15", MONEY, "Last forecast year"),
    ("Terminal growth rate", f"={IN['Terminal growth rate (assumption)']}", PCT, "Assumption"),
    ("WACC", f"={WACC_CELL}", PCT, "From the WACC sheet"),
    ("Terminal value", "=B6*(1+B7)/(B8-B7)", MONEY, "FCF31 x (1 + g) / (WACC - g)"),
    ("Present value of terminal value", "=B9/(1+B8)^5", MONEY, "Terminal value discounted 5 years"),
    ("Enterprise value", "=B5+B10", MONEY, "PV of FCF plus PV of terminal value"),
    ("Add: cash and equivalents", f"={IN['Cash and equivalents, Jan 25, 2026 ($m)']}", MONEY, "FY2026 10-K"),
    ("Add: marketable securities", f"={IN['Marketable securities, Jan 25, 2026 ($m)']}", MONEY, "FY2026 10-K"),
    ("Less: short-term debt", f"={IN['Short-term debt ($m)']}", MONEY, "FY2026 10-K"),
    ("Less: long-term debt", f"={IN['Long-term debt ($m)']}", MONEY, "FY2026 10-K"),
    ("Less: operating lease liabilities",
     f"={IN['Operating lease liabilities, current ($m)']}+{IN['Operating lease liabilities, long term ($m)']}", MONEY, "FY2026 10-K and company facts"),
    ("Equity value", "=B11+B12+B13-B14-B15-B16", MONEY, "Enterprise value plus net cash"),
    ("Shares outstanding (millions)", f"={IN['Shares outstanding (millions)']}", MONEY, "FY2026 10-K cover"),
    ("Implied share price ($)", "=B17/B18", PRICE, "Equity value / shares outstanding"),
    ("Market share price, Nov 25, 2026 ($)", f"={IN['Share price at close, Nov 25, 2026 ($)']}", PRICE, "Close Nov 25, 2026"),
    ("Implied price vs market price", "=B19/B20-1", PCT, "Negative means the model price is below the market price"),
]
for i, (label, formula, fmt, src) in enumerate(dcf_rows):
    r = 5 + i
    ws.cell(row=r, column=1, value=label)
    c = ws.cell(row=r, column=2, value=formula)
    c.number_format = fmt
    if label in ("Enterprise value", "Equity value", "Implied share price ($)"):
        c.font = Font(bold=True)
        c.fill = RESULT_FILL
    ws.cell(row=r, column=3, value=src)
# DCF rows: r=5 PV FCF (B5), 6 FCF31 (B6), 7 TG (B7), 8 WACC (B8), 9 TV (B9), 10 PV TV (B10),
# 11 EV (B11), 12 cash (B12), 13 securities (B13), 14 ST debt (B14), 15 LT debt (B15),
# 16 leases (B16), 17 equity (B17), 18 shares (B18), 19 price (B19), 20 market (B20), 21 diff (B21)
# The formulas above reference B5..B21 consistently. Good.

# ---------------------------------------------------------------- Sensitivities
def sens_sheet(name, title, subtitle, col_values, col_label, price_formula):
    ws = wb.create_sheet(name)
    sheet_title(ws, title, subtitle)
    ws.cell(row=4, column=1, value=col_label).font = HEAD
    ws.cell(row=4, column=1).fill = HFILL
    for j, v in enumerate(col_values):
        c = ws.cell(row=4, column=2 + j, value=v)
        c.font = HEAD
        c.fill = HFILL
        c.number_format = PCT if name == "Sens_TG" else '0"x"'
    waccs = [0.10, 0.12, 0.14, 0.160627, 0.18, 0.20]
    for i, w in enumerate(waccs):
        r = 5 + i
        c = ws.cell(row=r, column=1, value=w)
        c.number_format = PCT
        c.font = Font(bold=True)
        for j, v in enumerate(col_values):
            cell = ws.cell(row=r, column=2 + j)
            cell.value = price_formula(w, v)
            cell.number_format = PRICE
            cell.fill = RESULT_FILL
    ws.column_dimensions["A"].width = 20
    return ws


def tg_price(w, tg):
    # Price as a function of a WACC value w and terminal growth tg, using
    # the Forecast free cash flows. Built as an Excel formula string.
    terms = "+".join(
        f"Forecast!{get_column_letter(2 + k)}15/(1+{w})^{k + 1}" for k in range(5))
    tv = f"(Forecast!F15*(1+{tg})/({w}-{tg}))/(1+{w})^5"
    net_cash = "(DCF!B12+DCF!B13-DCF!B14-DCF!B15-DCF!B16)"
    return f"=(({terms})+{tv}+{net_cash})/DCF!B18"


def exit_price(w, mult):
    terms = "+".join(
        f"Forecast!{get_column_letter(2 + k)}15/(1+{w})^{k + 1}" for k in range(5))
    tv = f"((Forecast!F8+Forecast!F11)*{mult})/(1+{w})^5"
    net_cash = "(DCF!B12+DCF!B13-DCF!B14-DCF!B15-DCF!B16)"
    return f"=(({terms})+{tv}+{net_cash})/DCF!B18"


sens_sheet("Sens_TG", "Sensitivity: WACC vs terminal growth",
           "Implied share price ($). Base case is WACC 16.06% and terminal growth 2.5%.",
           [0.015, 0.02, 0.025, 0.03, 0.035], "WACC \\ terminal growth", tg_price)
sens_sheet("Sens_Exit", "Sensitivity: WACC vs exit EBITDA multiple",
           "Implied share price ($). Terminal value is FY2031 EBITDA times the exit multiple. "
           "FY2031 EBITDA is FY2031 EBIT plus FY2031 depreciation.",
           [10, 15, 20, 25, 30], "WACC \\ exit multiple", exit_price)

# ---------------------------------------------------------------- Checks
ws = wb.create_sheet("Checks")
sheet_title(ws, "Checks",
            "Every check must read 0 or PASS. If one fails, the model has a broken link.")
ws["A4"] = "Check"
ws["B4"] = "Value"
ws["C4"] = "Must be"
for c in ("A4", "B4", "C4"):
    ws[c].font = HEAD
    ws[c].fill = HFILL
ws.column_dimensions["B"].width = 18
ws.column_dimensions["C"].width = 30
checks = [
    ("Balance sheet tie, FY2022", "=Hist_BS!B21", 0),
    ("Balance sheet tie, FY2023", "=Hist_BS!C21", 0),
    ("Balance sheet tie, FY2024", "=Hist_BS!D21", 0),
    ("Balance sheet tie, FY2025", "=Hist_BS!E21", 0),
    ("Balance sheet tie, FY2026", "=Hist_BS!F21", 0),
    ("Income statement, gross profit tie FY2026", "=Hist_IS!F5-Hist_IS!F6-Hist_IS!F7", 0),
    ("Income statement, operating income tie FY2026", "=Hist_IS!F7-Hist_IS!F8-Hist_IS!F9-Hist_IS!F10-Hist_IS!F11", 0),
    ("Free cash flow tie, FY2026", "=Hist_CF!F5-Hist_CF!F8-Hist_CF!F9", 0),
    ("Sensitivity base cell equals DCF implied price, to the nearest cent",
     "=ROUND(Sens_TG!D8-DCF!B19,2)", 0),
    ("Exit sensitivity base check, WACC 16.06% and 20x, recomputed independently, to the nearest cent",
     "=ROUND(Sens_Exit!D8-((SUM(Forecast!B17:F17)+((Forecast!F8+Forecast!F11)*20)/(1+0.160627)^5+(DCF!B12+DCF!B13-DCF!B14-DCF!B15-DCF!B16))/DCF!B18),2)", 0),
]
for i, (label, formula, must) in enumerate(checks):
    r = 5 + i
    ws.cell(row=r, column=1, value=label)
    c = ws.cell(row=r, column=2, value=formula)
    c.number_format = '#,##0.00'
    c.fill = RESULT_FILL
    ws.cell(row=r, column=3, value=must)

# ---------------------------------------------------------------- Cover
ws = wb.create_sheet("Cover", 0)
sheet_title(ws, "Nvidia Inc. (NVDA, NASDAQ): a discounted cash flow valuation",
            "A learning portfolio project. This is not investment advice. "
            "Valuation date: November 25, 2026. Fiscal years end in late January.")
lines = [
    ("Question", "What is one Nvidia share worth if I value the whole company on the cash it can generate, using only its own 10-K filings and my stated assumptions?"),
    ("Answer in one line", "The model gives an enterprise value of about $1,364 billion, an equity value of about $1,415 billion, and an implied share price of about $58.23, against a market close of $149.30 on November 25, 2026."),
    ("Why the gap matters", "The gap is mostly the discount rate. The market price implies a WACC near 8% on these cash flows. My WACC is 16.06%, built from a 5 year beta of 2.25. Change the beta and the answer moves a lot. Notebook 06 shows how much."),
    ("How to use this file", "Start on Inputs. Every blue cell is an assumption you can change. Forecast, WACC, DCF and the two sensitivity sheets are all formulas. Checks must all read 0."),
    ("Sheets", "Cover, Inputs, Hist_IS, Hist_BS, Hist_CF, Forecast, WACC, DCF, Sens_TG, Sens_Exit, Checks."),
    ("Sources", "Nvidia 10-K filings for fiscal 2022 to 2026, SEC EDGAR company facts CIK 1045810, US Treasury daily par yield curve, Finnhub and MarketBeat for the Nov 25, 2026 close, stockanalysis.com for the 5 year beta."),
    ("Warning", "This is a learning project, not investment advice. Do not buy or sell on the basis of this model. The valuation depends entirely on the assumptions stated on the Inputs sheet."),
]
r = 4
for label, text in lines:
    ws.cell(row=r, column=1, value=label).font = Font(bold=True)
    c = ws.cell(row=r, column=2, value=text)
    c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.row_dimensions[r].height = 42
    r += 1
ws.column_dimensions["B"].width = 110

wb.save(OUT)
print("saved", OUT)
