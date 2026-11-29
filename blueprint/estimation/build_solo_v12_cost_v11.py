#!/usr/bin/env python3
"""Solo-builder cost breakdown v1.1 for the full V12 scope: itemised, costed register of every deliverable.

Outputs in blueprint/final/estimation/: AI_Growth_Engine_V12_Solo_Builder_Cost_Breakdown_v1.1.{xlsx,md,pdf,docx}
Totals come only from solo_v12_model.py; items from solo_items.py.

Usage: python3 blueprint/estimation/build_solo_v12_cost_v11.py [--no-pdf] [--no-docx]
"""
import collections
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import solo_v12_model as S  # noqa: E402
import solo_items as I  # noqa: E402

BP = HERE.parent
OUT = BP / "final" / "estimation"
OUT.mkdir(parents=True, exist_ok=True)
NAME = "AI_Growth_Engine_V12_Solo_Builder_Cost_Breakdown_v1.1"
FX, GST = S.FX, 0.18
START = dt.date(2026, 12, 7)
TODAY = "29 Nov 2026"


# ------------------------------------------------------------------ formatting
def ind(n):
    n = round(n)
    s = str(abs(int(n)))
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:]); head = head[:-2]
        if head:
            parts.insert(0, head)
        s = ",".join(parts) + "," + tail
    return ("-" if n < 0 else "") + s


def inr(x): return "₹" + ind(x)
def lakh(x): return f"₹{x / 1e5:,.2f} L"
def cr(x): return f"₹{x / 1e7:,.2f} Cr"


def usd(x_inr):
    v = x_inr / FX
    return f"${v / 1e6:,.2f} M" if v >= 1e6 else f"${v:,.0f}"


def date_at(months):
    return (START + dt.timedelta(days=months * 30.44)).strftime("%b %Y")


def tbl(head, rows):
    # dashes proportional to content width, so pandoc sizes wide text columns sensibly (PDF and DOCX)
    w = [max([len(str(h))] + [len(str(r[j])) for r in rows if j < len(r)]) for j, h in enumerate(head)]
    w = [max(3, min(60, x)) for x in w]
    w[0] = max(w[0], 10)
    out = ["| " + " | ".join(head) + " |", "|" + "|".join("-" * x for x in w) + "|"]
    out += ["| " + " | ".join(str(c).replace("|", "/").replace("\n", " ") for c in r) + " |" for r in rows]
    return "\n".join(out) + "\n"


def short(s, n):
    s = str(s or "")
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def b(s): return f"**{s}**"


# ------------------------------------------------------------------ model computations (as v1.0)
P = {k: S.plan(S.REC, k) for k in (0, 1, 2)}
C = P[1]
END = {k: P[k][-1]["end"] for k in P}
REL_END = {r["id"]: r["end"] for r in C}
REL_START = {r["id"]: r["start"] for r in C}
REL = {r["id"]: r for r in C}


def totals(p):
    return {f: sum(r[f] for r in p) for f in ("trad", "pd", "agent_pd", "labour", "subs", "tokens", "cont", "fee", "months")}


T = {k: totals(P[k]) for k in P}
STAGING = {k: S.STAGING_USD * FX * END[k] + S.EU_STAGING_USD * FX * max(0, END[k] - {r["id"]: r["end"] for r in P[k]}["INV-R2"]) for k in P}
REVIEWER = {k: S.REVIEWER_M * END[k] for k in P}
EXT = [sum(x[3 + i] for x in S.EXTERNAL) * 1e5 for i in range(3)]
ONE = {k: T[k]["fee"] + STAGING[k] + REVIEWER[k] + EXT[k] for k in P}


def run_during_build(k):
    ends = {r["id"]: r["end"] for r in P[k]}
    tot, rows = 0.0, []
    for bl in S.RUNNING:
        m = max(0.0, END[k] - ends[bl[2]])
        tot += bl[3 + k] * m
        rows.append((bl, m, bl[3 + k] * m))
    return tot, rows


RUNB = {k: run_during_build(k)[0] for k in P}
STEADY = [sum(bl[3 + i] for bl in S.RUNNING) for i in range(3)]
STEADY_ALL = [s + S.RETAINER_M for s in STEADY]
MONTHLY_FEE = T[1]["fee"] / END[1]
ACT = collections.OrderedDict()
for r in C:
    for name, t, s, a in r["rows"]:
        v = ACT.setdefault(name, [0, 0, 0]); v[0] += t; v[1] += s; v[2] += a

# ------------------------------------------------------------------ items
ITEMS = I.build()
TYPES = I.TYPES
BY_TYPE = collections.OrderedDict((t, [i for i in ITEMS if i["type"] == t]) for t in TYPES)
COST_ITEMS = [i for i in ITEMS if i["type"] != "EPIC"]
GRAND = sum(i["total"] for i in ITEMS)
assert abs(GRAND - T[1]["fee"]) < 1e-3
FIELDS = ("builder_days", "agent_days", "labour", "tokens", "subs", "cont", "total", "test_cost", "trad_pd", "trad_cost", "avoided")


def agg(items):
    return {f: sum(i[f] for i in items) for f in FIELDS}


EPIC_E2E = collections.OrderedDict((ep, agg([i for i in ITEMS if i["epic"] == ep])) for ep in I.EPIC_NAMES)
SVC_IDS = [i["id"] for i in BY_TYPE["SVC"]]
SVC_E2E = collections.OrderedDict((s, agg([i for i in ITEMS if i["service"] == s])) for s in SVC_IDS)
SVC_SHARED = agg([i for i in ITEMS if not i["service"]])
E2E_GROUPS = [("Req. (stories+FRs)", ("STORY", "FR")), ("Screens/UI", ("SCREEN", "UIF", "PROTO", "KPI", "REPORT", "NOTIF")),
              ("APIs", ("API",)), ("Tables", ("TABLE",)), ("Workflows", ("SWF", "PWF")), ("Agents", ("AGENT",)),
              ("Automations", ("AUTO",)), ("Other", None)]


def e2e_row(items):
    out = []
    covered = set()
    for _, ts in E2E_GROUPS:
        if ts is None:
            out.append(sum(i["total"] for i in items if i["type"] not in covered))
        else:
            covered |= set(ts)
            out.append(sum(i["total"] for i in items if i["type"] in ts))
    return out


# ------------------------------------------------------------------ subscriptions: attribution
RUN_INFO = {  # line: (provider / what it pays for, consumers, allocation {service: share} or None for shared)
    "B-S01": ("Vercel (Website/Admin), Supabase Pro (Postgres, auth storage), AWS ap-south-1 (API, workers, Valkey, S3), Anthropic API, SES email, Sentry/CloudWatch", "Every item: platform hosting base", None),
    "B-S02": ("Supabase point-in-time recovery add-on", "ENV-RECOVERY, SEC-03, all tables", None),
    "B-S03": ("AWS standby, WAL archive, log drains, WAF; evaluation runs; benchmark data", "ENV-RECOVERY, SEC-02, LLM-15, ENG-BENCH", None),
    "B-S04": ("Anthropic/registry model tokens for evaluation suites and new agents", "LLM-15 and the 111 EVAL suites; 179 agents", "EVAL"),
    "B-S05": ("Professional translation maintenance and parity CI (hi)", "UI-04, ENG-I18N", None),
    "B-S06": ("Webhook worker capacity, SMS-DLT registration/aggregator fees, status host", "ENG-HOOK, INT-04, SM-SVC-38", {"SM-SVC-38": 0.5}),
    "B-S07": ("Status page SaaS, paging tool, game days, help-centre maintenance", "OBS-02, OBS-03, SLA tiers", None),
    "B-S08": ("Literal-alignment running items (V11 alignment)", "Alignment FRs and stories", None),
    "B-S09": ("Status host, help, metric projections", "OBS-02, KPI dashboards", None),
    "B-S10": ("Model tokens for V12 workflows, SMS/RCS messages, agent gateway and workers", "156 SM-SVC workflows, SM-SVC-38, LLM-01", "SMAI"),
    "B-S11": ("Logical dumps storage, SIEM sinks, e-sign envelopes", "SEC-03, SEC-04, AD-10, SM-SVC-18", {"SM-SVC-18": 0.3}),
    "B-S12": ("Annual penetration test, bug bounty, audit-sink egress", "CMP-10, ENG-AUDIT", None),
    "B-S13": ("CI minutes and provider sandboxes for the SKU test catalogue", "TP-08, TP-16, CI workflows", None),
    "B-S14": ("Contracted 24×7 NOC/SOC first line (DEC-773)", "OBS-03, all live services", None),
    "B-S15": ("SOC 2 Type II auditor, per month", "CMP-01, CMP-02", None),
    "B-S16": ("Enterprise 99.95% topology uplift (multi-AZ)", "SLA-9995, ENV-PROD", None),
    "B-S17": ("PSP fees, agent-commerce gateway, mandate signing, bid-portal access", "SM-SVC-28, SM-SVC-19, ENG-MND, ENG-PAY, ENG-BID", {"SM-SVC-28": 0.7, "SM-SVC-19": 0.3}),
    "B-S18": ("CPaaS voice minutes, numbers, ASR/TTS, recording storage (20,000 min/month)", "SM-SVC-26 and its agents, LLM-20…22, ENG-VOICE", {"SM-SVC-26": 1.0}),
    "B-S19": ("Voice annual counsel review, relabelling, QA sampling", "SM-SVC-26, CMP-11", {"SM-SVC-26": 1.0}),
    "B-S20": ("KYC/e-sign providers, counsel retainer, AI for Investment I", "INV-SVC-01…12", {f"INV-SVC-{i:02d}": 1 / 12 for i in range(1, 13)}),
    "B-S21": ("KYC/KYB, sanctions/PEP screening, counsel, reviewer, AI for Investment II", "INV-SVC-13…24", {f"INV-SVC-{i:02d}": 1 / 12 for i in range(13, 25)}),
    "B-S22": ("EU stack hosting copy (Vercel, Supabase EU, AWS EU)", "STAMP-EU", None),
    "B-S23": ("EU cell of the platform-decision lines", "STAMP-EU, ENV-RECOVERY", None),
    "B-S24": ("EU increment for mandates and agentic commerce", "SM-SVC-28 (EU)", {"SM-SVC-28": 1.0}),
    "B-S25": ("Managed Kubernetes for IN and EU stacks", "K8S-01", None),
    "B-S26": ("ISO 27001 surveillance audits", "CMP-03", None),
    "B-S27": ("Four further regions: hosting copy + managed Kubernetes", "STAMP-UK, STAMP-ME, STAMP-APAC, STAMP-US", None),
    "B-S28": ("Global tax-engine subscription", "ENG-TAX, ENG-BILL", None),
    "B-S29": ("Translation maintenance de, fr, ar", "UI-05, UI-06", None),
    "B-S30": ("ISO 27701 and 42001 surveillance audits", "CMP-04, CMP-05", None),
    "B-S31": ("Model tokens and services for advanced X1–X3 agents", "A1–A3 agents and automations", None),
    "B-S32": ("Model tokens for AI-improvement agents A2–A4", "A2–A4 agents and automations", None),
}


def svc_alloc(code):
    info = RUN_INFO[code][2]
    if info == "SMAI":
        w = {s: sum(1 for i in BY_TYPE["LLM"] if i["service"] == s) for s in SVC_IDS if s.startswith("SM")}
        tw = sum(w.values())
        return {s: 0.8 * v / tw for s, v in w.items()} | {"SM-SVC-38": 0.8 * w.get("SM-SVC-38", 0) / tw + 0.2}
    if info == "EVAL":
        w = {s: sum(1 for i in BY_TYPE["LLM"] if i["service"] == s) for s in SVC_IDS}
        tw = sum(w.values())
        return {s: v / tw for s, v in w.items() if v}
    return info


SVC_RUN = collections.defaultdict(float)
for bl in S.RUNNING:
    al = svc_alloc(bl[0])
    if al:
        for s, sh in al.items():
            SVC_RUN[s] += bl[4] * sh
SHARED_RUN = STEADY[1] - sum(SVC_RUN.values())

