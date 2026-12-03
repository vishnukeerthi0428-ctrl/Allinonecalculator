#!/usr/bin/env python3
"""Customer copy v1.3: one optimized estimate for a solo builder using Claude, 5-month build window.

Categories: (A) solo builder labour, (B) API and subscriptions during the build only, (C) platform costs during the
build only. No low/central/high, no post-production costs, no "what it does" text. The itemised register from the v1.2
workbook is re-based to the optimized (fastest-solo) figures so every sheet carries the same single estimate.
"""
import sys
from pathlib import Path

import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.table import Table, TableStyleInfo

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import fastest_solo as F  # noqa: E402
import solo_v12_model as S  # noqa: E402

SRC = HERE.parent / "final" / "estimation" / "AI_Growth_Engine_V12_Cost_Breakdown_v1.2_4_Month_and_Fastest_Solo.xlsx"
OUT = HERE.parent / "final" / "estimation" / "AI_Growth_Engine_V12_Cost_Breakdown_v1.3_Customer_Copy_5_Month_Optimized.xlsx"

FX = S.FX
M = 5                                   # build window, months
LABOUR = round(F.LABOUR)                # optimized builder labour (work content, fastest-solo case)
BDAYS = F.PD
AGENT_API = round(F.TOKENS)             # Claude API usage by background agents (volume based)
AGENT_PD = F.AGENT_PD
TOOLS = [(s[0], s[1]) for s in F.SUBS]  # builder tool subscriptions, $/month
TOOLS_M = sum(v for _, v in TOOLS) * FX * M
AGENT_SPLIT = [0.15, 0.20, 0.25, 0.25, 0.15]

# platform costs during the 5 months: (item, $/month or None, ₹/month, months active list, one-time ₹)
PLATFORM = [(n, v, [1, 2, 3, 4, 5]) for n, v in S.STAGING] + [
    ("EU staging copy", S.EU_STAGING_USD, [4, 5]),
]
PROD_PRELAUNCH = [("Production hosting base: Vercel + Supabase + AWS Mumbai (pre-launch)", 30734, [4, 5]),
                  ("Point-in-time recovery add-on (pre-launch)", 9150, [4, 5])]
PLATFORM_ONE = [("Hardware security keys (2)", 10000, 1), ("Telephony numbers set-up per launch country", 50000, 4),
                ("Load-test and DR-drill burst infrastructure", 100000, 4), ("Go-live cut-over rehearsal and launch window", 50000, 5)]

MONTH_RELEASES = ["R0, R1", "R1, R2-A", "R2-A, R2-B, INV-R1", "INV-R1, INV-R2, R3, R4, A1", "A1, A2, A3, A4"]
LAB_PAY = [("On signing (mobilisation advance)", 0.20, 1), ("End of month 1", 0.15, 2), ("End of month 2", 0.15, 3),
           ("End of month 3", 0.15, 4), ("End of month 4", 0.15, 5), ("Go-live, end of month 5", 0.15, None),
           ("Acceptance, 30 days after go-live", 0.05, None)]

INR = '[>=10000000]##\\,##\\,##\\,##0;[>=100000]##\\,##\\,##0;##,##0'
NUM = '#,##0.0'
PCT = '0%'
HDR_FILL = PatternFill("solid", fgColor="1F3864")
SEC_FILL = PatternFill("solid", fgColor="D9E1F2")
TOT_FILL = PatternFill("solid", fgColor="FFF2CC")
WHITE = Font(bold=True, color="FFFFFF")
BOLD = Font(bold=True)
THIN = Border(*(Side(style="thin", color="BFBFBF"),) * 4)

DROP_COLS = {"What it does", "Total build $", "of which test ₹", "Traditional pd", "Staffed-plan cost ₹", "Cost avoided by AI ₹",
             "Contingency ₹", "E2E total ₹", "E2E build ₹", "Running ₹/month", "Desktop build ₹ (65%)", "Mobile parity ₹ (35%)",
             "Weight", "Total build ₹", "Purpose", "Used for", "Runtime autonomy / automation"}
RENAME = {"Subscription share ₹": "Tool subscriptions ₹", "AI agent API ₹": "Claude API (agents) ₹", "Points (central)": "Story points",
          "Labour ₹": "Builder labour ₹"}
