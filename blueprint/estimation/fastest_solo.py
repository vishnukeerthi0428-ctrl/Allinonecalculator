#!/usr/bin/env python3
"""Part C of cost breakdown v1.2: the fastest a single person using Claude can build the full V12 scope end to end,
with the same four cost tables (build, subscriptions, during the build, after the build)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import solo_v12_model as S  # noqa: E402

FX = S.FX
SCEN = "Stretch (high acceleration + credit + larger fleet)"
K = 0                                   # low (optimistic) traditional effort
PLAN = S.plan(SCEN, K)
PD = sum(r["pd"] for r in PLAN)
AGENT_PD = sum(r["agent_pd"] for r in PLAN)
MONTHS = PLAN[-1]["end"]
CAL_DAYS = MONTHS * 30.44
END = {r["id"]: r["end"] for r in PLAN}

# builder subscriptions: v1.1 list plus a third Claude Max seat for the larger agent fleet
SUBS = list(S.BUILD_SUBS) + [("Claude Max 20x seat 3 (larger parallel agent fleet)", 200, "Third stream of parallel agent sessions (stretch scenario)")]
SUBS_USD = sum(s[1] for s in SUBS)
EXTRA_SEAT = 200 * FX * MONTHS

LABOUR = sum(r["labour"] for r in PLAN)
TOKENS = sum(r["tokens"] for r in PLAN)
SUBS_TOT = sum(r["subs"] for r in PLAN) + EXTRA_SEAT
CONT = sum(r["cont"] for r in PLAN)
FEE = LABOUR + TOKENS + SUBS_TOT + CONT
REVIEWER = S.REVIEWER_M * MONTHS
STAGING = S.STAGING_USD * FX * MONTHS + S.EU_STAGING_USD * FX * max(0, MONTHS - END["INV-R2"])
EXT = [sum(x[3 + i] for x in S.EXTERNAL) * 1e5 for i in range(3)]
INSURANCE_Y = 600000
INS_DURING = INSURANCE_Y * MONTHS / 12
ONE_EXTRA = [("External WCAG 2.2 AA accessibility audit", 250000), ("Customer legal pack: MSA, ToS, privacy, DPA, AUP, SLA", 300000),
             ("Hardware security keys (2)", 10000), ("Load-test and DR-drill burst infrastructure", 100000),
             ("Telephony numbers set-up per launch country", 50000), ("Trademark filing", 20000), ("Go-live cut-over rehearsal and launch window", 50000)]
ONE_EXTRA_T = sum(v for _, v in ONE_EXTRA)
BUILD_ALL = FEE + REVIEWER + STAGING + EXT[1] + ONE_EXTRA_T


def running_during_build(defer):
    """defer=False: every line starts at its release go-live; True: only base hosting + PITR from R1 go-live,
    every other line deferred to the first paying customer (assumed at full completion)."""
    tot, rows = 0.0, []
    for b in S.RUNNING:
        if defer and b[0] not in ("B-S01", "B-S02"):
            m = 0.0
        else:
            m = max(0.0, MONTHS - END["R1" if defer else b[2]])
        rows.append((b, m, b[4] * m))
        tot += b[4] * m
    return tot, rows


RUN_GOLIVE, RUN_ROWS = running_during_build(False)
RUN_DEFER, _ = running_during_build(True)
RUN_M = [sum(b[3 + i] for b in S.RUNNING) for i in range(3)]
RETAINER = S.RETAINER_M
AFTER_M = [RUN_M[i] + RETAINER + INSURANCE_Y / 12 for i in range(3)]


def md(inr, cr, lakh, usd, tbl, date_at):
    L = []
    A = L.append
    A("\n\n# Part C: The fastest a single person using Claude can build it end to end\n")
    A("## 26. Fastest solo build: how it is derived\n")
    A(f"**Least time for one person: {PD:,.0f} working days** ({MONTHS:.1f} months, about {CAL_DAYS:,.0f} calendar days or {MONTHS / 12:.1f} years), from Mon 7 Dec 2026 to about {date_at(MONTHS)}.\n")
    A(tbl(["Driver", "Fastest-solo setting", "Why"], [
        ["Traditional effort", f"Low case of Part 11.20: 4,283 pd (central 6,374)", "Assumes no major rework or scope growth"],
        ["AI acceleration per activity", "High case of Cost Estimate v1.1 (e.g. backend and frontend 65%, test drafting 75%)", "Claude Code with mature agent workflows from day one"],
        ["V12 blueprint credit", "Applied (schema, OpenAPI, 16,548 tests, 1,191 stories already exist)", "§4"],
        ["Parallel agent fleet", "25% of remaining build work, 3 Claude Max seats, +2% orchestration", "Largest fleet one person can review"],
        ["Productive days", f"{S.PROD_DAYS} per month", "Sustainable for a multi-year build; more days burn out a single builder"],
        ["Hard floor", "Every AI-written change is reviewed by the builder and a second reviewer", "Separation of duties (SOC 2, DEC-779)"],
    ]))
    A("It cannot go lower for one person: human review of AI output, security review and integration remain about "
      f"{(1 - AGENT_PD / (AGENT_PD + PD)) * 100:.0f}% of all effort, and only one person can do them.\n")
    A(tbl(["Release", "Builder-days", "Agent person-days", "Months", "Go-live (cumulative)"],
          [[r["id"], f"{r['pd']:,.0f}", f"{r['agent_pd']:,.0f}", f"{r['months']:.1f}", date_at(r["end"])] for r in PLAN]
          + [["**Total**", f"**{PD:,.0f}**", f"**{AGENT_PD:,.0f}**", f"**{MONTHS:.1f}**", f"**{date_at(MONTHS)}**"]]))

    A("## 27. Fastest solo, Table 1: Build cost estimate\n")
    rows = [["1.1", "Builder labour", f"{PD:,.0f} days × ₹{S.DAY_RATE:,.0f}", inr(LABOUR), usd(LABOUR)],
            ["1.2", "AI agent API (background agents)", f"{AGENT_PD:,.0f} agent person-days × ${S.USD_PD:,.2f}", inr(TOKENS), usd(TOKENS)],
            ["1.3", "Builder's AI and dev subscriptions", f"${SUBS_USD}/month × {MONTHS:.1f} months (Table 2)", inr(SUBS_TOT), usd(SUBS_TOT)],
            ["1.4", "Contingency 15% of labour and agent API", "", inr(CONT), usd(CONT)],
            ["", "**Solo build cost (builder fee)**", "1.1–1.4", f"**{inr(FEE)}**", f"**{usd(FEE)}**"],
            ["1.5", "Independent second reviewer, 4 days/month", f"₹28,000 × {MONTHS:.1f}", inr(REVIEWER), usd(REVIEWER)],
            ["1.6", "Staging hosting (IN; EU from R3)", "Table 2", inr(STAGING), usd(STAGING)],
            ["1.7", "Third-party one-time (counsel, audits, certifications, pen tests, translation)", "§9.4 / §22.1, central", inr(EXT[1]), usd(EXT[1])],
            ["1.8", "Other one-time items", "§28.3", inr(ONE_EXTRA_T), usd(ONE_EXTRA_T)],
            ["", "**Total build cost, excl. GST**", "1.1–1.8", f"**{inr(BUILD_ALL)}**", f"**{usd(BUILD_ALL)}**"],
            ["", "GST 18%", "", inr(BUILD_ALL * 0.18), usd(BUILD_ALL * 0.18)],
            ["", "**Total build cost incl. GST**", "", f"**{inr(BUILD_ALL * 1.18)}**", f"**{usd(BUILD_ALL * 1.18)}**"]]
    A(tbl(["#", "Build cost element", "Basis", "₹", "USD"], rows))
    A(f"Builder fee in crore: **{cr(FEE)} + GST**, about {lakh(FEE / MONTHS)} per month for {MONTHS:.0f} months.\n")
    A(tbl(["Release", "Labour", "Agent API", "Subscriptions", "Contingency", "**Builder fee**", "Third-party (central)"],
          [[r["id"], inr(r["labour"]), inr(r["tokens"]), inr(r["subs"] + 200 * FX * r["months"]), inr(r["cont"]), f"**{inr(r['fee'] + 200 * FX * r['months'])}**",
            inr(sum(x[4] for x in S.EXTERNAL if x[2] == r["id"]) * 1e5)] for r in PLAN]
          + [["**Total**", inr(LABOUR), inr(TOKENS), inr(SUBS_TOT), inr(CONT), f"**{inr(FEE)}**", inr(EXT[1])]]))

    A("## 28. Fastest solo, Table 2: Subscriptions (AI tools and every other tool and platform)\n")
    A("### 28.1 Builder's tools while building (inside the builder fee)\n")
    A(tbl(["Tool", "$/month", "₹/month", "Months", "₹ total", "Used for"], [[s[0], f"${s[1]}", inr(s[1] * FX), f"{MONTHS:.1f}", inr(s[1] * FX * MONTHS), s[2]] for s in SUBS]
          + [["**Total**", f"**${SUBS_USD}**", f"**{inr(SUBS_USD * FX)}**", "", f"**{inr(SUBS_TOT)}**", ""]]))
    A("### 28.2 Client-owned platforms while building\n")
    A(tbl(["Platform", "$/month", "₹/month", "₹ total"], [[s[0], f"${s[1]}", inr(s[1] * FX), inr(s[1] * FX * MONTHS)] for s in S.STAGING]
          + [["EU staging copy (after INV-R2)", f"${S.EU_STAGING_USD}", inr(S.EU_STAGING_USD * FX), inr(S.EU_STAGING_USD * FX * max(0, MONTHS - END['INV-R2']))],
             ["**Total**", "", "", f"**{inr(STAGING)}**"]]))
    A("### 28.3 Other one-time items\n")
    A(tbl(["Item", "₹"], [[n, inr(v)] for n, v in ONE_EXTRA] + [["**Total**", f"**{inr(ONE_EXTRA_T)}**"]]))
    A("### 28.4 Production subscriptions\n")
    A("The 32 production lines are the same as §21.2 (Vercel, Supabase, AWS, AI inference, messaging, voice, KYC, NOC/SOC, audits, regions, tax engine…). Their timing is in Table 3 and their steady-state monthly cost in Table 4.\n")

    A("## 29. Fastest solo, Table 3: Cost estimates during the build\n")
    rows, cum = [], 0
    for r in PLAN:
        ext = sum(x[4] for x in S.EXTERNAL if x[2] == r["id"]) * 1e5
        fee = r["fee"] + 200 * FX * r["months"]
        rev = S.REVIEWER_M * r["months"]
        stg = S.STAGING_USD * FX * r["months"] + (S.EU_STAGING_USD * FX * r["months"] if r["start"] >= END["INV-R2"] else 0)
        tot = fee + rev + stg + ext
        cum += tot
        rows.append([r["id"], f"{r['months']:.1f}", inr(fee), inr(rev), inr(stg), inr(ext), f"**{inr(tot)}**", inr(cum)])
    rows.append(["Other one-time items", "", "", "", "", inr(ONE_EXTRA_T), f"**{inr(ONE_EXTRA_T)}**", inr(cum + ONE_EXTRA_T)])
    rows.append(["**Total**", f"**{MONTHS:.1f}**", f"**{inr(FEE)}**", f"**{inr(REVIEWER)}**", f"**{inr(STAGING)}**", f"**{inr(EXT[1] + ONE_EXTRA_T)}**", f"**{inr(BUILD_ALL)}**", ""])
    A(tbl(["Release", "Months", "Builder fee", "Reviewer", "Staging", "Third-party / one-time", "Total", "Cumulative"], rows))
    A("### 29.1 Running costs while the build is still going on\n")
    A("Releases go live one after another, so production costs start before the last release is finished. Two ways to run it:\n")
    A(tbl(["Option", "What runs during the build", "₹ during the build", "USD"], [
        ["A. Switch every line on at its release go-live", "All 32 lines, each from its release", inr(RUN_GOLIVE), usd(RUN_GOLIVE)],
        ["B. Defer until the first paying customer (recommended)", "Only base hosting and PITR from R1 go-live; the rest when a customer needs it", inr(RUN_DEFER), usd(RUN_DEFER)],
        ["Insurance (cyber + professional indemnity) during the build", f"₹{INSURANCE_Y:,}/year", inr(INS_DURING), usd(INS_DURING)],
    ]))
    rows = [[b[0], b[1], b[2], inr(b[4]), f"{m:.0f}", inr(v)] for b, m, v in RUN_ROWS]
    A(tbl(["#", "Line", "Starts at", "₹/month central", "Months live during build (option A)", "₹ during build"], rows + [["", "**Total**", "", "", "", f"**{inr(RUN_GOLIVE)}**"]]))

    A("## 30. Fastest solo, Table 4: Cost after the build, to sustain usage\n")
    A(tbl(["Cost line (per month)", "Low", "Central", "High"], [
        ["Production running lines (32)", inr(RUN_M[0]), inr(RUN_M[1]), inr(RUN_M[2])],
        ["Solo maintenance and enhancement retainer", inr(RETAINER), inr(RETAINER), inr(RETAINER)],
        ["Insurance renewal (per month)", inr(INSURANCE_Y / 12), inr(INSURANCE_Y / 12), inr(INSURANCE_Y / 12)],
        ["**Total per month**", f"**{inr(AFTER_M[0])}**", f"**{inr(AFTER_M[1])}**", f"**{inr(AFTER_M[2])}**"],
        ["Total per month incl. GST", inr(AFTER_M[0] * 1.18), inr(AFTER_M[1] * 1.18), inr(AFTER_M[2] * 1.18)],
        ["**Per year**", f"**{inr(AFTER_M[0] * 12)}**", f"**{inr(AFTER_M[1] * 12)}**", f"**{inr(AFTER_M[2] * 12)}**"],
    ]))
    A("A single maintainer cannot staff 24×7 on-call; the contracted NOC/SOC line (B-S14) covers first-line response and the builder is second line. "
      "The same levers as §23.5 apply: switch on Enterprise, voice, investment and regional lines only when a customer needs them.\n")
    A("## 31. Fastest solo vs 4-month team: side by side\n")
    return "\n".join(L) + "\n"