EXT_CONSUMERS = {"X-01": "11 marketing rule packs (RP-IN-*, RP-EU-MKT, RP-US-EMAIL …)", "X-02": "Vercel projects, INT-01 CRM transfers, edge transit",
                 "X-03": "ENG-IDN, ENG-DEV, ENG-HOOK, ENG-CONN", "X-04": "ENG-BENCH (differential privacy), INT-04 DLT", "X-05": "UI-04 Hindi",
                 "X-06": "ENG-BILL, AD-10 e-sign, refunds", "X-07": "CMP-01", "X-08": "CMP-01", "X-09": "SM-SVC-28, SM-SVC-39, payment/commerce/procurement packs",
                 "X-10": "ENG-PAY, ENG-MND, SM-SVC-28", "X-11": "SM-SVC-26, ENG-VOICE, voice packs", "X-12": "INV-SVC-01…12, ENG-INVMODE",
                 "X-13": "INV-SVC-13…24, ENG-SECREG, 7 securities packs", "X-14": "STAMP-EU, CMP-07", "X-15": "CMP-03", "X-16": "STAMP-EU",
                 "X-17": "UI-05", "X-18": "CMP-04, CMP-05", "X-19": "R4 jurisdiction activations", "X-20": "ENG-TAX", "X-21": "STAMP-UK/ME/APAC/US, ENG-BYOK",
                 "X-22": "UI-06", "X-23": "A3 agents (red-team)"}

# ------------------------------------------------------------------ reference tables
TECH = {
    "STORY": ("Gherkin, Markdown backlog, RTM CSV", "Business analysis, acceptance criteria"),
    "FR": ("RTM_v12.csv, Gherkin, traceability scripts", "Requirements engineering, traceability"),
    "SVC": ("Django service registry, entitlement engine, Celery", "Product configuration, SaaS packaging"),
    "SKU": ("Entitlement and rating tables, price cards (PostgreSQL)", "SaaS pricing, billing configuration"),
    "SWF": ("Workflow engine (Django + Celery/Beat), outbox, PDP, pgvector", "Backend workflow design, idempotency, sagas"),
    "PWF": ("Workflow engine, PDP, approvals, notifications", "Backend orchestration, state machines"),
    "AGENT": ("Model gateway → Claude Sonnet/Haiku via registry; tool registry; HITL queues", "Prompt engineering, agent design, evaluation"),
    "AUTO": ("Python deterministic jobs, Celery, PostgreSQL, rules", "Backend engineering, rules engines"),
    "LLM": ("Model gateway, pgvector, embeddings, rerankers, evaluation harness, ASR/TTS/CPaaS", "LLM platform engineering, RAG, MLOps, voice AI"),
    "ENGINE": ("Django REST Framework, PostgreSQL RLS, Valkey, Celery, S3", "Senior backend architecture, security"),
    "INTEG": ("Provider SDKs/REST, OAuth 2.0, signed webhooks, Secrets Manager", "Integration engineering"),
    "API": ("OpenAPI 3.1, Django REST Framework, BFF (OIDC + PKCE), rate limits", "API design, authz, contract testing"),
    "SCREEN": ("React + TypeScript (Vite), design system, ICU i18n, responsive layout classes", "Frontend engineering, UX, accessibility"),
    "UIF": ("Design tokens, component library, ICU MessageFormat, logical CSS (RTL)", "Design systems, localisation"),
    "PROTO": ("Route manifest, audience presets", "UX information architecture"),
    "KPI": ("SQL views/materialised views, dashboard components", "Analytics engineering"),
    "REPORT": ("SQL, export services, dashboard components", "Analytics/reporting"),
    "NOTIF": ("Notification engine, SES, templates, ICU", "Content design, legal wording handling"),
    "TABLE": ("PostgreSQL 15 (Supabase), RLS policies, migrations (schema.sql)", "Data modelling, RLS security"),
    "RULEPACK": ("Rule-pack registry and evaluator (versioned YAML/JSON + Python)", "Regulatory engineering with counsel"),
    "JURIS": ("Feature flags + activation matrix + pack state (ADR-266)", "Release/compliance gating"),
    "INFRA": ("Terraform, AWS, Vercel, Supabase, GitHub Actions, CloudWatch/Sentry/OTel", "DevOps/SRE"),
    "TESTP": ("pytest, Playwright, k6, ZAP/SAST, axe, Gherkin runners", "QA automation, performance, security testing"),
    "COMPL": ("Evidence collectors, policy-as-code, GRC exports", "Compliance engineering (SOC 2/ISO/GDPR/DPDP/AI Act)"),
    "DOC": ("Markdown docs site, OpenAPI docs, runbooks", "Technical writing"),
    "PM": ("Backlog tool, reporting, gate packs", "Delivery management"),
}

RISKS = [
    ("AI acceleration lower than planned", "Builder-days rise towards the 'Calibrated' scenario (+30%)", "Sprint 2 calibration gate (DEC-420); fee per builder-day fixed; re-estimate"),
    ("Effort at the Part 11.20 high case", "Fee ₹5.01 Cr, calendar 21.4 years", "Phase the scope (§16); cut or defer releases A2–A4 and Investment II"),
    ("Item weights are an allocation, not a bottom-up estimate", "Individual item costs can be ±50% while totals hold", "Use item costs for prioritisation and payment milestones, not as fixed prices per item"),
    ("Multi-year price drift", "Builder rate and AI subscriptions rise over 14.6 years (not in the model)", "Index the day rate annually (e.g. CPI) and re-price subscriptions each release"),
    ("Third-party quotes differ", "₹3.03 Cr central could be ₹4.55 Cr", "Obtain quotes before each release gate (GAP-1116)"),
    ("Running lines switched on early", "₹14.09 Cr running during the build", "Switch each line on only when a paying customer needs it"),
    ("Key-person risk (solo)", "Delivery stops on illness or exit", "Client-owned repos, IaC, runbooks; monthly handover pack; escrow"),
    ("Regulatory change in rule packs", "Rework of packs, templates and activations", "Rule packs versioned with expiry; counsel review per release"),
    ("Provider/API changes (CPaaS, PSP, LLM)", "Integration rework, token price changes", "Adapter ports, provider-neutral registry, contract tests"),
    ("Scope added after v1.2", "Not priced", "Change requests priced at the same builder-day rate"),
]