COST = ["Builder-days", "AI agent person-days", "Builder labour ₹", "Claude API (agents) ₹", "Tool subscriptions ₹"]
TYPE_SHEETS = ["User Stories", "FRs", "Services", "SKU-Plans-Bundles", "Service Workflows", "Platform Workflows", "AI Agents",
               "AI Automations", "LLM-RAG-AI Platform", "Engines-Modules", "Integrations", "APIs", "Screens", "UI Foundation-Prototype",
               "KPIs-Dashboards", "Reports", "Notifications-Templates", "Tables", "Rule Packs", "Jurisdiction Activations",
               "Infra-DevOps", "Test Programmes", "Compliance", "Docs-PM"]
GROUPS = [("Requirements (stories + FRs) ₹", ["STORY", "FR"]), ("Screens and UI ₹", ["SCREEN", "UIF", "PROTO"]), ("APIs ₹", ["API"]),
          ("Tables ₹", ["TABLE"]), ("Workflows ₹", ["SWF", "PWF"]), ("AI agents ₹", ["AGENT"]), ("AI automations ₹", ["AUTO"])]


def style_header(ws, row, ncol):
    for c in range(1, ncol + 1):
        cell = ws.cell(row, c)
        cell.fill, cell.font, cell.border = HDR_FILL, WHITE, THIN
        cell.alignment = Alignment(wrap_text=True, vertical="center")


def style_row(ws, row, ncol, fill=None, bold=False):
    for c in range(1, ncol + 1):
        cell = ws.cell(row, c)
        cell.border = THIN
        if fill:
            cell.fill = fill
        if bold:
            cell.font = BOLD


def widths(ws, w):
    for i, x in enumerate(w, 1):
        ws.column_dimensions[L(i)].width = x


def title(ws, text, sub=None):
    ws["A1"] = text
    ws["A1"].font = Font(bold=True, size=14, color="1F3864")
    if sub:
        ws["A2"] = sub
        ws["A2"].font = Font(italic=True, color="595959")


def add_table(ws, ref, name):
    t = Table(displayName=name, ref=ref)
    t.tableStyleInfo = TableStyleInfo(name="TableStyleLight9", showRowStripes=True)
    ws.add_table(t)


