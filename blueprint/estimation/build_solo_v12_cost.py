#!/usr/bin/env python3
"""Solo-builder cost breakdown for the full V12 scope (blueprint v1.2): Markdown + PDF.

Usage: python3 blueprint/estimation/build_solo_v12_cost.py
"""
import datetime as dt
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import solo_v12_model as S  # noqa: E402

BP = HERE.parent
OUT = BP / "final" / "estimation"
OUT.mkdir(parents=True, exist_ok=True)
NAME = "AI_Growth_Engine_V12_Solo_Builder_Cost_Breakdown_v1.0"
FX, GST = S.FX, 0.18
START = dt.date(2026, 12, 7)


def ind(n):
    n = round(n)
    s = str(abs(int(n)))
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        s = ",".join(parts) + "," + tail
    return ("-" if n < 0 else "") + s


def inr(x):
    return "₹" + ind(x)


def lakh(x):
    return f"₹{x / 1e5:,.2f} L"


def cr(x):
    return f"₹{x / 1e7:,.2f} Cr"


def usd(x_inr):
    v = x_inr / FX
    return f"${v / 1e6:,.2f} M" if v >= 1e6 else f"${v:,.0f}"


def date_at(months):
    d = START + dt.timedelta(days=months * 30.44)
    return d.strftime("%b %Y")