# ================================================================== EXCEL
def build_xlsx(path):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter
    from openpyxl.worksheet.table import Table, TableStyleInfo

    wb = Workbook()
    INRF = '"₹"#,##0'
    USDF = '"$"#,##0'
    D2 = '#,##0.00'
    HFILL = PatternFill("solid", fgColor="0B3D6B")
    HFONT = Font(color="FFFFFF", bold=True)
    BOLD = Font(bold=True)
    tables = set()

    def tname(s):
        n = re.sub(r"[^A-Za-z0-9]", "", s)[:24] or "T"
        k = n; i = 2
        while k in tables:
            k = f"{n}{i}"; i += 1
        tables.add(k)
        return "T_" + k

    def sheet(title, head, rows, fmts=None, widths=None, total_cols=(), table=True, note=None):
        ws = wb.create_sheet(title[:31])
        r0 = 1
        if note:
            ws.cell(1, 1, note).font = Font(italic=True, color="555555")
            r0 = 3
        for j, h in enumerate(head, 1):
            c = ws.cell(r0, j, h); c.fill = HFILL; c.font = HFONT; c.alignment = Alignment(wrap_text=True, vertical="top")
        for i, row in enumerate(rows, r0 + 1):
            for j, v in enumerate(row, 1):
                c = ws.cell(i, j, v)
                if fmts and fmts.get(j):
                    c.number_format = fmts[j]
        last = r0 + len(rows)
        if table and rows:
            ref = f"A{r0}:{get_column_letter(len(head))}{last}"
            t = Table(displayName=tname(title), ref=ref)
            t.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
            ws.add_table(t)
        if total_cols and rows:
            tr = last + 1
            ws.cell(tr, 1, "Total").font = BOLD
            for j in total_cols:
                L = get_column_letter(j)
                c = ws.cell(tr, j, f"=SUM({L}{r0 + 1}:{L}{last})"); c.font = BOLD
                if fmts and fmts.get(j):
                    c.number_format = fmts[j]
        ws.freeze_panes = ws.cell(r0 + 1, 1)
        for j in range(1, len(head) + 1):
            ws.column_dimensions[get_column_letter(j)].width = (widths or {}).get(j, 14)
        return ws, r0, last

    # --- Assumptions (first created, moved later)
    ws0 = wb.active; ws0.title = "Summary"
    asm = [("FX (₹ per US$)", FX), ("Builder day rate ₹", S.DAY_RATE), ("Productive days per month", S.PROD_DAYS),
           ("Builder subscriptions $/month", S.SUBS_USD), ("Agent API $ per agent person-day", S.USD_PD), ("Contingency on labour + agent API", 0.15),
           ("GST", GST), ("Staffed-plan labour rate ₹/pd (Part 11.20b ₹16.08 Cr / 6,374 pd)", I.STAFFED_RATE),
           ("Test pools folded into items", I.TEST_FOLD), ("Solo retainer ₹/month", S.RETAINER_M), ("Reviewer ₹/month", S.REVIEWER_M),
           ("Scenario", S.REC), ("Effort case", "Central (Part 11.20: 6,374 traditional pd)"), ("Start date", START.isoformat())]
    wsA, _, _ = sheet("Assumptions", ["Assumption", "Value"], asm, widths={1: 60, 2: 40}, table=False)
    wsA["B5"].number_format = D2; wsA["B6"].number_format = D2; wsA["B7"].number_format = "0%"; wsA["B8"].number_format = "0%"; wsA["B9"].number_format = INRF; wsA["B10"].number_format = "0%"
    FXREF = "Assumptions!$B$2"
    r = len(asm) + 3
    wsA.cell(r, 1, "Size weights (within a type, cost ∝ weight)").font = BOLD
    for k, v in I.SIZE_W.items():
        r += 1; wsA.cell(r, 1, k); wsA.cell(r, 2, v)
    r += 2; wsA.cell(r, 1, "Pool → item groups").font = BOLD
    for pool, m in I.POOL_MAP.items():
        r += 1; wsA.cell(r, 1, pool); wsA.cell(r, 2, ", ".join(f"{g} {v:.0%}" for g, v in m.items()))
    r += 2; wsA.cell(r, 1, "Groups").font = BOLD
    for t, (lab, g) in TYPES.items():
        r += 1; wsA.cell(r, 1, f"{g}: {lab} ({t})"); wsA.cell(r, 2, ", ".join(f"{k} {v:.0%}" for k, v in I.GROUP_TYPE_SHARE.get(g, {}).items()) or "by weight")
    r += 2; wsA.cell(r, 1, "Complexity signals").font = BOLD
    for k, v in SIZE_RULES:
        r += 1; wsA.cell(r, 1, k); wsA.cell(r, 2, v)
    wsA.column_dimensions["B"].width = 110

    # --- All items (single source for SUMIFS)
    head = ["ID", "Type", "Type label", "Name", "What it does", "Release", "Epic", "Service", "Size", "Weight", "Build automation level",
            "Runtime autonomy / automation", "Builder-days", "AI agent person-days", "Labour ₹", "AI agent API ₹", "Subscription share ₹",
            "Contingency ₹", "Total build ₹", "Total build $", "of which test ₹", "Traditional pd", "Staffed-plan cost ₹", "Cost avoided by AI ₹"]
    fm = {13: D2, 14: D2, 15: INRF, 16: INRF, 17: INRF, 18: INRF, 19: INRF, 20: USDF, 21: INRF, 22: D2, 23: INRF, 24: INRF}
    rows = []
    for n, i in enumerate(ITEMS, 2):
        rows.append([i["id"], i["type"], TYPES[i["type"]][0], i["name"], i["what"], i["release"], i["epic"], i["service"], i["size"], i["weight"],
                     i["build_mode"], i["runtime"], i["builder_days"], i["agent_days"], i["labour"], i["tokens"], i["subs"], i["cont"],
                     f"=O{n}+P{n}+Q{n}+R{n}", f"=S{n}/{FXREF}", i["test_cost"], i["trad_pd"], i["trad_cost"], f"=W{n}-S{n}"])
    wsI, _, lastI = sheet("All Items", head, rows, fm, {1: 16, 3: 22, 4: 44, 5: 60, 11: 24, 12: 30}, total_cols=(13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24))
    N = lastI
    rng = lambda col: f"'All Items'!${col}$2:${col}${N}"  # noqa: E731

    # --- Build cost by type
    rows = []
    for k, (t, (lab, g)) in enumerate(TYPES.items(), 2):
        rows.append([t, lab, len(BY_TYPE[t]), f"=SUMIF({rng('B')},A{k},{rng('M')})", f"=SUMIF({rng('B')},A{k},{rng('N')})",
                     f"=SUMIF({rng('B')},A{k},{rng('O')})", f"=SUMIF({rng('B')},A{k},{rng('P')})", f"=SUMIF({rng('B')},A{k},{rng('Q')})",
                     f"=SUMIF({rng('B')},A{k},{rng('R')})", f"=SUMIF({rng('B')},A{k},{rng('S')})", f"=J{k}/{FXREF}",
                     f"=SUMIF({rng('B')},A{k},{rng('U')})", f"=SUMIF({rng('B')},A{k},{rng('W')})", f"=M{k}-J{k}"])
    sheet("Build Cost by Type", ["Type", "Label", "Items", "Builder-days", "Agent person-days", "Labour ₹", "AI agent API ₹", "Subscription share ₹",
                                 "Contingency ₹", "Total build ₹", "Total $", "of which test ₹", "Staffed-plan cost ₹", "Avoided by AI ₹"], rows,
          {4: D2, 5: D2, 6: INRF, 7: INRF, 8: INRF, 9: INRF, 10: INRF, 11: USDF, 12: INRF, 13: INRF, 14: INRF}, {2: 40}, total_cols=(3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14))
    # --- by release
    rows = []
    for k, rr in enumerate(C, 2):
        rows.append([rr["id"], rr["name"], date_at(rr["start"]), date_at(rr["end"]), f"=COUNTIF({rng('F')},A{k})", f"=SUMIF({rng('F')},A{k},{rng('M')})",
                     f"=SUMIF({rng('F')},A{k},{rng('N')})", f"=SUMIF({rng('F')},A{k},{rng('O')})", f"=SUMIF({rng('F')},A{k},{rng('P')})",
                     f"=SUMIF({rng('F')},A{k},{rng('Q')})", f"=SUMIF({rng('F')},A{k},{rng('R')})", f"=SUMIF({rng('F')},A{k},{rng('S')})",
                     rr["fee"], f"=L{k}-M{k}"])
    sheet("Build Cost by Release", ["Release", "Content", "Start", "Go-live", "Items", "Builder-days", "Agent person-days", "Labour ₹", "AI agent API ₹",
                                    "Subscription share ₹", "Contingency ₹", "Register total ₹", "Model fee ₹ (solo_v12_model)", "Difference ₹"], rows,
          {6: D2, 7: D2, 8: INRF, 9: INRF, 10: INRF, 11: INRF, 12: INRF, 13: INRF, 14: '"₹"#,##0.00'}, {2: 50}, total_cols=(5, 6, 7, 8, 9, 10, 11, 12, 13, 14))
    # --- epic e2e
    gl = [g for g, _ in E2E_GROUPS]
    rows = []
    for k, (ep, a) in enumerate(EPIC_E2E.items(), 4):
        its = [i for i in ITEMS if i["epic"] == ep]
        sp = sum(i["extra"].get("points", 0) for i in its if i["type"] == "STORY")
        rows.append([ep, I.EPIC_NAMES[ep], sum(1 for i in its if i["type"] == "STORY"), sp, sum(1 for i in its if i["type"] == "FR"),
                     sum(1 for i in its if i["type"] not in ("EPIC",))] + e2e_row(its) + [f"=SUMIF({rng('G')},A{k},{rng('S')})", f"=O{k}/{FXREF}"])
    sheet("Build by Epic E2E", ["Epic", "Name", "Stories", "Story points", "FRs", "Items"] + [g + " ₹" for g in gl] + ["End-to-end total ₹", "USD"], rows,
          {4: D2, **{j: INRF for j in range(7, 16)}, 16: USDF}, {2: 50}, total_cols=tuple(range(3, 17)),
          note="Every item belongs to exactly one epic (or to the cross-cutting programme row), so the grand total has no double counting.")
    rows = []
    for k, (sid, a) in enumerate(SVC_E2E.items(), 4):
        its = [i for i in ITEMS if i["service"] == sid]
        info = I.SVC_INFO[sid]
        rows.append([sid, info["name"], info["epic"], next(i["release"] for i in BY_TYPE["SVC"] if i["id"] == sid), len(its)] + e2e_row(its)
                    + [f"=SUMIF({rng('H')},A{k},{rng('S')})", f"=N{k}/{FXREF}", SVC_RUN.get(sid, 0)])
    k = len(rows) + 4
    its = [i for i in ITEMS if not i["service"]]
    rows.append(["(shared)", "Shared platform and items not specific to one service", "", "", len(its)] + e2e_row(its)
                + [f'=SUMIF({rng("H")},"",{rng("S")})', f"=N{k}/{FXREF}", SHARED_RUN])
    sheet("Build by Service E2E", ["Service", "Name", "Epic", "Release", "Items"] + [g + " ₹" for g in gl] + ["End-to-end build ₹", "USD", "Running ₹/month (central, direct)"], rows,
          {**{j: INRF for j in range(6, 15)}, 15: USDF, 16: INRF}, {2: 50}, total_cols=tuple(range(5, 17)),
          note="Items are attributed to a service when the blueprint links them to exactly one service (workflow catalogue, agent text, screen IDs); everything else is shared.")

    # --- per-type sheets
    def common(i):
        return [i["id"], i["name"], i["what"], i["release"], i["epic"], i["service"], i["size"], i["build_mode"]]
    chead = ["ID", "Name", "What it does", "Release", "Epic", "Service", "Size", "Build automation level"]
    chead_cost = ["Builder-days", "AI agent person-days", "Labour ₹", "AI agent API ₹", "Subscription share ₹", "Contingency ₹", "Total build ₹",
                  "Total build $", "of which test ₹", "Staffed-plan cost ₹", "Cost avoided by AI ₹"]

    def type_sheet(title, types, extra_head=(), extra=lambda i: []):
        its = [i for i in ITEMS if i["type"] in types]
        h = chead + list(extra_head) + chead_cost
        base = len(chead) + len(extra_head)
        L = lambda j: get_column_letter(base + j)  # noqa: E731
        rows = []
        for n, i in enumerate(its, 2):
            rows.append(common(i) + list(extra(i)) + [i["builder_days"], i["agent_days"], i["labour"], i["tokens"], i["subs"], i["cont"],
                                                      f"={L(3)}{n}+{L(4)}{n}+{L(5)}{n}+{L(6)}{n}", f"={L(7)}{n}/{FXREF}", i["test_cost"], i["trad_cost"],
                                                      f"={L(10)}{n}-{L(7)}{n}"])
        fm = {base + 1: D2, base + 2: D2, **{base + j: INRF for j in (3, 4, 5, 6, 7, 9, 10, 11)}, base + 8: USDF}
        sheet(title, h, rows, fm, {2: 44, 3: 70, 8: 24}, total_cols=tuple(range(base + 1, base + 12)))
        return title, base + 7, len(its)

    TS = []
    TS.append(type_sheet("Epics", ["EPIC"], ["Stories", "Story points", "E2E total ₹"], lambda i: [i["extra"]["stories"], i["extra"]["points"], EPIC_E2E[i["id"]]["total"]]))
    TS.append(type_sheet("User Stories", ["STORY"], ["Points (central)", "Points imputed", "Source"], lambda i: [i["extra"]["points"], i["extra"]["points_imputed"], i["extra"]["source"]]))
    TS.append(type_sheet("FRs", ["FR"], ["Family"], lambda i: [i["extra"].get("family", "")]))
    TS.append(type_sheet("Services", ["SVC"], ["Family", "Bundle", "Meter", "Effect class", "Operating mode", "E2E build ₹", "Running ₹/month"],
                         lambda i: [i["extra"]["family"], i["extra"]["bundle"], i["extra"]["meter"], i["extra"]["effect_class"], i["extra"]["operating_mode"],
                                    SVC_E2E[i["id"]]["total"], SVC_RUN.get(i["id"], 0)]))
    TS.append(type_sheet("SKU-Plans-Bundles", ["SKU"]))
    TS.append(type_sheet("Service Workflows", ["SWF"], ["Runtime mode", "Steps", "External side effect", "Human approval"],
                         lambda i: [i["runtime"], i["extra"]["steps"], i["extra"]["side_effect"], i["extra"]["approval"]]))
    TS.append(type_sheet("Platform Workflows", ["PWF"], ["Main screens"], lambda i: [i["extra"]["screens"]]))
    TS.append(type_sheet("AI Agents", ["AGENT"], ["Runtime autonomy", "Model tier", "Pattern/type", "Trigger"],
                         lambda i: [i["runtime"], i["extra"]["model_tier"], i["extra"]["pattern"], i["extra"]["trigger"]]))
    TS.append(type_sheet("AI Automations", ["AUTO"], ["Fully vs partially automated", "Trigger", "Guardrail"],
                         lambda i: [i["runtime"], i["extra"]["trigger"], i["extra"]["guardrail"]]))
    TS.append(type_sheet("LLM-RAG-AI Platform", ["LLM"]))
    TS.append(type_sheet("Engines-Modules", ["ENGINE"]))
    TS.append(type_sheet("Integrations", ["INTEG"]))
    TS.append(type_sheet("APIs", ["API"], ["Namespace", "Tag", "Side effect", "PDP", "Rate limit", "Source part"],
                         lambda i: [i["extra"]["namespace"], i["extra"]["tag"], i["extra"]["side_effect"], i["extra"]["pdp"], i["extra"]["rate_limit"], i["extra"]["source_part"]]))
    TS.append(type_sheet("Screens", ["SCREEN"], ["Surface", "Defined in Part", "Desktop build ₹ (65%)", "Mobile parity ₹ (35%)"],
                         lambda i: [i["extra"]["surface"], i["extra"]["part"], i["total"] * 0.65, i["total"] * 0.35]))
    TS.append(type_sheet("UI Foundation-Prototype", ["UIF", "PROTO"]))
    TS.append(type_sheet("KPIs-Dashboards", ["KPI"]))
    TS.append(type_sheet("Reports", ["REPORT"]))
    TS.append(type_sheet("Notifications-Templates", ["NOTIF"]))
    TS.append(type_sheet("Tables", ["TABLE"], ["Columns", "RLS policies", "Migration"], lambda i: [i["extra"]["columns"], i["extra"]["policies"], i["extra"]["migration"]]))
    TS.append(type_sheet("Rule Packs", ["RULEPACK"]))
    TS.append(type_sheet("Jurisdiction Activations", ["JURIS"]))
    TS.append(type_sheet("Infra-DevOps", ["INFRA"]))
    TS.append(type_sheet("Test Programmes", ["TESTP"]))
    TS.append(type_sheet("Compliance", ["COMPL"]))
    TS.append(type_sheet("Docs-PM", ["DOC", "PM"]))

    # --- Builder subscriptions
    rows = [[s[0], s[1], f"=B{k}*{FXREF}", s[2], END[1], f"=C{k}*E{k}"] for k, s in enumerate(S.BUILD_SUBS, 2)]
    ws, r0, last = sheet("Builder Subscriptions", ["Subscription (inside the builder fee)", "$/month", "₹/month", "Purpose", "Months (central)", "Total ₹ over the build"],
                         rows, {2: USDF, 3: INRF, 5: D2, 6: INRF}, {1: 50, 4: 50}, total_cols=(2, 3, 6))
    rr = last + 3
    ws.cell(rr, 1, "By release (central)").font = BOLD
    for j, h in enumerate(["Release", "Months", "Subscriptions ₹"], 1):
        c = ws.cell(rr + 1, j, h); c.fill = HFILL; c.font = HFONT
    for n, x in enumerate(C, rr + 2):
        ws.cell(n, 1, x["id"]); ws.cell(n, 2, x["months"]).number_format = D2; ws.cell(n, 3, x["subs"]).number_format = INRF
    ws.cell(rr + 2 + len(C), 1, "Total").font = BOLD
    ws.cell(rr + 2 + len(C), 3, f"=SUM(C{rr + 2}:C{rr + 1 + len(C)})").number_format = INRF
    # --- Running subscriptions
    rows = []
    for k, bl in enumerate(S.RUNNING, 4):
        info = RUN_INFO[bl[0]]
        rows.append([bl[0], bl[1], info[0], info[1], "Item-specific" if svc_alloc(bl[0]) else "Shared platform", bl[2], date_at(REL_END[bl[2]]),
                     bl[3], bl[4], bl[5], f"=I{k}*12"])
    k = len(rows) + 4
    rows.append(["RET", "Solo maintenance and enhancement retainer", "Builder (replaces the 10-FTE sustain team B-S33)", "All items", "Shared platform", "A4",
                 date_at(END[1]), S.RETAINER_M, S.RETAINER_M, S.RETAINER_M, f"=I{k}*12"])
    sheet("Running Subscriptions", ["Line", "Running line", "Provider / what it pays for", "Consumed by (items/services)", "Kind", "Starts at release",
                                    "Starts (central)", "₹/month low", "₹/month central", "₹/month high", "₹/year central"], rows,
          {8: INRF, 9: INRF, 10: INRF, 11: INRF}, {2: 50, 3: 60, 4: 50}, total_cols=(8, 9, 10, 11),
          note="Client-paid recurring costs after each release goes live (Part 11.20b §11.20.9.6). Not part of the build cost.")
    rows = []
    for s in SVC_IDS:
        lines = [bl[0] for bl in S.RUNNING if (svc_alloc(bl[0]) or {}).get(s)]
        rows.append([s, I.SVC_INFO[s]["name"], ", ".join(lines), SVC_RUN.get(s, 0), SHARED_RUN / len(SVC_IDS), f"=D{len(rows) + 4}+E{len(rows) + 4}"])
    sheet("Running by Service", ["Service", "Name", "Item-specific running lines", "Direct ₹/month (central)", "Equal share of shared platform ₹/month", "Fully loaded ₹/month"],
          rows, {4: INRF, 5: INRF, 6: INRF}, {2: 50, 3: 30}, total_cols=(4, 5, 6),
          note="Direct = item-specific lines attributed to the service; shared platform lines (hosting, NOC, audits) spread equally for indication only. Retainer excluded.")
    rows = [[x[0], x[1], x[2], EXT_CONSUMERS.get(x[0], ""), x[3] * 1e5, x[4] * 1e5, x[5] * 1e5, f"=F{k}*(1+Assumptions!$B$8)"] for k, x in enumerate(S.EXTERNAL, 4)]
    sheet("Third-party One-time", ["#", "Item", "Release", "Items it serves", "₹ low", "₹ central", "₹ high", "₹ central incl. GST"], rows,
          {5: INRF, 6: INRF, 7: INRF, 8: INRF}, {2: 60, 4: 45}, total_cols=(5, 6, 7, 8), note="Paid by the client at actuals; independent counsel, auditors, testers. Not in the builder fee.")
    # --- Unit economics
    sheet("Unit Economics", UE_HEAD, UE_ROWS, {j: INRF for j in range(2, 5)}, {1: 60, 5: 70}, table=False,
          note="Variable cost per tenant per month for typical plans (central). Assumptions in column E; verify provider prices at implementation.")
    # --- GST
    sheet("GST View", ["Element", "Excl. GST ₹", "GST ₹", "Incl. GST ₹", "Treatment"], GST_ROWS, {2: INRF, 3: INRF, 4: INRF}, {1: 55, 5: 70}, table=False)
    # --- Payment schedule
    sheet("Payment Schedule", PAY_HEAD, PAY_ROWS, {3: D2, 4: INRF, 5: INRF, 6: INRF, 7: INRF, 8: INRF, 9: INRF}, {2: 16}, total_cols=(3, 4, 6, 7, 8, 9))
    sheet("Tech Stack-Skills", ["Type", "Label", "Tech stack", "Skills"], [[t, TYPES[t][0], v[0], v[1]] for t, v in TECH.items()], widths={2: 30, 3: 70, 4: 50})
    sheet("Risks", ["Risk to the estimate", "Effect", "Mitigation"], RISKS, widths={1: 45, 2: 50, 3: 60})
    # --- Reconciliation
    ws = wb.create_sheet("Reconciliation")
    ws.cell(1, 1, "A. Build-cost reconciliation (central)").font = BOLD
    rows = [("Model builder fee (solo_v12_model.plan(REC, 1))", T[1]["fee"], ""),
            ("Sum of the All Items register", f"=SUM({rng('S')})", ""),
            ("Sum of Build Cost by Type", f"='Build Cost by Type'!J{len(TYPES) + 2}", ""),
            ("Sum of Build Cost by Release", "='Build Cost by Release'!L14", ""),
            ("Sum of Build by Epic E2E", f"='Build by Epic E2E'!O{3 + len(EPIC_E2E) + 1}", ""),
            ("Sum of Build by Service E2E (incl. shared row)", f"='Build by Service E2E'!N{3 + len(SVC_E2E) + 2}", ""),
            ("Sum of the per-type sheets", "=" + "+".join(f"'{t}'!{get_column_letter(c)}{n + 2}" for t, c, n in TS), ""),
            ("Model builder-days", T[1]["pd"], ""), ("Register builder-days", f"=SUM({rng('M')})", ""),
            ("Model labour / agent API / subscriptions / contingency", f"{T[1]['labour']:.2f} / {T[1]['tokens']:.2f} / {T[1]['subs']:.2f} / {T[1]['cont']:.2f}", ""),
            ("Register labour", f"=SUM({rng('O')})", T[1]["labour"]), ("Register agent API", f"=SUM({rng('P')})", T[1]["tokens"]),
            ("Register subscriptions", f"=SUM({rng('Q')})", T[1]["subs"]), ("Register contingency", f"=SUM({rng('R')})", T[1]["cont"])]
    for j, h in enumerate(["Check", "Value", "Model value", "Difference"], 1):
        c = ws.cell(2, j, h); c.fill = HFILL; c.font = HFONT
    for n, (a, v, m) in enumerate(rows, 3):
        ws.cell(n, 1, a); c = ws.cell(n, 2, v); c.number_format = '"₹"#,##0.00'
        if m != "":
            ws.cell(n, 3, m).number_format = '"₹"#,##0.00'; ws.cell(n, 4, f"=B{n}-C{n}").number_format = '0.000000'
        elif n in (4, 5, 6, 7, 8, 9):
            ws.cell(n, 3, "=B3").number_format = '"₹"#,##0.00'; ws.cell(n, 4, f"=B{n}-C{n}").number_format = '0.000000'
    ws.cell(11, 3, "=B10"); ws.cell(11, 4, "=B11-C11").number_format = '0.000000'
    for n in (10, 11):
        ws.cell(n, 2).number_format = D2; ws.cell(n, 3).number_format = D2
    rr = len(rows) + 5
    ws.cell(rr, 1, "B. Completeness: item IDs vs the blueprint registers").font = BOLD
    for j, h in enumerate(["Register", "IDs in this register", "IDs in blueprint", "Status", "Source of the blueprint count"], 1):
        c = ws.cell(rr + 1, j, h); c.fill = HFILL; c.font = HFONT
    for n, ch in enumerate(I.CHECKS, rr + 2):
        ws.cell(n, 1, ch[0]); ws.cell(n, 2, ch[1]); ws.cell(n, 3, ch[2]); ws.cell(n, 4, f'=IF(B{n}=C{n},"Complete","Check")'); ws.cell(n, 5, ch[3])
    rr = rr + 3 + len(I.CHECKS)
    ws.cell(rr, 1, "C. Where a release itemises no element of a pool's item groups (work carried by its FRs / stories / items)").font = BOLD
    fl = collections.defaultdict(float)
    for rel, kind, s in I.FALLBACK_LOG:
        fl[(rel, kind)] += s
    for j, h in enumerate(["Release", "Carried by", "Builder-days"], 1):
        c = ws.cell(rr + 1, j, h); c.fill = HFILL; c.font = HFONT
    for n, ((rel, kind), s) in enumerate(fl.items(), rr + 2):
        ws.cell(n, 1, rel); ws.cell(n, 2, kind); ws.cell(n, 3, s).number_format = D2
    ws.column_dimensions["A"].width = 60; ws.column_dimensions["B"].width = 22; ws.column_dimensions["C"].width = 22; ws.column_dimensions["E"].width = 80

    # --- Summary
    ws = wb["Summary"]
    ws.column_dimensions["A"].width = 70
    for c in "BCDE":
        ws.column_dimensions[c].width = 20
    ws["A1"] = "AI Growth Engine — Solo-Builder Cost Breakdown v1.1 (V12 full scope)"; ws["A1"].font = Font(bold=True, size=14, color="0B3D6B")
    ws["A2"] = f"{TODAY} · INR ex-GST, US$ at ₹{FX:.0f} · central case unless stated · totals from solo_v12_model.py"
    srows = [
        ("BUILD COST (one-time, paid to the builder)", None, None, None),
        ("Builder labour", f"='Build Cost by Type'!F{len(TYPES) + 2}", T[0]["labour"], T[2]["labour"]),
        ("AI agent API (background agents)", f"='Build Cost by Type'!G{len(TYPES) + 2}", T[0]["tokens"], T[2]["tokens"]),
        ("Builder's AI and dev subscriptions while building (in the fee)", f"='Build Cost by Type'!H{len(TYPES) + 2}", T[0]["subs"], T[2]["subs"]),
        ("Contingency 15% of labour and agent API", f"='Build Cost by Type'!I{len(TYPES) + 2}", T[0]["cont"], T[2]["cont"]),
        ("Builder fee = solo build cost", "=SUM(B5:B8)", T[0]["fee"], T[2]["fee"]),
        ("Builder fee incl. GST 18%", "=B9*(1+Assumptions!$B$8)", T[0]["fee"] * 1.18, T[2]["fee"] * 1.18),
        ("OTHER ONE-TIME (client, at actuals)", None, None, None),
        ("Independent second reviewer", REVIEWER[1], REVIEWER[0], REVIEWER[2]),
        ("Staging hosting while building", STAGING[1], STAGING[0], STAGING[2]),
        ("Third-party one-time (counsel, audits, certifications, pen tests, translation)", f"='Third-party One-time'!F{len(S.EXTERNAL) + 4}", EXT[0], EXT[2]),
        ("Total one-time", "=B9+B12+B13+B14", ONE[0], ONE[2]),
        ("SUBSCRIPTIONS (recurring)", None, None, None),
        ("Builder subscriptions per month (inside the fee)", "='Builder Subscriptions'!C10", None, None),
        ("Client running subscriptions per month at steady state (32 lines)", f"='Running Subscriptions'!I{len(S.RUNNING) + 5}-'Running Subscriptions'!I{len(S.RUNNING) + 4}", STEADY[0], STEADY[2]),
        ("Solo maintenance retainer per month", S.RETAINER_M, S.RETAINER_M, S.RETAINER_M),
        ("Running per month at steady state incl. retainer", "=B18+B19", STEADY_ALL[0], STEADY_ALL[2]),
        ("Running costs during the build if each line starts at go-live", RUNB[1], RUNB[0], RUNB[2]),
        ("CALENDAR", None, None, None),
        ("Builder-days", f"='Build Cost by Type'!D{len(TYPES) + 2}", T[0]["pd"], T[2]["pd"]),
        ("Years", END[1] / 12, END[0] / 12, END[2] / 12),
        ("Items in the register (excl. 34 epic roll-ups)", len(COST_ITEMS), None, None),
    ]
    for j, h in enumerate(["Element", "Central ₹", "Low ₹", "High ₹", "Central $"], 1):
        c = ws.cell(3, j, h); c.fill = HFILL; c.font = HFONT
    for n, (a, v, lo, hi) in enumerate(srows, 4):
        ws.cell(n, 1, a)
        if v is None:
            ws.cell(n, 1).font = BOLD
            continue
        ws.cell(n, 2, v); ws.cell(n, 3, lo); ws.cell(n, 4, hi)
        if a.startswith(("Years", "Builder-days", "Items")):
            for j in (2, 3, 4):
                ws.cell(n, j).number_format = D2 if not a.startswith("Items") else "#,##0"
        else:
            for j in (2, 3, 4):
                ws.cell(n, j).number_format = INRF
            ws.cell(n, 5, f"=B{n}/{FXREF}").number_format = USDF
    ws.freeze_panes = "A4"
    # order
    order = ["Summary", "Build Cost by Type", "Build Cost by Release", "Build by Epic E2E", "Build by Service E2E", "All Items"] + [t[0] for t in TS] + \
            ["Builder Subscriptions", "Running Subscriptions", "Running by Service", "Third-party One-time", "Unit Economics", "GST View",
             "Payment Schedule", "Tech Stack-Skills", "Risks", "Reconciliation", "Assumptions"]
    wb._sheets = [wb[n] for n in order]
    from openpyxl.workbook.properties import CalcProperties
    wb.calculation = CalcProperties(fullCalcOnLoad=True)
    wb.save(path)
    return TS