def main():
    src = openpyxl.load_workbook(SRC)
    wb = openpyxl.Workbook()
    wb.remove(wb.active)

    # ---------- re-base factors from the register ----------
    ai = src["All Items"]
    head = [c.value for c in ai[1]]
    col = {h: i for i, h in enumerate(head)}
    rows = [r for r in ai.iter_rows(min_row=2, values_only=True) if r[0] and r[0] != "Total"]
    tot = {h: sum((r[col[h]] or 0) for r in rows) for h in ["Builder-days", "AI agent person-days", "Labour ₹", "AI agent API ₹", "Subscription share ₹"]}
    fac = {"Builder-days": BDAYS / tot["Builder-days"], "AI agent person-days": AGENT_PD / tot["AI agent person-days"],
           "Labour ₹": LABOUR / tot["Labour ₹"], "AI agent API ₹": AGENT_API / tot["AI agent API ₹"],
           "Subscription share ₹": TOOLS_M / tot["Subscription share ₹"]}

    # ===== 1. Optimized Summary =====
    ws = wb.create_sheet("Optimized Summary")
    title(ws, "AI Growth Engine (V12 full scope): optimized solo build cost, 5-month build window",
          "Customer copy v1.3 · one optimized estimate · INR excl. GST · US$ at ₹90 · costs during the build only (no post-production costs)")
    ws.append([])
    ws.append(["#", "Cost category", "₹ (excl. GST)", "US$", "Share"])
    style_header(ws, 4, 5)
    lines = [("A", "Solo builder labour", "='Solo Builder Labour'!C17"),
             ("B", "API and subscriptions during the build", "='API Subscriptions'!F16"),
             ("C", "Platform costs during the build", "='Platform Costs'!G16")]
    for i, (k, n, f) in enumerate(lines, 5):
        ws.append([k, n, f, f"=C{i}/Assumptions!$B$2", f"=C{i}/$C$8"])
        style_row(ws, i, 5)
    ws.append(["", "TOTAL BUILD COST (optimized, excl. GST)", "=SUM(C5:C7)", "=C8/Assumptions!$B$2", "=SUM(E5:E7)"])
    style_row(ws, 8, 5, TOT_FILL, True)
    ws.append(["", "GST 18%", "=C8*Assumptions!$B$4", "=C9/Assumptions!$B$2", ""])
    style_row(ws, 9, 5)
    ws.append(["", "TOTAL BUILD COST incl. GST", "=C8+C9", "=C10/Assumptions!$B$2", ""])
    style_row(ws, 10, 5, TOT_FILL, True)
    ws.append([])
    ws.append(["", "Category detail", "₹ (excl. GST)", "", ""])
    style_header(ws, 12, 5)
    det = [("A1", "Builder labour (2,048 builder-days of work content × ₹5,682)", "='Solo Builder Labour'!C17"),
           ("B1", "Claude API usage by background agents", "='API Subscriptions'!F13"),
           ("B2", "AI and developer tool subscriptions, 5 months", "='API Subscriptions'!F14"),
           ("C1", "Staging and sandbox hosting, 5 months", "=SUMIF('Platform Costs'!A4:A15,\"Staging\",'Platform Costs'!G4:G15)"),
           ("C2", "Pre-launch production hosting, months 4–5", "=SUMIF('Platform Costs'!A4:A15,\"Production\",'Platform Costs'!G4:G15)"),
           ("C3", "One-time platform set-up items", "=SUMIF('Platform Costs'!A4:A15,\"One-time\",'Platform Costs'!G4:G15)")]
    for i, (k, n, f) in enumerate(det, 13):
        ws.append([k, n, f, "", ""])
        style_row(ws, i, 5)
    ws.append([])
    ws.append(["", "Key figures", "Value", "", ""])
    style_header(ws, 20, 5)
    kf = [("Build window", "5 months (Dec 2026 – May 2027)"),
          ("Builder-days of work content", "='Solo Builder Labour'!B17"),
          ("AI agent person-days (run by Claude agents)", "='Solo Builder Labour'!D17"),
          ("Items built (register, excl. 34 epic roll-ups)", "=COUNTA('All Items'!A2:A7007)-COUNTIF('All Items'!B2:B7007,\"EPIC\")"),
          ("Services built end to end", 63),
          ("Payment milestones", "7 (see Payment Schedule)")]
    for i, (n, v) in enumerate(kf, 21):
        ws.append(["", n, v, "", ""])
        style_row(ws, i, 5)
    ws.append([])
    ws.append(["", "Not included (by instruction): post-production running costs, maintenance retainer, insurance, third-party "
               "legal/audit/certification fees, independent reviewer, contingency.", "", "", ""])
    ws.cell(28, 2).alignment = Alignment(wrap_text=True)
    ws.row_dimensions[28].height = 32
    for r in list(range(5, 11)) + list(range(13, 19)):
        ws.cell(r, 3).number_format = INR
        ws.cell(r, 4).number_format = '#,##0'
        ws.cell(r, 5).number_format = PCT
    for r in (22, 23, 24):
        ws.cell(r, 3).number_format = '#,##0'
        ws.cell(r, 3).alignment = Alignment(horizontal="left")
    widths(ws, [5, 62, 20, 14, 9])
    ws.freeze_panes = "A5"

    # ===== 2. Solo Builder Labour =====
    ws = wb.create_sheet("Solo Builder Labour")
    title(ws, "A. Solo builder labour (optimized)", "Builder-days and labour per release from the item register (All Items)")
    ws.append(["Release", "Builder-days", "Builder labour ₹", "AI agent person-days", "Build month"])
    style_header(ws, 3, 5)
    rel_month = {}
    for m, rs in enumerate(MONTH_RELEASES, 1):
        for r in rs.split(", "):
            rel_month.setdefault(r, []).append(m)
    for i, (rid, _, _) in enumerate(S.RELEASES, 4):
        ws.append([rid, f"=SUMIF('All Items'!$E$2:$E$7007,A{i},'All Items'!$J$2:$J$7007)",
                   f"=SUMIF('All Items'!$E$2:$E$7007,A{i},'All Items'!$L$2:$L$7007)",
                   f"=SUMIF('All Items'!$E$2:$E$7007,A{i},'All Items'!$K$2:$K$7007)",
                   ", ".join(f"M{m}" for m in rel_month.get(rid, []))])
        style_row(ws, i, 5)
    n = 4 + len(S.RELEASES)
    ws.append([])
    ws.append([])
    ws.cell(17, 1, "Total")
    for c, letter in ((2, "B"), (3, "C"), (4, "D")):
        ws.cell(17, c, f"=SUM({letter}4:{letter}{n - 1})")
    style_row(ws, 17, 5, TOT_FILL, True)
    ws.cell(18, 1, "Day rate ₹")
    ws.cell(18, 3, "=Assumptions!$B$3")
    for r in range(4, 19):
        ws.cell(r, 2).number_format = NUM
        ws.cell(r, 3).number_format = INR
        ws.cell(r, 4).number_format = NUM
    widths(ws, [14, 14, 18, 20, 14])
    ws.freeze_panes = "A4"

    # ===== 3. API Subscriptions =====
    ws = wb.create_sheet("API Subscriptions")
    title(ws, "B. API and subscriptions during the build (5 months only)", "Post-production subscriptions excluded")
    ws.append(["#", "Item", "$/month", "₹/month", "Months", "₹ total"])
    style_header(ws, 3, 6)
    for i, (nm, usd) in enumerate(TOOLS, 4):
        ws.append([f"B2.{i - 3}", nm, usd, f"=C{i}*Assumptions!$B$2", "=Assumptions!$B$5", f"=D{i}*E{i}"])
        style_row(ws, i, 6)
    last = 3 + len(TOOLS)
    r = last + 1
    ws.cell(r, 1, "B1")
    ws.cell(r, 2, "Claude API usage by background agents (2,668 agent person-days × $6.78)")
    ws.cell(r, 6, AGENT_API)
    style_row(ws, r, 6)
    assert r == 13, r
    ws.cell(14, 2, "B2 Tool subscriptions (5 months)")
    ws.cell(14, 6, f"=SUM(F4:F{last})")
    ws.cell(15, 2, "Tool subscriptions per month")
    ws.cell(15, 6, f"=SUM(D4:D{last})")
    ws.cell(16, 2, "TOTAL API AND SUBSCRIPTIONS")
    ws.cell(16, 6, "=F13+F14")
    for rr in (14, 15):
        style_row(ws, rr, 6)
    style_row(ws, 16, 6, TOT_FILL, True)
    for rr in range(4, 17):
        ws.cell(rr, 3).number_format = '#,##0'
        ws.cell(rr, 4).number_format = INR
        ws.cell(rr, 6).number_format = INR
    widths(ws, [7, 62, 10, 12, 9, 14])
    ws.freeze_panes = "A4"

    # ===== 4. Platform Costs =====
    ws = wb.create_sheet("Platform Costs")
    title(ws, "C. Platform costs during the build (5 months only)", "Hosting before go-live and one-time platform set-up; no post-production running costs")
    ws.append(["Group", "Item", "$/month", "₹/month", "Months active", "Months", "₹ total"])
    style_header(ws, 3, 7)
    rr = 4
    for nm, usd, ms in PLATFORM:
        ws.append(["Staging", nm, usd, f"=C{rr}*Assumptions!$B$2", ", ".join(f"M{m}" for m in ms), len(ms), f"=D{rr}*F{rr}"])
        style_row(ws, rr, 7)
        rr += 1
    for nm, inr, ms in PROD_PRELAUNCH:
        ws.append(["Production", nm, None, inr, ", ".join(f"M{m}" for m in ms), len(ms), f"=D{rr}*F{rr}"])
        style_row(ws, rr, 7)
        rr += 1
    for nm, inr, m in PLATFORM_ONE:
        ws.append(["One-time", nm, None, None, f"M{m}", None, inr])
        style_row(ws, rr, 7)
        rr += 1
    assert rr == 16, rr
    ws.cell(16, 2, "TOTAL PLATFORM COSTS")
    ws.cell(16, 7, "=SUM(G4:G15)")
    style_row(ws, 16, 7, TOT_FILL, True)
    for r2 in range(4, 17):
        ws.cell(r2, 3).number_format = '#,##0'
        ws.cell(r2, 4).number_format = INR
        ws.cell(r2, 7).number_format = INR
    widths(ws, [12, 62, 10, 12, 14, 8, 14])
    ws.freeze_panes = "A4"

    # ===== 5. 5-Month Plan =====
    ws = wb.create_sheet("5-Month Cost Plan")
    title(ws, "Month-by-month cost over the 5-month build", "Labour accrues evenly; API and platform as incurred")
    hd = ["Month", "Releases in build", "Builder labour ₹", "Claude API ₹", "Tool subscriptions ₹", "Platform ₹", "Month total ₹", "Cumulative ₹"]
    ws.append(hd)
    style_header(ws, 3, len(hd))
    for m in range(1, M + 1):
        r = 3 + m
        plat = (f"=SUMPRODUCT(('Platform Costs'!$A$4:$A$15<>\"One-time\")*ISNUMBER(SEARCH(\"M{m}\",'Platform Costs'!$E$4:$E$15))*'Platform Costs'!$D$4:$D$15)"
                f"+SUMPRODUCT(('Platform Costs'!$A$4:$A$15=\"One-time\")*('Platform Costs'!$E$4:$E$15=\"M{m}\")*'Platform Costs'!$G$4:$G$15)")
        ws.append([f"Month {m}", MONTH_RELEASES[m - 1], "='Solo Builder Labour'!$C$17/Assumptions!$B$5",
                   f"='API Subscriptions'!$F$13*{AGENT_SPLIT[m - 1]}", "='API Subscriptions'!$F$15", plat,
                   f"=SUM(C{r}:F{r})", f"=SUM($G$4:G{r})"])
        style_row(ws, r, len(hd))
    ws.append(["Total", "", "=SUM(C4:C8)", "=SUM(D4:D8)", "=SUM(E4:E8)", "=SUM(F4:F8)", "=SUM(G4:G8)", ""])
    style_row(ws, 9, len(hd), TOT_FILL, True)
    ws.append(["Check vs Optimized Summary", "", "", "", "", "", "=G9-'Optimized Summary'!C8", ""])
    for r in range(4, 11):
        for c in range(3, 9):
            ws.cell(r, c).number_format = INR
    widths(ws, [12, 30, 16, 14, 18, 14, 16, 16])
    ws.freeze_panes = "A4"

    # ===== 6. Payment Schedule =====
    ws = wb.create_sheet("Payment Schedule")
    title(ws, "Revised payment schedule (5-month build)",
          "Labour by milestone; API, subscriptions and platform invoiced at the start of each month at actuals")
    hd = ["#", "Milestone", "Labour %", "Labour ₹", "API and subscriptions ₹", "Platform ₹", "Invoice excl. GST ₹", "GST 18% ₹",
          "Invoice incl. GST ₹", "Cumulative excl. GST ₹"]
    ws.append(hd)
    style_header(ws, 3, len(hd))
    for i, (nm, pct, mon) in enumerate(LAB_PAY, 1):
        r = 3 + i
        api = f"='5-Month Cost Plan'!D{3 + mon}+'5-Month Cost Plan'!E{3 + mon}" if mon else 0
        pl = f"='5-Month Cost Plan'!F{3 + mon}" if mon else 0
        ws.append([f"P{i}", nm + (f" (incl. month {mon} API and platform)" if mon else ""), pct, f"=C{r}*'Optimized Summary'!$C$5", api, pl,
                   f"=D{r}+E{r}+F{r}", f"=G{r}*Assumptions!$B$4", f"=G{r}+H{r}", f"=SUM($G$4:G{r})"])
        style_row(ws, r, len(hd))
    e = 3 + len(LAB_PAY)
    ws.append(["", "Total", f"=SUM(C4:C{e})"] + [f"=SUM({L(c)}4:{L(c)}{e})" for c in range(4, 10)] + [""])
    style_row(ws, e + 1, len(hd), TOT_FILL, True)
    ws.append(["", "Check vs Optimized Summary (excl. GST)", "", "", "", "", f"=G{e + 1}-'Optimized Summary'!C8", "", "", ""])
    for r in range(4, e + 3):
        ws.cell(r, 3).number_format = PCT
        for c in range(4, 11):
            ws.cell(r, c).number_format = INR
    widths(ws, [5, 60, 9, 15, 18, 13, 18, 14, 18, 18])
    ws.freeze_panes = "A4"

    # ===== 7. Shared Platform Explained =====
    ws = wb.create_sheet("Shared Platform Explained")
    title(ws, "\"Shared platform and items not specific to one service\" (Build by Service E2E)")
    text = [
        "Meaning: the cost of everything that is built once and used by all 63 services, or that the blueprint does not tie to exactly one service.",
        "Rule: an item is given to a service only when the blueprint links it to exactly one service (service catalogue workflow, agent text or screen ID). Every other item is shared.",
        "Shared items include: login, roles, tenants and billing; the Admin Command Centre and common screens; common APIs and database tables; the AI gateway, RAG, guardrails and evaluation; rule packs and jurisdictions; platform workflows; infrastructure, CI/CD and monitoring; test programmes; compliance, documentation and programme management.",
        "Why it is large: services are thin layers on a common platform. Each service reuses the same identity, data, AI, workflow and UI foundations, so most of the build cost sits in the shared platform.",
        "Fully loaded cost per service = service-specific cost + equal share of the shared platform (see the last column of Build by Service E2E).",
    ]
    for i, t in enumerate(text, 3):
        ws.cell(i, 1, t).alignment = Alignment(wrap_text=True, vertical="top")
        ws.merge_cells(start_row=i, start_column=1, end_row=i, end_column=5)
        ws.row_dimensions[i].height = 48
    ws.append([])
    ws.append(["Type", "Label", "Shared items", "Shared ₹", "Service-specific ₹"])
    hr = ws.max_row
    style_header(ws, hr, 5)
    bct = src["Build Cost by Type"]
    types = [(r[0], r[1]) for r in bct.iter_rows(min_row=2, values_only=True) if r[0] and r[0] not in ("Total", "EPIC")]
    for t, lab in types:
        r = ws.max_row + 1
        ws.append([t, lab, f"=COUNTIFS('All Items'!$B$2:$B$7007,A{r},'All Items'!$G$2:$G$7007,\"\")",
                   f"=SUMIFS('All Items'!$O$2:$O$7007,'All Items'!$B$2:$B$7007,A{r},'All Items'!$G$2:$G$7007,\"\")",
                   f"=SUMIF('All Items'!$B$2:$B$7007,A{r},'All Items'!$O$2:$O$7007)-D{r}"])
        style_row(ws, r, 5)
    e = ws.max_row
    ws.append(["Total", "", f"=SUM(C{hr + 1}:C{e})", f"=SUM(D{hr + 1}:D{e})", f"=SUM(E{hr + 1}:E{e})"])
    style_row(ws, e + 1, 5, TOT_FILL, True)
    ws.append(["Share of build", "", "", f"=D{e + 1}/(D{e + 1}+E{e + 1})", f"=E{e + 1}/(D{e + 1}+E{e + 1})"])
    for r in range(hr + 1, e + 3):
        ws.cell(r, 4).number_format = INR if r <= e + 1 else '0.0%'
        ws.cell(r, 5).number_format = INR if r <= e + 1 else '0.0%'
    widths(ws, [22, 40, 14, 18, 18])

    # ===== 8. Build Cost by Type =====
    ws = wb.create_sheet("Build Cost by Type")
    hd = ["Type", "Label", "Items", "Builder-days", "AI agent person-days", "Builder labour ₹", "Claude API (agents) ₹", "Tool subscriptions ₹", "Total build ₹"]
    ws.append(hd)
    style_header(ws, 1, len(hd))
    src_cols = {"Builder-days": "J", "AI agent person-days": "K", "Builder labour ₹": "L", "Claude API (agents) ₹": "M", "Tool subscriptions ₹": "N", "Total build ₹": "O"}
    for t, lab in [(r[0], r[1]) for r in bct.iter_rows(min_row=2, values_only=True) if r[0] and r[0] != "Total"]:
        r = ws.max_row + 1
        ws.append([t, lab, f"=COUNTIF('All Items'!$B$2:$B$7007,A{r})"] +
                  [f"=SUMIF('All Items'!$B$2:$B$7007,A{r},'All Items'!${src_cols[h]}$2:${src_cols[h]}$7007)" for h in hd[3:]])
        style_row(ws, r, len(hd))
    e = ws.max_row
    ws.append(["Total", ""] + [f"=SUM({L(c)}2:{L(c)}{e})" for c in range(3, 10)])
    style_row(ws, e + 1, len(hd), TOT_FILL, True)
    for r in range(2, e + 2):
        for c in (4, 5):
            ws.cell(r, c).number_format = NUM
        for c in range(6, 10):
            ws.cell(r, c).number_format = INR
    widths(ws, [10, 34, 8, 13, 14, 16, 16, 16, 16])
    ws.freeze_panes = "A2"

    # ===== 9/10. Build by Service / Epic E2E =====
    def e2e(sheet_name, key_col, src_sheet, keys, extra_head):
        ws = wb.create_sheet(sheet_name)
        hd = list(extra_head) + ["Items"] + [g for g, _ in GROUPS] + ["Other ₹", "End-to-end build ₹"]
        ws.append(hd)
        style_header(ws, 1, len(hd))
        ne = len(extra_head)
        for vals in keys:
            r = ws.max_row + 1
            crit = '""' if vals[0] == "(shared)" else f"$A{r}"
            row = list(vals) + [f"=COUNTIF('All Items'!${key_col}$2:${key_col}$7007,{crit})"]
            for _, ts in GROUPS:
                row.append("=" + "+".join(f"SUMIFS('All Items'!$O$2:$O$7007,'All Items'!${key_col}$2:${key_col}$7007,{crit},'All Items'!$B$2:$B$7007,\"{t}\")" for t in ts))
            tc = L(ne + 2 + len(GROUPS) + 1)
            row.append(f"={tc}{r}-SUM({L(ne + 2)}{r}:{L(ne + 1 + len(GROUPS))}{r})")
            row.append(f"=SUMIF('All Items'!${key_col}$2:${key_col}$7007,{crit},'All Items'!$O$2:$O$7007)")
            ws.append(row)
            style_row(ws, r, len(hd))
        e = ws.max_row
        ws.append(["Total"] + [""] * (ne - 1) + [f"=SUM({L(c)}2:{L(c)}{e})" for c in range(ne + 1, len(hd) + 1)])
        style_row(ws, e + 1, len(hd), TOT_FILL, True)
        for r in range(2, e + 2):
            for c in range(ne + 2, len(hd) + 1):
                ws.cell(r, c).number_format = INR
        ws.freeze_panes = "B2"
        return ws, e

    svc = src["Build by Service E2E"]
    skeys = [(r[0], r[1], r[2]) for r in svc.iter_rows(min_row=4, values_only=True) if r[0] and r[0] != "Total"]
    ws, e = e2e("Build by Service E2E", "G", svc, skeys, ["Service", "Name", "Epic"])
    hd_n = ws.max_column
    ws.cell(1, hd_n + 1, "Fully loaded per service ₹ (incl. equal share of shared platform)")
    style_header(ws, 1, hd_n + 1)
    shared_row = next(r for r in range(2, e + 1) if ws.cell(r, 1).value == "(shared)")
    nsvc = e - 2
    for r in range(2, e + 1):
        if r != shared_row:
            ws.cell(r, hd_n + 1, f"={L(hd_n)}{r}+{L(hd_n)}${shared_row}/{nsvc}").number_format = INR
            ws.cell(r, hd_n + 1).border = THIN
    widths(ws, [13, 46, 8, 7] + [15] * (len(GROUPS) + 2) + [22])

    ep = src["Build by Epic E2E"]
    ekeys = [(r[0], r[1]) for r in ep.iter_rows(min_row=4, values_only=True) if r[0] and r[0] != "Total"]
    ws, _ = e2e("Build by Epic E2E", "F", ep, ekeys, ["Epic", "Name"])
    widths(ws, [8, 50, 7] + [15] * (len(GROUPS) + 2))

    # ===== 11. All Items and per-type sheets =====
    def copy_items(name, srcws):
        hd0 = [c.value for c in srcws[1]]
        keep = [i for i, h in enumerate(hd0) if h not in DROP_COLS and h is not None]
        newh = [RENAME.get(hd0[i], hd0[i]) for i in keep]
        # move cost columns to the end in fixed order, then Total
        desc = [i for i in keep if RENAME.get(hd0[i], hd0[i]) not in COST]
        cost = [next(i for i in keep if RENAME.get(hd0[i], hd0[i]) == c) for c in COST if c in newh]
        order = desc + cost
        heads = [RENAME.get(hd0[i], hd0[i]) for i in order] + ["Total build ₹"]
        ws = wb.create_sheet(name)
        ws.append(heads)
        style_header(ws, 1, len(heads))
        n = 0
        for row in srcws.iter_rows(min_row=2, values_only=True):
            if not row[0] or row[0] == "Total":
                continue
            out = []
            for i in order:
                v = row[i]
                f = fac.get(hd0[i])
                out.append(v * f if (f and isinstance(v, (int, float))) else v)
            r = ws.max_row + 1
            c0 = len(desc) + 3  # labour, api, subs columns
            out.append(f"=SUM({L(c0)}{r}:{L(c0 + 2)}{r})")
            ws.append(out)
            n += 1
        e = ws.max_row
        ncost = len(cost) + 1
        add_table(ws, f"A1:{L(len(heads))}{e}", "T_" + "".join(ch for ch in name if ch.isalnum()))
        ws.append(["Total"] + [""] * (len(desc) - 1) + [f"=SUBTOTAL(109,{L(c)}2:{L(c)}{e})" for c in range(len(desc) + 1, len(heads) + 1)])
        style_row(ws, e + 1, len(heads), TOT_FILL, True)
        for r in range(2, e + 2):
            for k in range(ncost):
                c = len(desc) + 1 + k
                ws.cell(r, c).number_format = NUM if k < 2 else INR
        for i, h in enumerate(heads, 1):
            ws.column_dimensions[L(i)].width = 46 if h == "Name" else (16 if h in COST or h == "Total build ₹" else 13)
        ws.freeze_panes = "B2"
        return order, hd0, heads

    order, hd0, heads = copy_items("All Items", ai)
    assert heads[:9] == ["ID", "Type", "Type label", "Name", "Release", "Epic", "Service", "Size", "Build automation level"], heads
    # fixed letters used by formulas above
    exp = {"B": "Type", "E": "Release", "F": "Epic", "G": "Service", "J": "Builder-days", "K": "AI agent person-days",
           "L": "Builder labour ₹", "M": "Claude API (agents) ₹", "N": "Tool subscriptions ₹", "O": "Total build ₹"}
    for letter, h in exp.items():
        got = wb["All Items"][f"{letter}1"].value
        assert got == h, (letter, got, h)
    for nm in TYPE_SHEETS:
        copy_items(nm, src[nm])

    # ===== Tech stack (names only) =====
    ws = wb.create_sheet("Tech Stack")
    ws.append(["Area", "Technology"])
    style_header(ws, 1, 2)
    for row in src["Tech Stack"].iter_rows(min_row=2, values_only=True):
        if row[0]:
            ws.append(list(row[:2]))
            style_row(ws, ws.max_row, 2)
    widths(ws, [40, 120])
    ws = wb.create_sheet("Tech Stack by Type")
    ws.append(["Type", "Label", "Tech stack", "Skills"])
    style_header(ws, 1, 4)
    for row in src["Tech Stack-Skills"].iter_rows(min_row=2, values_only=True):
        if row[0]:
            ws.append(list(row[:4]))
            style_row(ws, ws.max_row, 4)
    widths(ws, [10, 34, 70, 50])

    # ===== Assumptions =====
    ws = wb.create_sheet("Assumptions")
    ws.append(["Assumption", "Value"])
    style_header(ws, 1, 2)
    for k, v in [("FX (₹ per US$)", FX), ("Builder day rate ₹", S.DAY_RATE), ("GST rate", 0.18), ("Build window (months)", M),
                 ("Optimized builder-days (work content)", BDAYS), ("Claude API per agent person-day (US$)", S.USD_PD),
                 ("Claude Max 20x seats", 3), ("Estimate basis", "Optimized (fastest-solo) case of the V12 cost model; one estimate only"),
                 ("Excluded", "Post-production running costs, retainer, insurance, third-party legal/audit/certification, independent reviewer, contingency"),
                 ("Prices", "Provider list prices, Dec 2026; INR excl. GST")]:
        ws.append([k, v])
        style_row(ws, ws.max_row, 2)
    ws["B4"].number_format = PCT
    ws["B3"].number_format = '#,##0'
    ws["B6"].number_format = '#,##0.0'
    widths(ws, [40, 110])

    wb.save(OUT)
    print("wrote", OUT)
    print("labour", LABOUR, "api", AGENT_API, "tools", TOOLS_M)


if __name__ == "__main__":
    main()