def tbl(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "|".join(["---"] * len(head)) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------- computations
P = {k: S.plan(S.REC, k) for k in (0, 1, 2)}
C = P[1]
END = {k: P[k][-1]["end"] for k in P}
REL_END = {r["id"]: r["end"] for r in C}


def totals(p):
    return {f: sum(r[f] for r in p) for f in ("trad", "pd", "agent_pd", "labour", "subs", "tokens", "cont", "fee")}


T = {k: totals(P[k]) for k in P}
STAGING = {k: S.STAGING_USD * FX * END[k] + S.EU_STAGING_USD * FX * max(0, END[k] - {r["id"]: r["end"] for r in P[k]}["INV-R2"]) for k in P}
REVIEWER = {k: S.REVIEWER_M * END[k] for k in P}
EXT = [sum(x[3 + i] for x in S.EXTERNAL) * 1e5 for i in range(3)]
ONE = {k: T[k]["fee"] + STAGING[k] + REVIEWER[k] + EXT[k] for k in P}


def run_during_build(k):
    ends = {r["id"]: r["end"] for r in P[k]}
    tot, rows = 0.0, []
    for b in S.RUNNING:
        m = max(0.0, END[k] - ends[b[2]])
        v = b[3 + k] * m
        tot += v
        rows.append((b, m, v))
    return tot, rows


RUNB = {k: run_during_build(k)[0] for k in P}
STEADY = [sum(b[3 + i] for b in S.RUNNING) for i in range(3)]
STEADY_ALL = [s + S.RETAINER_M for s in STEADY]
MONTHLY_FEE = T[1]["fee"] / END[1]

# phased view (central)
PHASES = [("Phase 1: sellable core", ["R0", "R1"]),
          ("Phase 2: full V12 catalogue", ["R2-A"]),
          ("Phase 3: consequential capabilities", ["R2-B"]),
          ("Phase 4: Investment Automation", ["INV-R1", "INV-R2"]),
          ("Phase 5: EU and global, certifications", ["R3", "R4"]),
          ("Phase 6: advanced A1–A4", ["A1", "A2", "A3", "A4"])]

# scenario comparison (central effort)
SC = {}
for s in S.SCENARIOS:
    p = S.plan(s, 1)
    SC[s] = (sum(r["pd"] for r in p), p[-1]["end"], sum(r["fee"] for r in p))

# activities (central, all releases)
ACT = {}
for r in C:
    for name, t, s, a in r["rows"]:
        v = ACT.setdefault(name, [0, 0, 0])
        v[0] += t; v[1] += s; v[2] += a

# ---------------------------------------------------------------- document
L = []
A = L.append
A("# AI Growth Engine: Solo-Builder Cost Breakdown for the Full V12 Scope")
A("")
A(tbl(["Field", "Value"], [
    ["Document", "Solo-builder cost breakdown, v1.0"],
    ["Date", "28 Nov 2026"],
    ["Scope priced", "Application Blueprint v1.2 (Parts 0–11.25): the original 38-document scope, V11 alignment and advanced A1–A3, and customer revision V12 with every Founder decision DEC-770…791"],
    ["Builder", "One senior full-stack builder using Claude Code and a parallel AI agent fleet"],
    ["Currency", f"INR, with USD at ₹{FX:.0f} = $1. All amounts exclude GST at 18% unless stated"],
    ["Effort source", "Part 11.20 master implementation plan (traditional effort 4,283 / 6,374 / 9,302 person-days)"],
    ["Method", "Cost Estimate v1.1 AI-built method (DEC-420) and solo quote v2.0, plus V12 credits; model in `estimation/solo_v12_model.py`"],
]))

A("## 1. Summary\n")
A("**The honest headline: the full V12 scope is too large for one person to finish in a commercially useful time.** With AI doing a large share of the work, one builder still needs about "
  f"**{T[1]['pd']:,.0f} builder-days, or {END[1] / 12:.1f} years** (range {END[0] / 12:.1f}–{END[2] / 12:.1f} years). The cost is affordable; the calendar is the problem. "
  "This document prices the full scope as asked, release by release, and then shows the phased way a solo builder can make it pay (§10).\n")
A(tbl(["Cost element (one-time unless stated)", "Low", "**Central**", "High", "USD central", "Who pays"], [
    ["A. Builder fee: labour, AI subscriptions, agent API, 15% contingency (§5)", cr(T[0]["fee"]), f"**{cr(T[1]['fee'])}**", cr(T[2]["fee"]), usd(T[1]["fee"]), "Fee to the builder"],
    ["B. Independent second reviewer, 4 days/month (separation of duties) (§7)", cr(REVIEWER[0]), f"**{cr(REVIEWER[1])}**", cr(REVIEWER[2]), usd(REVIEWER[1]), "Client, at actuals"],
    ["C. Staging hosting while building (§7)", cr(STAGING[0]), f"**{cr(STAGING[1])}**", cr(STAGING[2]), usd(STAGING[1]), "Client, at actuals"],
    ["D. Third-party one-time: counsel, audits, certifications, pen tests, translation (§6)", cr(EXT[0]), f"**{cr(EXT[1])}**", cr(EXT[2]), usd(EXT[1]), "Client, at actuals"],
    ["**Total one-time (A+B+C+D)**", f"**{cr(ONE[0])}**", f"**{cr(ONE[1])}**", f"**{cr(ONE[2])}**", f"**{usd(ONE[1])}**", ""],
    ["E. Running costs during the build, as each release goes live (§8)", cr(RUNB[0]), f"**{cr(RUNB[1])}**", cr(RUNB[2]), usd(RUNB[1]), "Client (recurring)"],
    ["F. Steady-state running after full go-live, per month, incl. solo retainer (§8)", lakh(STEADY_ALL[0]), f"**{lakh(STEADY_ALL[1])}**", lakh(STEADY_ALL[2]), usd(STEADY_ALL[1]), "Client (recurring)"],
    ["Calendar to complete everything", f"{END[0] / 12:.1f} yrs", f"**{END[1] / 12:.1f} yrs**", f"{END[2] / 12:.1f} yrs", "", ""],
]))
A(f"**Quote a solo builder can give (central):** builder fee **{cr(round(T[1]['fee'], -5))} + GST** "
  f"(= {cr(T[1]['fee'] * (1 + GST))} incl. GST), invoiced monthly at about **{lakh(MONTHLY_FEE)} per month** for {END[1]:.0f} months, "
  f"plus third-party and hosting costs at actuals (estimate {cr(EXT[1] + STAGING[1] + REVIEWER[1])}).\n")
A("For comparison, the staffed plan of Part 11.20 delivers the same scope in 21 months (8 Sep 2028) for ₹19.11 Cr development. "
  "The solo route costs about a third of that in cash but takes about eight times longer.\n")

A("## 2. Scope being priced\n")
A(tbl(["Item", "Count (blueprint v1.2)"], [
    ["Automation services and workflows", "39 SM-SVC services with 156 workflows; Investment Automation 24 INV-SVC services with 96 workflows"],
    ["AI agents / automations / platform workflows", "179 / 273 / 58"],
    ["User stories / executable tests", "1,191 stories (4,269–7,502 SP) / 16,548 tests (13,710 in the consolidated register)"],
    ["API operations / database tables", "1,122 operations (OpenAPI 3.1) / 470 tables, 1,610 RLS policies"],
    ["Screens", "368 (Website and Admin, desktop and mobile)"],
    ["Regions", "India (Mumbai) and EU, then UK, Middle East, APAC, US"],
    ["Rule packs for counsel", "27 drafts; each capability activates per jurisdiction only after counsel sign-off"],
    ["Enterprise", "SSO/SCIM, developer platform and connectors, SLA tiers 99.9%/99.95%, 24×7 on-call, SOC 2, ISO 27001/27701/42001"],
]))
A(tbl(["Release", "Content", "Traditional effort pd (L / C / H)"], [[r[0], r[1], f"{r[2][0]:,} / {r[2][1]:,} / {r[2][2]:,}"] for r in S.RELEASES]
      + [["**Total**", "", "**4,283 / 6,374 / 9,302**"]]))

A("## 3. Method\n")
A("1. **Traditional effort** per release is taken from Part 11.20 §11.20.3.2, after its removal of double-counted work (7,908 → 6,374 pd central).")
A("2. **AI acceleration per activity** is the Cost Estimate v1.1 central case (`ai_model.py`): each activity's share of the work (Requirements 7%, UX 6%, Architecture 6%, Backend 27%, Frontend 15%, AI engineering 10%, Test drafting 4%, Test automation 11%, DevOps 6%, PM 5%, Docs 3%) is reduced by the share AI agents take on.")
A("3. **AI overheads are added back:** agent orchestration and specs 4%, human review of AI output 7%, security and provenance review 1.5%, rework of AI defects 3% of traditional effort.")
A("4. **Solo saving:** no team ceremonies or hand-offs, 4% of traditional effort.")
A("5. **V12 blueprint credit (new):** the v1.2 blueprint already ships a validated database schema, an OpenAPI contract, 16,548 test cases and 1,191 Gherkin stories. Remaining builder effort is reduced by: Requirements 50%, Architecture/data 40%, Test drafting 60%, Test automation 15%, Documentation 20%, Backend 5%.")
A("6. **Parallel agent fleet (new):** a second Claude Max seat runs agent sessions in parallel, taking a further 15% of remaining Backend, Frontend, AI and Test-automation work, with 1.5% added for orchestration and merging.")
A(f"7. **Calendar:** {S.PROD_DAYS} productive days per month; releases built one after another from Mon 7 Dec 2026.")
A(f"8. **Prices:** builder day {inr(S.DAY_RATE)} (₹1.25 L per month, senior); agent API ${S.USD_PD:,.2f} per agent person-day; contingency 15% of labour and agent API.\n")
A(tbl(["Scenario (central effort)", "Builder-days", "Calendar", "Builder fee"], [[s, f"{v[0]:,.0f}", f"{v[1] / 12:.1f} years", cr(v[2])] for s, v in SC.items()]))
A("The **Recommended** scenario is used throughout. As under DEC-420, it is confirmed or corrected at the Sprint 2 calibration gate with measured data.\n")

A("## 4. Effort and calendar by release (central)\n")
rows = []
for r in C:
    rows.append([r["id"], f"{r['trad']:,.0f}", f"{r['pd']:,.0f}", f"{r['agent_pd']:,.0f}", f"{r['months']:.1f}",
                 date_at(r["start"]), date_at(r["end"])])
rows.append(["**Total**", f"**{T[1]['trad']:,.0f}**", f"**{T[1]['pd']:,.0f}**", f"**{T[1]['agent_pd']:,.0f}**", f"**{END[1]:.1f}**", "Dec 2026", f"**{date_at(END[1])}**"])
A(tbl(["Release", "Traditional pd", "Solo builder-days", "AI agent person-days", "Months", "Start", "Go-live"], rows))
A(tbl(["Effort case", "Traditional pd", "Builder-days", "Months", "Years", "Finish"],
      [[n, f"{T[k]['trad']:,.0f}", f"{T[k]['pd']:,.0f}", f"{END[k]:.0f}", f"{END[k] / 12:.1f}", date_at(END[k])] for n, k in (("Low", 0), ("Central", 1), ("High", 2))]))

A("## 5. Builder fee breakdown\n")
A("### 5.1 By release (central)\n")
rows = [[r["id"], lakh(r["labour"]), lakh(r["subs"]), lakh(r["tokens"]), lakh(r["cont"]), f"**{lakh(r['fee'])}**", usd(r["fee"])] for r in C]
rows.append(["**Total**", f"**{lakh(T[1]['labour'])}**", f"**{lakh(T[1]['subs'])}**", f"**{lakh(T[1]['tokens'])}**", f"**{lakh(T[1]['cont'])}**", f"**{lakh(T[1]['fee'])}**", f"**{usd(T[1]['fee'])}**"])
A(tbl(["Release", "Builder labour", "AI and dev subscriptions", "Agent API", "Contingency 15%", "Builder fee", "USD"], rows))
A("### 5.2 Low / central / high\n")
A(tbl(["Component", "Low", "Central", "High"], [[n, cr(T[0][f]), cr(T[1][f]), cr(T[2][f])] for n, f in (
    ("Builder labour (builder-days × ₹5,682)", "labour"), ("AI and development subscriptions", "subs"), ("Agent API (background agents)", "tokens"),
    ("Contingency", "cont"), ("**Builder fee**", "fee"))]))
A("### 5.3 Effort by activity (central, all releases)\n")
rows = []
for name, (t, s, a) in ACT.items():
    rows.append([name, f"{t:,.0f}", f"{s:,.0f}", f"{a:,.0f}", f"{(1 - s / t) * 100:.0f}%" if t else "added"])
rows.append(["**Total**", f"**{sum(v[0] for v in ACT.values()):,.0f}**", f"**{sum(v[1] for v in ACT.values()):,.0f}**", f"**{sum(v[2] for v in ACT.values()):,.0f}**",
             f"**{(1 - T[1]['pd'] / T[1]['trad']) * 100:.0f}%**"])
A(tbl(["Activity", "Traditional pd", "Builder-days", "AI agent person-days", "Builder saving"], rows))
A("### 5.4 What AI does and what the builder does\n")
A(tbl(["Area", "Fully automated by AI agents (builder reviews)", "Partially automated (builder leads, AI drafts)", "Builder only"], [
    ["Requirements", "Story refinement from the 1,191 blueprint stories, Gherkin expansion, traceability updates", "Backlog ordering, acceptance with the client", "Scope decisions, client sign-off"],
    ["Design", "Component variants, design tokens, accessibility checks", "Screen layouts for 368 screens", "UX decisions, brand"],
    ["Backend", "CRUD/API scaffolding from openapi.yaml, migrations from schema.sql, serializers, unit tests", "Workflow engine, PDP, billing, mandates, payments", "Security-critical paths, money paths, final review"],
    ["Frontend", "Screens from the component library, i18n wiring, RTL", "Complex flows (approvals, mandates, data room)", "Usability review"],
    ["AI", "Prompt and evaluation-case generation, golden sets", "Agent tools, RAG, gateway policies", "Model-registry approvals, safety sign-off"],
    ["Testing", "Generated combinatorial cases (2,670 + 6,604 Examples rows) into automated suites", "SIT, performance, DR drills", "UAT with the client, go/no-go"],
    ["DevOps", "Terraform from the IaC outline, CI workflows, dashboards", "Region stamps, managed Kubernetes", "Production access, secrets, incident command"],
]))

A("## 6. Third-party one-time costs (paid by the client at actuals)\n")
A("A solo builder cannot replace these. Counsel, auditors, certification bodies and penetration testers must be independent. Amounts are from Part 11.20b §11.20.9.4; they are estimates until quotes arrive.\n")
rows = [[x[0], x[1], x[2], f"{x[3]:.2f}", f"{x[4]:.2f}", f"{x[5]:.2f}"] for x in S.EXTERNAL]
rows.append(["", "**Total**", "", f"**{EXT[0] / 1e5:,.2f}**", f"**{EXT[1] / 1e5:,.2f}**", f"**{EXT[2] / 1e5:,.2f}**"])
A(tbl(["#", "Item", "Release", "₹ L low", "₹ L central", "₹ L high"], rows))
A("Investment Automation (X-12, X-13) is ₹1.26 Cr central of this, mostly securities counsel. Removing or deferring the investment product is the single largest lever on third-party cost.\n")

A("## 7. Subscriptions and support while building\n")
A("### 7.1 Builder's subscriptions (inside the builder fee)\n")
A(tbl(["Subscription", "$ / month", "₹ / month", "Purpose"], [[s[0], f"${s[1]}", inr(s[1] * FX), s[2]] for s in S.BUILD_SUBS]
      + [["**Total**", f"**${S.SUBS_USD}**", f"**{inr(S.SUBS_USD * FX)}**", f"× {END[1]:.0f} months = {cr(T[1]['subs'])}"]]))
A("### 7.2 Client-owned staging and support (at actuals)\n")
A(tbl(["Item", "Per month", "Months (central)", "Total (central)"], [[s[0], inr(s[1] * FX), f"{END[1]:.0f}", lakh(s[1] * FX * END[1])] for s in S.STAGING]
      + [["EU staging copy (from R3 build start)", inr(S.EU_STAGING_USD * FX), f"{END[1] - REL_END['INV-R2']:.0f}", lakh(S.EU_STAGING_USD * FX * (END[1] - REL_END['INV-R2']))],
         ["Independent second reviewer: 4 days × ₹7,000 (two-person approval, separation of duties for SOC 2)", inr(S.REVIEWER_M), f"{END[1]:.0f}", lakh(REVIEWER[1])],
         ["**Total**", "", "", f"**{lakh(STAGING[1] + REVIEWER[1])}**"]]))

A("## 8. Running costs (recurring, paid by the client)\n")
A("Each line starts when the release that needs it goes live. The 10-person sustain team of the staffed plan (B-S33) is replaced by the solo retainer; optional compliance tooling (B-S34) is excluded.\n")
_, rb = run_during_build(1)
rows = [[b[0], b[1], b[2], inr(b[3]), inr(b[4]), inr(b[5]), f"{m:.0f}", lakh(v)] for b, m, v in rb]
rows.append(["", "Solo maintenance and enhancement retainer (after full go-live)", "All", inr(S.RETAINER_M), inr(S.RETAINER_M), inr(S.RETAINER_M), "—", "—"])
rows.append(["", "**Total per month at steady state**", "", f"**{inr(STEADY_ALL[0])}**", f"**{inr(STEADY_ALL[1])}**", f"**{inr(STEADY_ALL[2])}**", "", f"**{cr(RUNB[1])}** during build"])
A(tbl(["#", "Running line", "Starts at", "₹/month low", "₹/month central", "₹/month high", "Months live during build", "Cost during build (central)"], rows))
A("The largest recurring items are the 24×7 NOC/SOC contract, the SOC 2 Type II audit, voice minutes and the investment-product KYC and counsel retainers. "
  "A solo route should switch these on **only when the first paying customer needs them**, not at each release gate. That alone avoids most of the running cost during the build.\n")
A("### 8.1 Run-rate by stage (central, per month)\n")
acc, rows = 0, []
for rid, name, _ in S.RELEASES:
    add = sum(b[4] for b in S.RUNNING if b[2] == rid)
    acc += add
    rows.append([rid, inr(add), inr(acc), date_at(REL_END[rid])])
A(tbl(["After release", "Added per month", "Cumulative per month", "From (central)"], rows))

A("## 9. Grand total\n")
A(tbl(["", "Low", "Central", "High", "USD central"], [
    ["Builder fee (A)", cr(T[0]["fee"]), cr(T[1]["fee"]), cr(T[2]["fee"]), usd(T[1]["fee"])],
    ["Reviewer + staging (B+C)", cr(REVIEWER[0] + STAGING[0]), cr(REVIEWER[1] + STAGING[1]), cr(REVIEWER[2] + STAGING[2]), usd(REVIEWER[1] + STAGING[1])],
    ["Third-party one-time (D)", cr(EXT[0]), cr(EXT[1]), cr(EXT[2]), usd(EXT[1])],
    ["**One-time total, excl. GST**", f"**{cr(ONE[0])}**", f"**{cr(ONE[1])}**", f"**{cr(ONE[2])}**", f"**{usd(ONE[1])}**"],
    ["One-time total, incl. 18% GST", cr(ONE[0] * 1.18), cr(ONE[1] * 1.18), cr(ONE[2] * 1.18), usd(ONE[1] * 1.18)],
    ["Running during the build if every line starts at go-live (E)", cr(RUNB[0]), cr(RUNB[1]), cr(RUNB[2]), usd(RUNB[1])],
    ["Running per month after full go-live (F)", lakh(STEADY_ALL[0]), lakh(STEADY_ALL[1]), lakh(STEADY_ALL[2]), usd(STEADY_ALL[1])],
]))

A("## 10. Making a solo build work: phase it\n")
A("Build and sell in phases. Each phase is a working product that earns revenue before the next starts, and later phases can be dropped or handed to a team without waste.\n")
rows, cum_m, cum_f = [], 0, 0
for n, ids in PHASES:
    rs = [r for r in C if r["id"] in ids]
    m = sum(r["months"] for r in rs); f = sum(r["fee"] for r in rs)
    ext = sum(x[4] for x in S.EXTERNAL if x[2] in ids) * 1e5
    cum_m += m; cum_f += f
    rows.append([n, ", ".join(ids), f"{sum(r['pd'] for r in rs):,.0f}", f"{m:.0f}", lakh(f), lakh(ext), date_at(cum_m), cr(cum_f)])
A(tbl(["Phase", "Releases", "Builder-days", "Months", "Builder fee", "Third-party (central)", "Ready (central)", "Cumulative fee"], rows))
A("**Recommended solo commitment:** Phase 1 (R0 + R1): the core platform with SSO/SCIM and the developer platform, about "
  f"{(REL_END['R1']) / 12:.0f} years and {cr(sum(r['fee'] for r in C if r['id'] in ('R0', 'R1')))} builder fee. Decide at its end whether to continue solo or add builders.\n")
A("### 10.1 Adding builders shortens the calendar\n")
A(tbl(["Builders (each with the same AI set-up)", "Approximate calendar", "Builder fee (central)"], [
    [str(n), f"{END[1] / (n * eff) / 12:.1f} years", cr(T[1]["fee"] * (1 + 0.06 * (n - 1)))] for n, eff in ((1, 1.0), (2, 0.9), (3, 0.85), (5, 0.8))]))
A("Coordination costs about 6% more effort per additional builder; fees stay close to the solo figure because the work is the same.\n")

A("## 11. What a solo builder cannot do alone, and how it is handled\n")
A(tbl(["Requirement", "Why solo is not enough", "Handled by"], [
    ["Two-person approval and separation of duties (SOC 2, DEC-779 mandates)", "No one may approve their own change or mandate", "Independent second reviewer (§7.2); client approvers for mandates"],
    ["24×7 on-call (DEC-773)", "One person cannot cover every hour", "Contracted NOC/SOC first line (B-S14); builder is second line in business hours"],
    ["Counsel sign-off of 27 rule packs", "Legal opinion must be independent", "Counsel at actuals (§6); capabilities stay off until sign-off"],
    ["Penetration tests, audits, certifications", "Must be independent", "Vendors at actuals (§6)"],
    ["Key-person risk", "Illness or exit stops delivery", "Code, IaC and runbooks in the client's repository; monthly handover pack; escrow of credentials"],
]))

A("## 12. Payment terms (recommended)\n")
A(f"- Builder fee invoiced monthly at about {lakh(MONTHLY_FEE)} + GST, against a monthly progress report (stories done, tests passing, measured AI saving).")
A("- 10% of each release's fee held until its release gate passes.")
A("- Third-party and hosting costs contracted by the client directly, or passed through at cost with receipts.")
A("- Re-estimate at the Sprint 2 calibration gate and at each release gate; the fee per builder-day stays fixed.\n")

A("## 13. Assumptions and exclusions\n")
A("- Effort is the Part 11.20 central case; the low and high cases change the calendar and fee proportionally (§4, §5.2).")
A("- AI savings are planning assumptions until measured at the Sprint 2 calibration gate (DEC-420).")
A("- Prices are November 2026 list prices at ₹90 per US dollar; GST is 18%; no inflation over the build period is included. Over a multi-year solo build, expect builder rates and subscriptions to rise.")
A("- Excluded: marketing, sales, customer support staff, office costs, the client's own approvers' time, and per-customer usage beyond the running lines.")
A("- Third-party amounts are estimates until quotes are received (Part 11.20b GAP-1116).\n")
A("**Status: solo-builder cost breakdown v1.0 complete.**")

md = OUT / f"{NAME}.md"
md.write_text("\n".join(L) + "\n", encoding="utf-8")
subprocess.run(["bash", str(BP / "make_pdf.sh"), str(md), "Solo-Builder Cost Breakdown (V12)"], check=True)
print(md, "fee", round(T[1]["fee"]), "one", round(ONE[1]), "years", round(END[1] / 12, 1))