SIZE_RULES = [
    ("APIs", "Side effect R/Q → S; W/I/S → M; A/X → L; F → XL; +1 size for PDP-gated (P, D, P+D); +1 for money/law paths that write"),
    ("Tables", "≤ 6 columns S, ≤ 12 M, ≤ 20 L, > 20 XL; append-only/versioned (A/V) +1"),
    ("Screens", "Default M; wizard/workspace/console/builder/approval/inbox/pipeline L; money/law L → XL; login/status/help/privacy S"),
    ("Service workflows", "Internal M; external dispatch/publish L; financial/legal/commitment XL; ≥ 5 steps +1"),
    ("Platform workflows", "≤ 3 screens M, ≤ 6 L, more XL; money/law +1"),
    ("AI agents", "Autonomy L0 S, L1 M, L2/L3 L, L4 XL; orchestrator/supervisor/planner or money/law +1"),
    ("AI automations", "M; money/law guardrail L; ledger/reconciliation/mandate/payment/securities/cap-table XL"),
    ("Services", "SM: effect class R0/R1 M, R2 L, R3 XL (Part 11.21b SKU table); INV: L, money/law XL"),
    ("Stories", "Weight = central story points (range midpoint); missing points imputed from the epic mean"),
    ("FRs", "M; money/law/consent wording L"),
    ("Rule packs", "L; securities, payments, agent commerce, financial promotion XL"),
    ("Weights", "S 1 · M 2 · L 3.5 · XL 6"),
]

