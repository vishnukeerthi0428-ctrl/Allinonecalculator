#!/usr/bin/env python3
"""PDF companion of customer copy v1.3: renders the summary sheets of the recalculated workbook to Markdown,
then blueprint/make_pdf.sh turns it into a PDF. The 6,972-item register stays in the Excel file."""
import subprocess
from pathlib import Path

import openpyxl

HERE = Path(__file__).resolve().parent
XLSX = HERE.parent / "final" / "estimation" / "AI_Growth_Engine_V12_Cost_Breakdown_v1.3_Customer_Copy_5_Month_Optimized.xlsx"
MD = XLSX.with_suffix(".md")


def ind(x):
    neg, x = x < 0, abs(round(x))
    s = str(x)
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        s = ",".join(parts) + "," + tail
    return ("-" if neg else "") + s


def fmt(v, h):
    if v is None:
        return ""
    if isinstance(v, (int, float)):
        h = str(h or "")
        if "₹" not in h and ("%" in h or (0 < abs(v) <= 1 and "Share" in h)):
            return f"{v * 100:.1f}%"
        if "₹" in h or "US$" in h or "$" in h:
            return ind(v)
        if isinstance(v, float):
            return f"{v:,.1f}"
        return f"{v:,}"
    return str(v).replace("|", "/").replace("\n", " ")


def table(ws, hdr_row, first, last=None, cols=None, money_cols=()):
    head = [c.value for c in ws[hdr_row]]
    cols = cols or [i for i, h in enumerate(head) if h is not None]
    out = ["| " + " | ".join(str(head[i] if head[i] is not None else "#") for i in cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    last = last or ws.max_row
    for r in range(first, last + 1):
        row = [c.value for c in ws[r]]
        if all(row[i] is None for i in cols):
            continue
        cells = []
        for i in cols:
            h = head[i] if i not in money_cols else "₹"
            cells.append(fmt(row[i], h))
        bold = str(row[0] or row[1] or "").upper().startswith(("TOTAL", "TOTAL")) or str(row[1] or "").startswith("TOTAL")
        if bold:
            cells = [f"**{c}**" if c else c for c in cells]
        out.append("| " + " | ".join(cells) + " |")
    return "\n".join(out) + "\n"


def main():
    wb = openpyxl.load_workbook(XLSX, data_only=True)
    A = []
    s = wb["Optimized Summary"]
    A.append("# AI Growth Engine (V12 full scope): optimized solo build cost, 5-month build window\n")
    A.append(f"*{s['A2'].value}*\n")
    A.append("## 1. Optimized summary\n")
    A.append(table(s, 4, 5, 10))
    A.append("### 1.1 Category detail\n")
    A.append(table(s, 12, 13, 18, cols=[0, 1, 2], money_cols=(2,)))
    A.append("### 1.2 Key figures\n")
    kf = ["| Key figure | Value |", "|---|---|"]
    for r in range(21, 27):
        v = s.cell(r, 3).value
        kf.append(f"| {s.cell(r, 2).value} | {f'{v:,.0f}' if isinstance(v, (int, float)) else v} |")
    A.append("\n".join(kf) + "\n")
    A.append(f"{s['B28'].value}\n")

    A.append("## 2. A. Solo builder labour\n")
    A.append(table(wb["Solo Builder Labour"], 3, 4, 17))
    A.append("## 3. B. API and subscriptions during the build (5 months)\n")
    A.append(table(wb["API Subscriptions"], 3, 4, 16))
    A.append("## 4. C. Platform costs during the build (5 months)\n")
    A.append(table(wb["Platform Costs"], 3, 4, 16))
    A.append("## 5. Month-by-month cost over the 5-month build\n")
    A.append(table(wb["5-Month Cost Plan"], 3, 4, 9))
    A.append("## 6. Revised payment schedule\n")
    A.append(f"*{wb['Payment Schedule']['A2'].value}*\n")
    A.append(table(wb["Payment Schedule"], 3, 4, 11 - 1 + 0))

    sp = wb["Shared Platform Explained"]
    A.append("## 7. Shared platform and items not specific to one service\n")
    for r in range(3, 8):
        t = sp.cell(r, 1).value
        if t:
            k, _, rest = t.partition(": ")
            A.append(f"- **{k}:** {rest}" if rest else f"- {t}")
    A.append("\n**These shared costs are already inside the total build cost** (they are part of labour, Claude API and tool subscriptions above).\n")
    hr = next(r for r in range(1, sp.max_row + 1) if sp.cell(r, 1).value == "Type")
    A.append(table(sp, hr, hr + 1, sp.max_row - 1))
    sh = sp.cell(sp.max_row, 4).value
    A.append(f"Shared platform share of the build: **{sh * 100:.1f}%**; service-specific: **{(1 - sh) * 100:.1f}%**.\n")

    A.append("## 8. Build cost by item type\n")
    A.append(table(wb["Build Cost by Type"], 1, 2))
    A.append("## 9. Build by service, end to end\n")
    sv = wb["Build by Service E2E"]
    A.append(table(sv, 1, 2, cols=[0, 1, 3, sv.max_column - 2, sv.max_column - 1]))
    A.append("## 10. Build by epic, end to end\n")
    ep = wb["Build by Epic E2E"]
    A.append(table(ep, 1, 2, cols=[0, 1, 2, ep.max_column - 1]))
    A.append("## 11. Tech stack, skills and coding languages\n")
    A.append(table(wb["Tech Stack"], 1, 2))
    A.append("## 12. Assumptions\n")
    asm = wb["Assumptions"]
    rows = ["| Assumption | Value |", "|---|---|"]
    for r in range(2, asm.max_row + 1):
        k, v = asm.cell(r, 1).value, asm.cell(r, 2).value
        if k == "GST rate":
            v = f"{v * 100:.0f}%"
        elif isinstance(v, float):
            v = f"{v:,.2f}"
        rows.append(f"| {k} | {v} |")
    A.append("\n".join(rows) + "\n")
    A.append("The full item register (6,972 items with builder-days, labour, Claude API and tool subscriptions per item, plus 24 per-type sheets) is in the Excel file of the same name.\n")
    MD.write_text("\n".join(A), encoding="utf-8")
    subprocess.run(["bash", str(HERE.parent / "make_pdf.sh"), str(MD), "AI Growth Engine · Optimized Solo Build Cost v1.3 · 5-Month"], check=True)
    print("wrote", MD.with_suffix(".pdf"))


if __name__ == "__main__":
    main()
