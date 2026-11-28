#!/usr/bin/env python3
"""Solo-builder cost model for the full V12 scope (blueprint v1.2).

Effort basis: Part 11.20 traditional plan effort by release (central 6,374 pd). Solo AI-built method: Part 9.10 /
Cost Estimate v1.1 activity accelerations and AI overheads (ai_model.py), the 4% solo coordination saving of the
solo quote v2.0, plus two V12-specific adjustments: credit for artefacts the v1.2 blueprint already ships
(schema.sql, openapi.yaml, 16,548 test cases, 1,191 Gherkin stories) and a parallel agent fleet.
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ai_model as X  # noqa: E402
import model as M  # noqa: E402

FX = 90.0
DAY_RATE = 125_000 / 22          # ₹5,682 per builder day (₹1.25 L per month, senior), as solo quote v2.0
PROD_DAYS = 21                   # productive builder days per month
SOLO_EXTRA = 0.04
SH = {n: s for n, s, _ in M.ACTIVITY_SPLIT}
ACC = {a[0]: a for a in X.ACCEL}
USD_PD = X.usd_per_agent_pd()     # agent API spend per agent person-day

# Release, traditional pd (L, C, H) from Part 11.20a §11.20.3.2; solo build order
RELEASES = [
    ("R0", "Foundation and V12 platform controls", (64, 88, 115)),
    ("R1", "Core platform + SSO/SCIM + developer platform and connectors", (848, 1226, 1725)),
    ("R2-A", "Full V12 catalogue: 39 services, 156 workflows, billing, SLA tiers, 24×7 set-up, SOC 2 Type I", (910, 1407, 2173)),
    ("R2-B", "Bounded mandates, agentic commerce and payments, automatic bids, AI voice and recordings", (480, 704, 1022)),
    ("INV-R1", "Investment Automation I: investor mode, INV-SVC-01…12", (315, 496, 751)),
    ("INV-R2", "Investment Automation II: INV-SVC-13…24, securities packs", (244, 358, 526)),
    ("R3", "EU region, SOC 2 Type II, ISO 27001, managed Kubernetes, de/fr", (203, 294, 411)),
    ("R4", "Global regions UK/ME/APAC/US, tax engine, Arabic RTL, ISO 27701/42001", (91, 138, 204)),
    ("A1", "Advanced foundations (X1–X3)", (368, 538, 765)),
    ("A2", "Growth intelligence", (401, 592, 847)),
    ("A3", "Scale", (322, 478, 685)),
    ("A4", "AI improvement", (36, 55, 80)),
]

# Extra reduction of the remaining builder effort per activity, for artefacts the v1.2 blueprint already contains
CREDIT = {
    "Requirements analysis, backlog and user-story drafting": 0.50,
    "Architecture, security and data design": 0.40,
    "Test strategy and test-case drafting": 0.60,
    "Test automation and execution (unit, SIT, UAT, performance, security)": 0.15,
    "Backend development (APIs, rules, workflows, data)": 0.05,
    "Documentation, training content and handover": 0.20,
}
FLEET_ACTS = ("Backend development (APIs, rules, workflows, data)", "Frontend development (Website and Admin)",
              "AI engineering (agents, gateway, RAG, evaluations)",
              "Test automation and execution (unit, SIT, UAT, performance, security)")

SCENARIOS = {  # name: (acceleration index in ACCEL: 1 high / 2 central / 3 low, credit on?, fleet reduction, fleet overhead)
    "Calibrated (Cost Estimate v1.1 central, no V12 credits)": (2, False, 0.0, 0.0),
    "Recommended (blueprint credit + parallel agent fleet)": (2, True, 0.15, 0.015),
    "Stretch (high acceleration + credit + larger fleet)": (1, True, 0.25, 0.02),
}
REC = "Recommended (blueprint credit + parallel agent fleet)"

# Builder's own subscriptions while building (in the fee), $/month
BUILD_SUBS = [
    ("Claude Max 20x seat 1 (Claude Code, interactive)", 200, "Specs, code, review with the builder"),
    ("Claude Max 20x seat 2 (parallel agent sessions)", 200, "Second stream of agent work running in parallel"),
    ("GitHub Team (1 seat) + Actions minutes", 20, "Repos, CI/CD, code scanning"),
    ("Figma Professional", 16, "UX design (design-heavy months averaged)"),
    ("BrowserStack Live", 29, "Cross-browser and device checks"),
    ("Sentry Team (dev and staging)", 26, "Error tracking while building"),
    ("Google Workspace Business Starter", 7, "Mail, docs"),
    ("Password manager, 2FA keys, VPN (amortised)", 6, "Builder security hygiene"),
]
SUBS_USD = sum(s[1] for s in BUILD_SUBS)

# Client-owned non-production hosting while building ($/month); EU staging from R3, global from R4
STAGING = [("Vercel Pro (staging)", 20), ("Supabase Pro (staging project, IN)", 25), ("AWS ap-south-1 staging (API, workers, Valkey, S3)", 40),
           ("Telephony/SMS/payment sandboxes and test numbers", 15), ("Domain names (≈ 8)", 8)]
STAGING_USD = sum(v for _, v in STAGING)
EU_STAGING_USD = 70
REVIEWER_M = 4 * 7_000           # independent second reviewer, 4 days per month (separation of duties, two-person approval)

# One-time third-party items (Part 11.20b §11.20.9.4), ₹ lakh L / C / H — paid at actuals by the client
EXTERNAL = [
    ("X-01", "Counsel review and sign-off of the 11 marketing rule packs", "R1", 1.00, 1.75, 2.75),
    ("X-02", "Platform-decision legal: Vercel DPA, CRM transfers, edge-transit opinion", "R1", 2.00, 3.50, 5.00),
    ("X-03", "Penetration test incl. SSO, SCIM, developer host, webhooks, connectors", "R1", 2.00, 3.25, 4.50),
    ("X-04", "Independent differential-privacy review; DLT registrations", "R1", 1.10, 1.95, 2.80),
    ("X-05", "Hindi translation of the product chrome", "R1", 0.38, 0.50, 0.75),
    ("X-06", "Tax adviser and legal review: order form, e-sign, refunds", "R2-A", 1.00, 2.25, 3.50),
    ("X-07", "SOC 2 readiness assessment", "R2-A", 3.00, 5.50, 8.00),
    ("X-08", "SOC 2 Type I audit", "R2-A", 9.00, 18.00, 27.00),
    ("X-09", "Counsel: 8 payment, agent-commerce and procurement packs; portal terms", "R2-B", 8.00, 16.00, 27.00),
    ("X-10", "Pen test: agent gateway, PSP webhooks, approval flows; PSP certification", "R2-B", 3.00, 5.50, 9.50),
    ("X-11", "Voice: counsel per country (6), DPIA, voice pen test, telecom registrations", "R2-B", 9.20, 20.10, 41.50),
    ("X-12", "Investment I: regulatory opinions IN/US/EU/UK, counsel UAT, DPIA, data-room pen test", "INV-R1", 27.50, 49.75, 72.00),
    ("X-13", "Investment II: counsel for 7 securities packs, KYC sandbox", "INV-R2", 48.80, 76.40, 104.00),
    ("X-14", "EU: DPIA, EU AI Act file, member-state counsel, Art. 27 representative", "R3", 5.00, 9.00, 15.00),
    ("X-15", "ISO/IEC 27001 certification", "R3", 8.00, 14.00, 20.00),
    ("X-16", "EU-stack penetration test", "R3", 1.50, 2.75, 4.00),
    ("X-17", "German and French translation", "R3", 0.75, 1.25, 2.00),
    ("X-18", "ISO/IEC 27701 and ISO/IEC 42001 certification", "R4", 10.00, 20.00, 30.00),
    ("X-19", "Per-market counsel: UK, UAE, Singapore, Australia, US", "R4", 20.00, 35.00, 50.00),
    ("X-20", "Tax adviser per market (6 markets)", "R4", 6.00, 12.00, 18.00),
    ("X-21", "Multi-region and BYOK penetration test", "R4", 1.50, 2.75, 4.00),
    ("X-22", "Arabic translation and RTL legal templates", "R4", 0.38, 0.75, 1.25),
    ("X-23", "Independent red-team before A3 enablement", "A3", 0.75, 1.25, 2.00),
]

# Recurring running lines after go-live (Part 11.20b §11.20.9.6), ₹/month L / C / H, release that switches them on.
# B-S33 (10-FTE sustain team) is replaced by the solo maintenance retainer; B-S34 is optional and excluded.
RUNNING = [
    ("B-S01", "Pilot hosting base: Vercel + Supabase + AWS Mumbai, AI, email, monitoring (DEC-422)", "R0", 26105, 30734, 35362),
    ("B-S02", "Point-in-time recovery add-on (RPO 15 min)", "R0", 8500, 9150, 9800),
    ("B-S03", "Platform decisions IN: standby, WAL archive, log drains, WAF, evaluations, benchmarks", "R1", 13800, 30900, 48000),
    ("B-S04", "AI evaluation lines and new-agent tokens", "R1", 580, 1676, 4586),
    ("B-S05", "Translation maintenance and parity CI", "R1", 750, 2625, 4500),
    ("B-S06", "Webhook workers, SMS-DLT, status host", "R1", 300, 2000, 3700),
    ("B-S07", "SLA, status page, paging tool, game days, help maintenance", "R1", 5030, 9924, 14818),
    ("B-S08", "Literal-alignment running items", "R1", 1495, 5808, 10120),
    ("B-S09", "Status host, help, metric projections", "R2-A", 300, 3050, 5800),
    ("B-S10", "V12 workflow AI, SMS/RCS, agent gateway, workers", "R2-A", 2589, 3725, 4860),
    ("B-S11", "Logical dumps, SIEM sinks, e-sign envelopes", "R2-A", 150, 1050, 1950),
    ("B-S12", "Annual pen test, bug bounty, audit-sink egress", "R2-A", 12500, 35667, 58833),
    ("B-S13", "CI and provider sandboxes for the SKU test catalogue", "R2-A", 0, 3250, 6500),
    ("B-S14", "24×7 on-call: contracted NOC/SOC first line (DEC-773)", "R2-A", 110000, 185000, 260000),
    ("B-S15", "SOC 2 Type II annual audit, per month", "R2-A", 150000, 262500, 375000),
    ("B-S16", "Enterprise 99.95% topology uplift (recovered via Enterprise pricing)", "R2-A", 55000, 102500, 150000),
    ("B-S17", "Mandates, agentic commerce, payments, bids", "R2-B", 33774, 73314, 114540),
    ("B-S18", "Voice and recordings at 20,000 minutes per month", "R2-B", 62734, 136184, 279725),
    ("B-S19", "Voice annual items (counsel review, relabelling, QA sample), per month", "R2-B", 57500, 115000, 230000),
    ("B-S20", "Investment Automation I (KYC, e-sign, counsel retainer, AI)", "INV-R1", 59377, 121691, 234472),
    ("B-S21", "Investment Automation II (KYC/KYB, screening, counsel, reviewer, AI)", "INV-R2", 95787, 238957, 562871),
    ("B-S22", "EU stack hosting copy", "R3", 8400, 11025, 13650),
    ("B-S23", "EU cell of the platform-decision lines", "R3", 11500, 25000, 38500),
    ("B-S24", "EU increment for mandates and commerce", "R3", 2500, 4650, 7300),
    ("B-S25", "Managed Kubernetes for IN and EU stacks", "R3", 20000, 40000, 60000),
    ("B-S26", "ISO 27001 surveillance audits, per month", "R3", 25000, 45833, 66667),
    ("B-S27", "Four further regions: hosting copy + managed Kubernetes", "R4", 73600, 123250, 174600),
    ("B-S28", "Global tax-engine subscription", "R4", 15000, 37500, 60000),
    ("B-S29", "Translation maintenance de, fr, ar", "R4", 2250, 5625, 9000),
    ("B-S30", "ISO 27701 and 42001 surveillance audits, per month", "R4", 33333, 66667, 100000),
    ("B-S31", "Advanced X1–X3 running", "A1", 12546, 29382, 46218),
    ("B-S32", "AI improvement running A2–A4", "A2", 4364, 12986, 21965),
]
RETAINER_M = 150_000             # solo maintenance and enhancement retainer after go-live (replaces the 10-FTE sustain team)


def activity_rows(trad, scen):
    idx, credit, fleet, fleet_ovh = SCENARIOS[scen]
    rows = []
    for a in X.ACCEL:
        t = trad * SH[a[0]]
        s = t * (1 - a[idx])
        agent = t * a[idx]
        if credit and a[0] in CREDIT:
            agent += s * CREDIT[a[0]] * 0.3          # part of the credited work still needs agent runs to adapt artefacts
            s *= 1 - CREDIT[a[0]]
        if fleet and a[0] in FLEET_ACTS:
            agent += s * fleet
            s *= 1 - fleet
        rows.append([a[0], t, s, agent])
    for o in X.OVERHEAD:
        rows.append(["Added by AI-built delivery: " + o[0], 0, trad * o[2], 0])
    if fleet_ovh:
        rows.append(["Added by AI-built delivery: Parallel agent-fleet orchestration and merge", 0, trad * fleet_ovh, 0])
    s = sum(r[2] for r in rows)
    for r in rows:
        r[2] *= (1 - SOLO_EXTRA / (s / trad)) if s else 1   # solo coordination saving of 4% of traditional
    return rows


def release_cost(trad, scen):
    rows = activity_rows(trad, scen)
    pd = sum(r[2] for r in rows)
    agent_pd = sum(r[3] for r in rows)
    months = pd / PROD_DAYS
    labour = pd * DAY_RATE
    subs = SUBS_USD * months * FX
    tokens = agent_pd * USD_PD * FX
    cont = 0.15 * (labour + tokens)
    return dict(trad=trad, pd=pd, agent_pd=agent_pd, months=months, labour=labour, subs=subs, tokens=tokens, cont=cont,
                fee=labour + subs + tokens + cont, rows=rows)


def plan(scen, k=1):
    """k: 0 low, 1 central, 2 high traditional effort"""
    out, t = [], 0.0
    for rid, name, tr in RELEASES:
        c = release_cost(tr[k], scen)
        c.update(id=rid, name=name, start=t, end=t + c["months"])
        t += c["months"]
        out.append(c)
    return out


if __name__ == "__main__":
    for s in SCENARIOS:
        for k in (0, 1, 2):
            p = plan(s, k)
            pd = sum(r["pd"] for r in p); fee = sum(r["fee"] for r in p); m = p[-1]["end"]
            print(f"{s[:12]:12} k{k} pd {pd:7,.0f} months {m:6.1f} yrs {m/12:5.1f} fee ₹{fee/1e7:5.2f} Cr")