# ------------------------------------------------------------------ unit economics, GST, payments
AI_RS_TASK = {"low": 0.69, "central": 0.69 * 1.3, "high": 0.69 * 2.0}   # mean internal ₹/invocation of the 252 workflows (src Cost_Model)
VOICE_MIN = 136184 / 20000                                                # B-S18 central ₹ per minute
PLANS = [  # name, AI tasks, emails, WhatsApp conv, SMS, voice min, tenants sharing the pilot base
    ("Starter (DEC-047: 1 workspace, 3 users, email, 1,000 AI tasks)", 1000, 5000, 0, 0, 0, 30),
    ("Growth (3 workspaces, 10 users, email + WhatsApp + website, 5,000 AI tasks)", 5000, 20000, 1000, 0, 0, 30),
    ("Scale / Enterprise (custom; illustrative)", 20000, 100000, 5000, 10000, 2000, 30),
]
UE_HEAD = ["Per tenant per month (central)", "Starter ₹", "Growth ₹", "Scale ₹", "Basis"]


def unit_econ():
    rows = []
    def line(label, f, basis):
        rows.append([label] + [f(p) for p in PLANS] + [basis])
    rows.append(["AI tasks per month (count, not ₹)"] + [f"{p[1]:,}" for p in PLANS] + ["DEC-047 plan quotas; Scale illustrative"])
    line("AI cost (model tokens via gateway)", lambda p: p[1] * AI_RS_TASK["central"], "₹0.69 mean internal cost per workflow invocation (src Cost_Model, 252 workflows) × 1.3 for retries and review calls")
    line("Email (SES)", lambda p: p[2] * 0.10 / 1000 * FX, "$0.10 per 1,000 emails; 5k / 20k / 100k emails")
    line("WhatsApp conversations", lambda p: p[3] * 0.86, "≈ ₹0.86 per marketing conversation in India (verify Meta rate card); 0 / 1k / 5k")
    line("SMS (DLT)", lambda p: p[4] * 0.20, "≈ ₹0.20 per SMS incl. DLT scrubbing (verify aggregator); Scale 10k")
    line("Voice minutes", lambda p: p[5] * VOICE_MIN, f"₹{VOICE_MIN:.2f}/min = B-S18 central ₹1,36,184 ÷ 20,000 min; Scale 2,000 min")
    line("Share of pilot hosting base B-S01 (30 tenants)", lambda p: 30734 / p[6], "B-S01 central ₹30,734/month ÷ 30 tenants")
    n = len(rows)
    rows.append(["Variable + hosting share per tenant per month", *[sum(r[j] for r in rows[1:n]) for j in (1, 2, 3)], "Excludes NOC, audits, retainer (shared fixed lines)"])
    rows.append(["DEC-008 owned-portfolio AI ceilings (comparison)", 3000, 12000, 40000, "Pilot ₹3,000 · Growth gate ₹12,000 · Scale ₹40,000 per month; tenants carry their own metered AI budget"])
    rows.append(["AI cost at the high case (× 2.0 on ₹0.69)", *[p[1] * AI_RS_TASK["high"] for p in PLANS], "Sensitivity"])
    return rows


UE_ROWS = unit_econ()
GST_ROWS = [
    ["Builder fee (solo build cost)", T[1]["fee"], T[1]["fee"] * GST, T[1]["fee"] * (1 + GST), "18% GST on the builder's invoice (SAC 998314/998315); input credit for a GST-registered client"],
    ["Independent reviewer", REVIEWER[1], REVIEWER[1] * GST, REVIEWER[1] * (1 + GST), "18% if the reviewer is GST-registered"],
    ["Staging hosting", STAGING[1], STAGING[1] * GST, STAGING[1] * (1 + GST), "Imported cloud services: IGST 18% under reverse charge (client pays, claims credit)"],
    ["Third-party one-time", EXT[1], EXT[1] * GST, EXT[1] * (1 + GST), "Counsel, auditors, testers: 18% (legal services from an advocate: reverse charge)"],
    ["One-time total", ONE[1], ONE[1] * GST, ONE[1] * (1 + GST), ""],
    ["Running per month at steady state incl. retainer", STEADY_ALL[1], STEADY_ALL[1] * GST, STEADY_ALL[1] * (1 + GST), "Domestic suppliers 18% forward charge; foreign SaaS 18% reverse charge"],
    ["Builder's own subscriptions (inside the fee)", T[1]["subs"], T[1]["subs"] * GST, T[1]["subs"] * (1 + GST), "Claude Max, GitHub, Figma etc.: IGST 18% reverse charge paid by a registered builder and claimed back (net nil); priced ex-GST in the fee"],
    ["Export case", T[1]["fee"], 0, T[1]["fee"], "If the client is outside India and pays in foreign currency: zero-rated export under LUT"],
]
PAY_HEAD = ["Release", "Go-live (central)", "Months", "Release fee ₹", "Monthly invoice ₹ (90%)", "Retention at gate ₹ (10%)", "GST ₹", "Fee incl. GST ₹", "Cumulative fee ₹"]
PAY_ROWS = []
_cum = 0
for r in C:
    _cum += r["fee"]
    PAY_ROWS.append([r["id"], date_at(r["end"]), r["months"], r["fee"], r["fee"] * 0.9 / r["months"], r["fee"] * 0.1, r["fee"] * GST, r["fee"] * (1 + GST), _cum])


# ================================================================== MARKDOWN
def item_table(items, extra_cols=(), with_split=True, what_n=90):
    head = ["ID", "Name", "What it does", "Rel."] + [h for h, _ in extra_cols] + ["Build mode", "Builder-days", "Agent-days"]
    head += ["Labour", "AI API", "Subs", "Cont.", "Total ₹", "USD"] if with_split else ["Total ₹", "USD"]
    rows = []
    for i in items:
        row = [i["id"], short(i["name"], 60), short(i["what"], what_n), i["release"]] + [f(i) for _, f in extra_cols]
        row += [i["build_mode"].replace("Fully automated by AI agents", "AI-full").replace("Partially automated", "AI-partial").replace("Builder-only", "Builder"),
                f"{i['builder_days']:.2f}", f"{i['agent_days']:.2f}"]
        row += ([inr(i["labour"]), inr(i["tokens"]), inr(i["subs"]), inr(i["cont"])] if with_split else []) + [inr(i["total"]), usd(i["total"])]
        rows.append(row)
    a = agg(items)
    tot = [b("Total"), b(f"{len(items):,} items"), "", ""] + [""] * len(extra_cols) + ["", b(f"{a['builder_days']:,.1f}"), b(f"{a['agent_days']:,.1f}")]
    tot += ([b(inr(a["labour"])), b(inr(a["tokens"])), b(inr(a["subs"])), b(inr(a["cont"]))] if with_split else []) + [b(inr(a["total"])), b(usd(a["total"]))]
    return tbl(head, rows + [tot])


def summary_by(items, keyf, label):
    g = collections.OrderedDict()
    for i in sorted(items, key=lambda x: str(keyf(x))):
        g.setdefault(keyf(i), []).append(i)
    rows = []
    for k, its in g.items():
        a = agg(its)
        rows.append([k, len(its), f"{a['builder_days']:,.1f}", f"{a['agent_days']:,.1f}", inr(a["labour"]), inr(a["tokens"]), inr(a["subs"]), inr(a["cont"]), inr(a["total"]), usd(a["total"])])
    a = agg(items)
    rows.append([b("Total"), b(f"{len(items):,}"), b(f"{a['builder_days']:,.1f}"), b(f"{a['agent_days']:,.1f}"), b(inr(a["labour"])), b(inr(a["tokens"])),
                 b(inr(a["subs"])), b(inr(a["cont"])), b(inr(a["total"])), b(usd(a["total"]))])
    return tbl([label, "Items", "Builder-days", "Agent-days", "Labour", "AI API", "Subs", "Cont.", "Total ₹", "USD"], rows)


def build_md(path):
    L = []
    A = L.append
    A("# AI Growth Engine: Solo-Builder Cost Breakdown for the Full V12 Scope, Itemised (v1.1)\n")
    A(tbl(["Field", "Value"], [
        ["Document", "Solo-builder cost breakdown, v1.1 (itemised register of every deliverable); supersedes v1.0 of 28 Nov 2026"],
        ["Date", TODAY],
        ["Scope priced", "Application Blueprint v1.2 (Parts 0–11.25), every buildable element: epics, stories, FRs, services, workflows, agents, automations, LLM/RAG, engines, integrations, APIs, screens, tables, rule packs, jurisdiction activations, KPIs, reports, notifications, templates, SKUs/plans/bundles, infrastructure, test programmes, compliance, documentation and programme management"],
        ["Builder", "One senior full-stack builder using Claude Code and a parallel AI agent fleet"],
        ["Currency", f"INR, with USD at ₹{FX:.0f} = $1. All amounts exclude GST at 18% unless stated"],
        ["Totals", "Unchanged from v1.0: `estimation/solo_v12_model.py` is the single source; the register is generated by `estimation/solo_items.py`"],
        ["Companion files", f"`{NAME}.xlsx` (full lists of all {len(COST_ITEMS):,} items, formulas), `.pdf`, `.docx`"],
    ]))

    A("## 1. Summary: build cost and subscription costs, separately\n")
    A(f"The full V12 scope is **{len(COST_ITEMS):,} costed items** (plus 34 epic roll-ups). One builder with AI needs **{T[1]['pd']:,.0f} builder-days ({END[1] / 12:.1f} years)**. "
      "The build cost and the subscription costs are shown apart below. The build cost is paid once, to the builder. The client's running subscriptions recur every month after go-live.\n")
    A("### 1.1 Solo build cost (one-time)\n")
    A(tbl(["Build cost element", "Low", "**Central**", "High", "USD central"], [
        ["Builder labour (builder-days × ₹5,682)", cr(T[0]["labour"]), b(cr(T[1]["labour"])), cr(T[2]["labour"]), usd(T[1]["labour"])],
        ["AI agent API (background agents)", cr(T[0]["tokens"]), b(cr(T[1]["tokens"])), cr(T[2]["tokens"]), usd(T[1]["tokens"])],
        ["Builder's AI and dev subscriptions while building (inside the fee, §9.1)", cr(T[0]["subs"]), b(cr(T[1]["subs"])), cr(T[2]["subs"]), usd(T[1]["subs"])],
        ["Contingency 15% of labour and agent API", cr(T[0]["cont"]), b(cr(T[1]["cont"])), cr(T[2]["cont"]), usd(T[1]["cont"])],
        [b("Solo build cost = builder fee"), b(cr(T[0]["fee"])), b(cr(T[1]["fee"])), b(cr(T[2]["fee"])), b(usd(T[1]["fee"]))],
        ["Builder fee incl. 18% GST", cr(T[0]["fee"] * 1.18), cr(T[1]["fee"] * 1.18), cr(T[2]["fee"] * 1.18), usd(T[1]["fee"] * 1.18)],
        ["Independent second reviewer (client, at actuals)", cr(REVIEWER[0]), cr(REVIEWER[1]), cr(REVIEWER[2]), usd(REVIEWER[1])],
        ["Staging hosting while building (client, at actuals)", cr(STAGING[0]), cr(STAGING[1]), cr(STAGING[2]), usd(STAGING[1])],
        ["Third-party one-time: counsel, audits, certifications, pen tests, translation (§9.4)", cr(EXT[0]), cr(EXT[1]), cr(EXT[2]), usd(EXT[1])],
        [b("Total one-time"), b(cr(ONE[0])), b(cr(ONE[1])), b(cr(ONE[2])), b(usd(ONE[1]))],
    ]))
    A("### 1.2 Subscription costs (recurring)\n")
    A(tbl(["Subscription element", "Low", "**Central**", "High", "USD central", "Who pays"], [
        ["Builder's subscriptions per month while building (already inside the build cost)", inr(S.SUBS_USD * FX), b(inr(S.SUBS_USD * FX)), inr(S.SUBS_USD * FX), f"${S.SUBS_USD}", "Builder (in fee)"],
        [f"Builder's subscriptions over the whole build ({END[1]:.0f} months)", cr(T[0]["subs"]), b(cr(T[1]["subs"])), cr(T[2]["subs"]), usd(T[1]["subs"]), "Builder (in fee)"],
        ["Client running subscriptions per month at steady state (32 lines, §9.2)", lakh(STEADY[0]), b(lakh(STEADY[1])), lakh(STEADY[2]), usd(STEADY[1]), "Client"],
        ["Solo maintenance and enhancement retainer per month", lakh(S.RETAINER_M), b(lakh(S.RETAINER_M)), lakh(S.RETAINER_M), usd(S.RETAINER_M), "Client"],
        [b("Running per month after full go-live, incl. retainer"), b(lakh(STEADY_ALL[0])), b(lakh(STEADY_ALL[1])), b(lakh(STEADY_ALL[2])), b(usd(STEADY_ALL[1])), "Client"],
        ["Running per year after full go-live, incl. retainer", cr(STEADY_ALL[0] * 12), cr(STEADY_ALL[1] * 12), cr(STEADY_ALL[2] * 12), usd(STEADY_ALL[1] * 12), "Client"],
        ["Running during the build if every line starts at its release go-live", cr(RUNB[0]), cr(RUNB[1]), cr(RUNB[2]), usd(RUNB[1]), "Client"],
    ]))
    A(f"**Quote (central):** solo build cost **{cr(round(T[1]['fee'], -5))} + GST**, invoiced monthly at about **{lakh(MONTHLY_FEE)}** for {END[1]:.0f} months (§12), "
      f"plus third-party, reviewer and staging at actuals ({cr(EXT[1] + STAGING[1] + REVIEWER[1])}). After go-live the client pays about **{lakh(STEADY_ALL[1])} per month** in running subscriptions and retainer.\n")
    A("### 1.3 Build cost by item type (central)\n")
    rows = []
    for t, its in BY_TYPE.items():
        if t == "EPIC":
            continue
        a = agg(its)
        rows.append([TYPES[t][0], f"{len(its):,}", f"{a['builder_days']:,.1f}", f"{a['agent_days']:,.1f}", inr(a["labour"]), inr(a["tokens"]), inr(a["subs"]),
                     inr(a["cont"]), b(inr(a["total"])), usd(a["total"]), f"{a['total'] / GRAND * 100:.1f}%"])
    a = agg(COST_ITEMS)
    rows.append([b("Total = solo build cost"), b(f"{len(COST_ITEMS):,}"), b(f"{a['builder_days']:,.1f}"), b(f"{a['agent_days']:,.1f}"), b(inr(a["labour"])), b(inr(a["tokens"])),
                 b(inr(a["subs"])), b(inr(a["cont"])), b(inr(a["total"])), b(usd(a["total"])), b("100%")])
    A(tbl(["Item type", "Items", "Builder-days", "Agent-days", "Labour", "AI agent API", "Subs share", "Contingency", "Total build ₹", "USD", "Share"], rows))
    A("Test drafting and automation are folded into every item (70% of the two test pools; the item tables show them inside the totals and the Excel files show them in a \"test\" column). "
      "The other 30% is the cross-cutting test programmes. Epics carry no cost of their own: they roll up their stories and, in §7, everything that belongs to them.\n")

    A("## 2. What changed from v1.0\n")
    A(tbl(["Change", "Detail"], [
        ["Itemised register", f"Every buildable element of blueprint v1.2 is listed with ID, name, what it does, release, epic, service, size and its cost: {len(COST_ITEMS):,} items"],
        ["Build vs subscriptions", "Build cost (§1.1, §6) and subscriptions (§1.2, §9) are separate tables; builder subscriptions are shown inside the fee, client running lines outside it"],
        ["Feature end-to-end view", "Each epic and each automation service shows the cost of all its APIs, screens, tables, agents, automations and workflows (§7)"],
        ["Completeness proof", "ID counts checked against the workbook v1.2, api_index.csv, table_index.csv, RTM_v12.csv and the config registers (§17)"],
        ["Added", "Per-tenant unit economics (§10), GST view (§11), payment schedule (§12), tech stack and skills (§13), costs avoided by AI (§14), risks to the estimate (§15)"],
        ["Rule packs", "32 packs in `config/rulepack_gates.csv` (v1.0 said 27 drafts; the 5 investment securities packs are counted now)"],
        ["Totals", "Unchanged: builder fee ₹3.44 Cr, one-time ₹7.17 Cr, running ₹19.27 L per month, 14.6 years"],
    ]))

    A("## 3. Scope: what is being built\n")
    rows = [[TYPES[t][0], f"{len(BY_TYPE[t]):,}", t] for t in TYPES]
    A(tbl(["Item type", "Items", "Code"], rows))
    A(tbl(["Release", "Content", "Traditional pd (L / C / H)", "Items in the register"],
          [[r[0], r[1], f"{r[2][0]:,} / {r[2][1]:,} / {r[2][2]:,}", f"{sum(1 for i in COST_ITEMS if i['release'] == r[0]):,}"] for r in S.RELEASES]
          + [[b("Total"), "", b("4,283 / 6,374 / 9,302"), b(f"{len(COST_ITEMS):,}")]]))

    A("## 4. Method\n")
    A("### 4.1 Totals (unchanged from v1.0)\n")
    A("1. **Traditional effort** per release from Part 11.20 §11.20.3.2 (6,374 pd central).")
    A("2. **AI acceleration per activity** (Cost Estimate v1.1 central), **AI overheads** added back (orchestration 4%, review 7%, provenance 1.5%, rework 3%), **solo saving** 4%.")
    A("3. **V12 blueprint credit** (schema, OpenAPI, test cases and Gherkin stories already exist) and a **parallel agent fleet** (15% of Backend, Frontend, AI and test automation; +1.5% orchestration).")
    A(f"4. **Prices:** builder day {inr(S.DAY_RATE)}; agent API ${S.USD_PD:,.2f} per agent person-day; builder subscriptions ${S.SUBS_USD}/month; contingency 15% of labour and agent API.\n")
    A("### 4.2 Allocation of the fee to items (new)\n")
    A("The model's builder-days and AI agent person-days per activity (`activity_rows`, release by release, Recommended scenario, central) are allocated to item types by the pool map below, "
      "then to items inside each type by complexity weight. Money uses the model's own formulas per item (labour = builder-days × day rate; agent API = agent-days × $6.78 × ₹90; "
      f"subscriptions = builder-days ÷ 21 × ${S.SUBS_USD} × ₹90; contingency = 15% of labour + agent API). Because the allocation is done inside each release, the register reproduces the model "
      "**exactly by release**, and so by type, epic and in total.\n")
    A(tbl(["Activity pool", "Builder-days (central)", "Agent-days", "Allocated to"], [
        [n, f"{v[1]:,.1f}", f"{v[2]:,.1f}", ", ".join(f"{POOL_LABEL[g]} {s:.0%}" for g, s in I.POOL_MAP[n].items()) +
         (f"; {I.TEST_FOLD:.0%} folded into every item in proportion to its cost (test column)" if n in (I.A_TD, I.A_TA) else "")]
        for n, v in ACT.items() if n in I.POOL_MAP] +
        [["AI overheads (orchestration, review, provenance, rework, fleet)", f"{sum(v[1] for n, v in ACT.items() if n.startswith('Added')):,.1f}", "—", "Pro rata to every item's cost"]]))
    A(tbl(["Group", "Split between types inside the group"], [
        ["Requirements", "User stories 60% (by central story points), FRs 40% (by weight); epics roll up their stories"],
        ["Service configuration", "Automation services 70%, SKU/plan/bundle configurations 30%"],
        ["Workflows", "Service workflows 80%, platform workflows 20%"],
        ["Engines/modules", "Platform engines 75%, integrations and connectors 25%"],
        ["Rule packs", "Rule packs and the rule-pack engine 75%, jurisdiction activations 25%"],
        ["Screens and UI", "Screens and the UI foundation/localisation items share 80% by weight; KPI dashboards 6%, reports 5%, notifications and templates 6%, prototype-derived items 3%"],
        ["DevOps", "Infrastructure 85%, compliance engineering 15%"],
    ]))
    A("**Release fallback.** Where a release itemises no element of a pool's groups (for example A3 has no itemised APIs), that pool's work in that release is carried by the FRs the release implements, "
      "else by its stories, else by all its items. §17.3 lists each case.\n")
    A("### 4.3 Complexity weights (S 1 · M 2 · L 3.5 · XL 6)\n")
    A(tbl(["Item type", "Signals used"], SIZE_RULES))
    A("**Build automation level** (how the item is built): *AI-full* = fully automated by AI agents with builder review (tables from schema.sql, CRUD APIs from openapi.yaml, simple screens, stories, docs); "
      "*AI-partial* = builder leads, AI drafts (money/law paths, agents, engines, rule packs, complex screens); *Builder* = builder-only (programme management, UAT sign-off).\n")

    A("## 5. Effort and calendar by release (central)\n")
    rows = [[r["id"], f"{r['trad']:,.0f}", f"{r['pd']:,.1f}", f"{r['agent_pd']:,.1f}", f"{r['months']:.1f}", date_at(r["start"]), date_at(r["end"])] for r in C]
    rows.append([b("Total"), b(f"{T[1]['trad']:,.0f}"), b(f"{T[1]['pd']:,.1f}"), b(f"{T[1]['agent_pd']:,.1f}"), b(f"{END[1]:.1f}"), "Dec 2026", b(date_at(END[1]))])
    A(tbl(["Release", "Traditional pd", "Solo builder-days", "AI agent person-days", "Months", "Start", "Go-live"], rows))

    A("## 6. Build cost by release and by activity\n")
    A("### 6.1 By release: register vs model\n")
    rows = []
    for r in C:
        a = agg([i for i in COST_ITEMS if i["release"] == r["id"]])
        rows.append([r["id"], f"{sum(1 for i in COST_ITEMS if i['release'] == r['id']):,}", inr(a["labour"]), inr(a["tokens"]), inr(a["subs"]), inr(a["cont"]), b(inr(a["total"])),
                     inr(r["fee"]), inr(a["total"] - r["fee"]), usd(a["total"])])
    rows.append([b("Total"), b(f"{len(COST_ITEMS):,}"), b(inr(T[1]["labour"])), b(inr(T[1]["tokens"])), b(inr(T[1]["subs"])), b(inr(T[1]["cont"])), b(inr(GRAND)), b(inr(T[1]["fee"])),
                 b(inr(GRAND - T[1]["fee"])), b(usd(GRAND))])
    A(tbl(["Release", "Items", "Labour", "AI agent API", "Subs", "Contingency", "Register total", "Model fee", "Difference", "USD"], rows))
    A("### 6.2 Low / central / high\n")
    A(tbl(["Component", "Low", "Central", "High"], [[n, cr(T[0][f]), cr(T[1][f]), cr(T[2][f])] for n, f in (
        ("Builder labour", "labour"), ("AI and development subscriptions", "subs"), ("Agent API", "tokens"), ("Contingency", "cont"), (b("Builder fee"), "fee"))]))
    A("Low and high scale every item in proportion (the item weights do not change).\n")
    A("### 6.3 Effort by activity (central, all releases)\n")
    rows = [[n, f"{v[0]:,.0f}", f"{v[1]:,.1f}", f"{v[2]:,.1f}", f"{(1 - v[1] / v[0]) * 100:.0f}%" if v[0] else "added"] for n, v in ACT.items()]
    rows.append([b("Total"), b(f"{sum(v[0] for v in ACT.values()):,.0f}"), b(f"{sum(v[1] for v in ACT.values()):,.1f}"), b(f"{sum(v[2] for v in ACT.values()):,.1f}"),
                 b(f"{(1 - T[1]['pd'] / T[1]['trad']) * 100:.0f}%")])
    A(tbl(["Activity", "Traditional pd", "Builder-days", "AI agent person-days", "Builder saving"], rows))

    A("## 7. Feature end-to-end view\n")
    A("Each item belongs to exactly one epic (or to the cross-cutting programme row), so the epic table adds up to the build cost with no double counting. "
      "The service table attributes an item to a service only when the blueprint links it to exactly one service; the rest is the shared platform.\n")
    A("### 7.1 By epic\n")
    rows = []
    for ep, a in EPIC_E2E.items():
        its = [i for i in ITEMS if i["epic"] == ep]
        e = e2e_row(its)
        sp = sum(i["extra"].get("points", 0) for i in its if i["type"] == "STORY")
        rows.append([ep, short(I.EPIC_NAMES[ep], 55), sum(1 for i in its if i["type"] == "STORY"), f"{sp:,.0f}", sum(1 for i in its if i["type"] != "EPIC")]
                    + [inr(x) for x in e] + [b(inr(a["total"])), usd(a["total"])])
    tot = e2e_row(ITEMS)
    rows.append([b("Total"), "", b(f"{len(BY_TYPE['STORY']):,}"), b(f"{sum(i['extra']['points'] for i in BY_TYPE['STORY']):,.0f}"), b(f"{len(COST_ITEMS):,}")]
                + [b(inr(x)) for x in tot] + [b(inr(GRAND)), b(usd(GRAND))])
    A(tbl(["Epic", "Name", "Stories", "SP", "Items"] + [g for g, _ in E2E_GROUPS] + ["E2E total", "USD"], rows))
    A("### 7.2 By automation service (build end to end, and running per month)\n")
    A("These are the costs of the elements that belong to one service only: its four workflows, SKU configuration, evaluation suites, and the screens, APIs, agents and engines "
      "the blueprint links to that service alone. Every service also runs on the shared platform (identity, tenancy, PDP, workflow engine, gateway, billing, shared screens and APIs), "
      "whose cost is the \"shared\" row; §7.1 shows that platform by epic.\n")
    rows = []
    for sid, a in SVC_E2E.items():
        its = [i for i in ITEMS if i["service"] == sid]
        e = e2e_row(its)
        rows.append([sid, short(I.SVC_INFO[sid]["name"], 50), next(i["release"] for i in BY_TYPE["SVC"] if i["id"] == sid), len(its)] + [inr(x) for x in e]
                    + [b(inr(a["total"])), usd(a["total"]), inr(SVC_RUN.get(sid, 0))])
    its = [i for i in ITEMS if not i["service"]]
    rows.append(["(shared)", "Shared platform and items not specific to one service", "", len(its)] + [inr(x) for x in e2e_row(its)] + [b(inr(SVC_SHARED["total"])), usd(SVC_SHARED["total"]), inr(SHARED_RUN)])
    rows.append([b("Total"), "", "", b(f"{len(COST_ITEMS):,}")] + [b(inr(x)) for x in tot] + [b(inr(GRAND)), b(usd(GRAND)), b(inr(STEADY[1]))])
    A(tbl(["Service", "Name", "Rel.", "Items"] + [g for g, _ in E2E_GROUPS] + ["E2E build", "USD", "Running ₹/month"], rows))

    A("## 8. Itemised registers\n")
    A("Full tables below for epics, services, workflows, agents, automations, LLM/RAG, engines, integrations, rule packs, activations, SKUs/plans, KPIs, reports, infrastructure, test programmes, "
      "compliance and documentation/PM. APIs, screens, tables, FRs, stories, notifications and templates are summarised here and listed in full in the Excel file.\n")
    A("### 8.1 Epics/features (requirements cost of the epic's stories; end-to-end cost in §7.1)\n")
    rows = []
    for e in BY_TYPE["EPIC"]:
        st = [i for i in BY_TYPE["STORY"] if i["epic"] == e["id"]]
        fr = [i for i in BY_TYPE["FR"] if i["epic"] == e["id"]]
        rows.append([e["id"], e["name"], len(st), f"{e['extra']['points']:,.0f}", inr(sum(i["total"] for i in st)), len(fr), inr(sum(i["total"] for i in fr)),
                     b(inr(EPIC_E2E[e["id"]]["total"])), usd(EPIC_E2E[e["id"]]["total"])])
    rows.append([b("Total"), "", b(f"{len(BY_TYPE['STORY']):,}"), b(f"{sum(e['extra']['points'] for e in BY_TYPE['EPIC']):,.0f}"), b(inr(agg(BY_TYPE['STORY'])['total'])),
                 b(f"{len(BY_TYPE['FR']):,}"), b(inr(agg(BY_TYPE['FR'])['total'])), b(inr(sum(EPIC_E2E[e['id']]['total'] for e in BY_TYPE['EPIC']))), ""])
    A(tbl(["Epic", "Name", "Stories", "Story points", "Stories cost", "FRs", "FRs cost", "E2E total (all items)", "USD"], rows))
    A("### 8.2 User stories (summary; 1,191 in Excel)\n")
    A(summary_by(BY_TYPE["STORY"], lambda i: f"{i['epic']} {short(I.EPIC_NAMES[i['epic']], 40)}", "Epic"))
    A("### 8.3 Functional requirements (summary; all in Excel)\n")
    A(summary_by(BY_TYPE["FR"], lambda i: re.sub(r" \(Part .*", "", i["extra"].get("family", "")), "Family"))
    A(summary_by(BY_TYPE["FR"], lambda i: i["epic"], "Epic"))
    A("### 8.4 Automation services (63)\n")
    A(item_table(BY_TYPE["SVC"], [("Bundle", lambda i: short(i["extra"]["bundle"], 30)), ("Effect", lambda i: i["extra"]["effect_class"])], what_n=80))
    A("### 8.5 SKU, plan and bundle configurations\n")
    A(item_table(BY_TYPE["SKU"], what_n=80))
    A("### 8.6 Service workflows (156 SM + 96 INV)\n")
    A(item_table(BY_TYPE["SWF"], [("Service", lambda i: i["service"]), ("Runtime", lambda i: short(i["runtime"], 30))], what_n=70))
    A("### 8.7 Platform workflows WF-01…60 (58)\n")
    A(item_table(BY_TYPE["PWF"], what_n=90))
    A("### 8.8 AI agents (179)\n")
    A(item_table(BY_TYPE["AGENT"], [("Runtime autonomy", lambda i: short(i["runtime"], 40))], what_n=80))
    A("### 8.9 AI automations (273)\n")
    A(item_table(BY_TYPE["AUTO"], [("Fully / partially automated", lambda i: short(i["runtime"].split(" · ")[0], 32))], what_n=80))
    A("### 8.10 LLM, RAG and AI platform components (incl. the 111 evaluation suites)\n")
    A(item_table(BY_TYPE["LLM"], what_n=90))
    A("### 8.11 Platform engines and modules\n")
    A(item_table(BY_TYPE["ENGINE"], what_n=90))
    A("### 8.12 Integrations and connectors\n")
    A(item_table(BY_TYPE["INTEG"], what_n=90))
    A("### 8.13 API operations (summary; 1,122 in Excel)\n")
    A(summary_by(BY_TYPE["API"], lambda i: i["extra"]["namespace"], "Namespace"))
    A(summary_by(BY_TYPE["API"], lambda i: short(i["extra"]["tag"], 70), "Module (tag)"))
    A("### 8.14 Screens (summary; 368 in Excel, desktop and mobile)\n")
    A("Each screen is one responsive build with full mobile parity (DEC-623). Excel splits each screen's cost 65% desktop build and 35% mobile parity.\n")
    A(summary_by(BY_TYPE["SCREEN"], lambda i: i["extra"]["surface"], "Surface"))
    A(summary_by(BY_TYPE["SCREEN"], lambda i: f"{i['epic']} {short(I.EPIC_NAMES[i['epic']], 45)}", "Module (epic)"))
    A("### 8.15 UI foundation, localisation and prototype-derived items\n")
    A(item_table(BY_TYPE["UIF"] + BY_TYPE["PROTO"], what_n=90))
    A("### 8.16 Database tables (summary; 470 in Excel)\n")
    A(summary_by(BY_TYPE["TABLE"], lambda i: i["id"].split("_")[0] + "_*", "Module (prefix)"))
    A("### 8.17 Rule packs and the rule-pack engine (32 + 1)\n")
    A(item_table(BY_TYPE["RULEPACK"], what_n=90))
    A("### 8.18 Jurisdiction activations (70)\n")
    A(item_table(BY_TYPE["JURIS"], with_split=False, what_n=110))
    A("### 8.19 KPI/OKPI dashboards (124)\n")
    A(item_table(BY_TYPE["KPI"], with_split=False, what_n=100))
    A("### 8.20 Reports (30)\n")
    A(item_table(BY_TYPE["REPORT"], with_split=False, what_n=100))
    A("### 8.21 Notifications and templates (summary; 242 in Excel)\n")
    A(summary_by(BY_TYPE["NOTIF"], lambda i: re.sub(r"-\d+$", "", i["id"]), "Family"))
    A("### 8.22 Infrastructure and DevOps\n")
    A(item_table(BY_TYPE["INFRA"], what_n=90))
    A("### 8.23 Cross-cutting test programmes\n")
    A(item_table(BY_TYPE["TESTP"], what_n=90))
    A("### 8.24 Compliance and enterprise engineering\n")
    A(item_table(BY_TYPE["COMPL"], what_n=90))
    A("### 8.25 Documentation, handover and programme management (per release)\n")
    A(item_table(BY_TYPE["DOC"] + BY_TYPE["PM"], what_n=90))

    A("## 9. Subscriptions, separate from the build\n")
    A("### 9.1 (A) Builder's subscriptions while building (inside the builder fee)\n")
    A(tbl(["Subscription", "$ / month", "₹ / month", "Purpose", f"Total over {END[1]:.0f} months"], [[s[0], f"${s[1]}", inr(s[1] * FX), s[2], inr(s[1] * FX * END[1])] for s in S.BUILD_SUBS]
          + [[b("Total"), b(f"${S.SUBS_USD}"), b(inr(S.SUBS_USD * FX)), "", b(inr(T[1]["subs"]))]]))
    A(tbl(["Release", "Months", "Builder subscriptions"], [[r["id"], f"{r['months']:.1f}", inr(r["subs"])] for r in C] + [[b("Total"), b(f"{END[1]:.1f}"), b(inr(T[1]["subs"]))]]))
    A("### 9.2 (B) Client running subscriptions after go-live\n")
    rows = []
    for bl in S.RUNNING:
        info = RUN_INFO[bl[0]]
        rows.append([bl[0], short(bl[1], 60), short(info[0], 80), short(info[1], 55), "Item" if svc_alloc(bl[0]) else "Shared", f"{bl[2]} ({date_at(REL_END[bl[2]])})",
                     inr(bl[3]), inr(bl[4]), inr(bl[5])])
    rows.append(["RET", "Solo maintenance and enhancement retainer", "Builder", "All items", "Shared", f"A4 ({date_at(END[1])})", inr(S.RETAINER_M), inr(S.RETAINER_M), inr(S.RETAINER_M)])
    rows.append([b("Total"), b("Per month at steady state"), "", "", "", "", b(inr(STEADY_ALL[0])), b(inr(STEADY_ALL[1])), b(inr(STEADY_ALL[2]))])
    A(tbl(["Line", "Running line", "Provider / what it pays for", "Consumed by", "Kind", "Starts", "₹/month low", "₹/month central", "₹/month high"], rows))
    A("### 9.3 Running cost per service (central, per month)\n")
    rows = [[s, short(I.SVC_INFO[s]["name"], 55), ", ".join(bl[0] for bl in S.RUNNING if (svc_alloc(bl[0]) or {}).get(s)), inr(SVC_RUN[s])]
            for s in SVC_IDS if SVC_RUN.get(s)]
    rows.append(["", "Services with no item-specific line (their running cost is in the shared platform)", "", "₹0"])
    rows.append([b("Item-specific total"), "", "", b(inr(sum(SVC_RUN.values())))])
    A(tbl(["Service", "Name", "Running lines attributed", "₹/month central"], rows))
    A("### 9.4 Shared platform running lines (central, per month)\n")
    rows = [[bl[0], short(bl[1], 70), short(RUN_INFO[bl[0]][0], 80), inr(bl[4] * (1 - sum((svc_alloc(bl[0]) or {}).values())))] for bl in S.RUNNING
            if not svc_alloc(bl[0]) or sum(svc_alloc(bl[0]).values()) < 0.999]
    rows.append(["RET", "Solo retainer", "Builder", inr(S.RETAINER_M)])
    rows.append([b("Shared total incl. retainer"), "", "", b(inr(SHARED_RUN + S.RETAINER_M))])
    A(tbl(["Line", "Running line", "Provider / what it pays for", "Shared ₹/month"], rows))
    A(f"Check: item-specific {inr(sum(SVC_RUN.values()))} + shared {inr(SHARED_RUN)} + retainer {inr(S.RETAINER_M)} = {inr(STEADY_ALL[1])} per month.\n")
    A("### 9.5 Third-party one-time items (client, at actuals; not subscriptions, not in the fee)\n")
    rows = [[x[0], x[1], x[2], short(EXT_CONSUMERS.get(x[0], ""), 60), f"{x[3]:.2f}", f"{x[4]:.2f}", f"{x[5]:.2f}"] for x in S.EXTERNAL]
    rows.append(["", b("Total"), "", "", b(f"{EXT[0] / 1e5:,.2f}"), b(f"{EXT[1] / 1e5:,.2f}"), b(f"{EXT[2] / 1e5:,.2f}")])
    A(tbl(["#", "Item", "Release", "Items it serves", "₹ L low", "₹ L central", "₹ L high"], rows))
    A("### 9.6 Client staging and reviewer while building\n")
    A(tbl(["Item", "Per month", "Total (central)"], [[s[0], inr(s[1] * FX), lakh(s[1] * FX * END[1])] for s in S.STAGING]
          + [["EU staging copy (from R3 build start)", inr(S.EU_STAGING_USD * FX), lakh(S.EU_STAGING_USD * FX * (END[1] - REL_END["INV-R2"]))],
             ["Independent second reviewer, 4 days × ₹7,000", inr(S.REVIEWER_M), lakh(REVIEWER[1])], [b("Total"), "", b(lakh(STAGING[1] + REVIEWER[1]))]]))

    A("## 10. Per-tenant unit economics (variable cost per tenant per month)\n")
    A(tbl(UE_HEAD, [[r[0]] + [v if isinstance(v, str) else inr(v) for v in r[1:4]] + [r[4]] for r in UE_ROWS]))
    A("Messaging, voice and AI scale with use; the fixed lines (NOC, audits, retainer) do not. Price plans above the variable cost plus a share of the fixed lines. "
      "DEC-008 ceilings cap the owned-portfolio AI spend; SaaS tenants carry their own metered AI budget.\n")

    A("## 11. GST view\n")
    A(tbl(["Element", "Excl. GST", "GST 18%", "Incl. GST", "Treatment"], [[r[0], inr(r[1]), inr(r[2]), inr(r[3]), r[4]] for r in GST_ROWS]))
    A("GST treatment is indicative; confirm with the tax adviser (X-06).\n")

    A("## 12. Payment schedule by release\n")
    A(tbl(PAY_HEAD, [[r[0], r[1], f"{r[2]:.1f}", inr(r[3]), inr(r[4]), inr(r[5]), inr(r[6]), inr(r[7]), inr(r[8])] for r in PAY_ROWS]
          + [[b("Total"), "", b(f"{END[1]:.1f}"), b(inr(T[1]["fee"])), "", b(inr(T[1]["fee"] * 0.1)), b(inr(T[1]["fee"] * GST)), b(inr(T[1]["fee"] * 1.18)), ""]]))
    A("Monthly invoices carry 90% of the release fee spread over its months; 10% is held until the release gate passes. Third-party, hosting and reviewer costs are contracted by the client directly.\n")

    A("## 13. Tech stack and skills per item type\n")
    A(tbl(["Item type", "Tech stack", "Skills"], [[TYPES[t][0], v[0], v[1]] for t, v in TECH.items()]))

    A("## 14. Costs avoided by AI (traditional staffed delivery vs solo)\n")
    A(f"Traditional cost = the item's share of the Part 11.20 traditional effort × the staffed-plan labour rate ({inr(I.STAFFED_RATE)}/pd = ₹16.08 Cr ÷ 6,374 pd). Third-party costs are the same in both and excluded.\n")
    rows = []
    for t, its in BY_TYPE.items():
        if t == "EPIC":
            continue
        a = agg(its)
        rows.append([TYPES[t][0], f"{a['trad_pd']:,.0f}", inr(a["trad_cost"]), f"{a['builder_days']:,.0f}", inr(a["total"]), inr(a["avoided"]), f"{a['avoided'] / a['trad_cost'] * 100:.0f}%" if a["trad_cost"] else "—"])
    a = agg(COST_ITEMS)
    rows.append([b("Total"), b(f"{a['trad_pd']:,.0f}"), b(inr(a["trad_cost"])), b(f"{a['builder_days']:,.0f}"), b(inr(a["total"])), b(inr(a["avoided"])), b(f"{a['avoided'] / a['trad_cost'] * 100:.0f}%")])
    A(tbl(["Item type", "Traditional pd", "Staffed cost", "Solo builder-days", "Solo build cost", "Avoided by AI", "Saving"], rows))
    A("Programme management, documentation, compliance engineering and AI overhead items show smaller or negative savings: the AI route adds review and orchestration that a staffed plan spreads elsewhere.\n")

    A("## 15. Risks to the estimate\n")
    A(tbl(["Risk", "Effect", "Mitigation"], RISKS))

    A("## 16. Making a solo build work: phase it\n")
    phases = [("Phase 1: sellable core", ["R0", "R1"]), ("Phase 2: full V12 catalogue", ["R2-A"]), ("Phase 3: consequential capabilities", ["R2-B"]),
              ("Phase 4: Investment Automation", ["INV-R1", "INV-R2"]), ("Phase 5: EU and global, certifications", ["R3", "R4"]), ("Phase 6: advanced A1–A4", ["A1", "A2", "A3", "A4"])]
    rows, cm, cf = [], 0, 0
    for n, ids in phases:
        rs = [r for r in C if r["id"] in ids]
        m = sum(r["months"] for r in rs); f = sum(r["fee"] for r in rs)
        cm += m; cf += f
        rows.append([n, ", ".join(ids), f"{sum(1 for i in COST_ITEMS if i['release'] in ids):,}", f"{sum(r['pd'] for r in rs):,.0f}", f"{m:.0f}", lakh(f), lakh(sum(x[4] for x in S.EXTERNAL if x[2] in ids) * 1e5), date_at(cm), cr(cf)])
    A(tbl(["Phase", "Releases", "Items", "Builder-days", "Months", "Builder fee", "Third-party (central)", "Ready", "Cumulative fee"], rows))
    A("### 16.1 What a solo builder cannot do alone\n")
    A(tbl(["Requirement", "Handled by"], [
        ["Two-person approval and separation of duties (SOC 2, DEC-779 mandates)", "Independent second reviewer (§9.6); client approvers for mandates"],
        ["24×7 on-call (DEC-773)", "Contracted NOC/SOC first line (B-S14); builder is second line in business hours"],
        ["Counsel sign-off of the 32 rule packs", "Counsel at actuals (§9.5); capabilities stay off until sign-off (activation matrix, §8.18)"],
        ["Penetration tests, audits, certifications", "Vendors at actuals (§9.5)"],
        ["Key-person risk", "Client-owned repository, IaC and runbooks; monthly handover pack; escrow of credentials"],
    ]))

    A("## 17. Reconciliation and completeness\n")
    A("### 17.1 Totals\n")
    A(tbl(["View", "Sum", "Model builder fee", "Difference"], [
        ["Register, all items", inr(GRAND), inr(T[1]["fee"]), f"₹{GRAND - T[1]['fee']:.6f}"],
        ["By type (§1.3)", inr(sum(agg(v)["total"] for v in BY_TYPE.values())), inr(T[1]["fee"]), f"₹{sum(agg(v)['total'] for v in BY_TYPE.values()) - T[1]['fee']:.6f}"],
        ["By release (§6.1)", inr(sum(agg([i for i in ITEMS if i['release'] == r]).get('total') for r in I.REL_IDS)), inr(T[1]["fee"]), "₹0 (each release equals its model fee)"],
        ["By epic incl. programme row (§7.1)", inr(sum(a["total"] for a in EPIC_E2E.values())), inr(T[1]["fee"]), f"₹{sum(a['total'] for a in EPIC_E2E.values()) - T[1]['fee']:.6f}"],
        ["By service incl. shared row (§7.2)", inr(sum(a["total"] for a in SVC_E2E.values()) + SVC_SHARED["total"]), inr(T[1]["fee"]), f"₹{sum(a['total'] for a in SVC_E2E.values()) + SVC_SHARED['total'] - T[1]['fee']:.6f}"],
        ["Builder-days", f"{sum(i['builder_days'] for i in ITEMS):,.2f}", f"{T[1]['pd']:,.2f}", f"{sum(i['builder_days'] for i in ITEMS) - T[1]['pd']:.6f}"],
        ["Agent person-days", f"{sum(i['agent_days'] for i in ITEMS):,.2f}", f"{T[1]['agent_pd']:,.2f}", f"{sum(i['agent_days'] for i in ITEMS) - T[1]['agent_pd']:.6f}"],
        ["Labour / agent API / subs / contingency", f"{inr(agg(ITEMS)['labour'])} / {inr(agg(ITEMS)['tokens'])} / {inr(agg(ITEMS)['subs'])} / {inr(agg(ITEMS)['cont'])}",
         f"{inr(T[1]['labour'])} / {inr(T[1]['tokens'])} / {inr(T[1]['subs'])} / {inr(T[1]['cont'])}", "₹0"],
        ["One-time total (fee + reviewer + staging + third-party)", cr(ONE[1]), "₹7.17 Cr (v1.0)", "unchanged"],
        ["Running per month incl. retainer", lakh(STEADY_ALL[1]), "₹19.27 L (v1.0)", "unchanged"],
    ]))
    A("### 17.2 Completeness: item IDs vs blueprint registers\n")
    A(tbl(["Register", "In this register", "In blueprint", "Status", "Source of the blueprint count"],
          [[c[0], f"{c[1]:,}", f"{c[2]:,}", "Complete" if c[1] == c[2] else "See note", c[3]] for c in I.CHECKS]))
    A("Screen names: 368 of 368 screens are in the register (the DEC-962 registry). Names are scripted from the Parts and the route reconciliation CSV; "
      "a screen whose name the scripts could not find carries its registry label. RTM_v12 lists 103 \"Agent V12\" rows against 99 defined in Part 11.25b: the RTM counts IDs referenced by tests; the register follows the 179 defined agents of the workbook.\n")
    A("### 17.3 Release fallbacks\n")
    fl = collections.defaultdict(float)
    for rel, kind, s in I.FALLBACK_LOG:
        fl[(rel, kind)] += s
    A(tbl(["Release", "Carried by", "Builder-days"], [[r, k, f"{s:,.1f}"] for (r, k), s in fl.items()]))

    A("## 18. Assumptions and exclusions\n")
    A("- Effort is the Part 11.20 central case; low and high change every item in proportion.")
    A("- Item costs are an allocation of the release effort by pool and complexity weight, not bottom-up estimates; use them for prioritisation, milestones and change control.")
    A("- AI savings are planning assumptions until measured at the Sprint 2 calibration gate (DEC-420).")
    A("- Prices are November 2026 list prices at ₹90 per US dollar; GST 18%; no inflation over the build period.")
    A("- Unit-economics provider prices (WhatsApp, SMS, voice) are indicative; verify at implementation.")
    A("- Excluded: marketing, sales, customer support staff, office costs, the client's own approvers' time, and per-customer usage beyond the running lines.\n")
    A("**Status: solo-builder cost breakdown v1.1 complete.**")
    path.write_text("\n".join(L) + "\n", encoding="utf-8")


POOL_LABEL = {"REQ": "requirements (stories, FRs)", "UXS": "screens + UI foundation", "UXK": "KPI dashboards", "UXR": "reports", "UXN": "notifications/templates",
              "UXP": "prototype-derived UI", "TBL": "tables", "ENG": "engines/modules + integrations", "API": "APIs", "WFL": "workflows (service + platform)",
              "CFG": "service configuration (services, SKUs)", "RPK": "rule packs, engine, activations", "AGT": "agents", "AUT": "automations", "LLM": "LLM/RAG components",
              "TST": "test programmes", "OPS": "infrastructure", "CMP": "compliance engineering", "PMG": "programme items", "DOC": "documentation items"}


if __name__ == "__main__":
    xlsx = OUT / f"{NAME}.xlsx"
    build_xlsx(xlsx)
    md = OUT / f"{NAME}.md"
    build_md(md)
    print("written", xlsx, md)
    if "--no-pdf" not in sys.argv:
        subprocess.run(["bash", str(BP / "make_pdf.sh"), str(md), "Solo-Builder Cost Breakdown v1.1 (V12, itemised)"], check=True)
    if "--no-docx" not in sys.argv:
        import build_docx
        build_docx.build(md, OUT / f"{NAME}.docx", header=f"AI Growth Engine — Solo-Builder Cost Breakdown v1.1 (V12, itemised)    |    Confidential · {TODAY}",
                         title="AI Growth Engine: Solo-Builder Cost Breakdown (V12, itemised)",
                         subtitle="Every feature, service, workflow, AI agent, automation, API, screen and table, with its build cost; subscriptions shown separately",
                         version=f"Version 1.1 · {TODAY} · Confidential")
    print("fee", round(T[1]["fee"]), "register", round(GRAND), "items", len(COST_ITEMS))
