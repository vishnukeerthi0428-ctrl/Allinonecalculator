#!/usr/bin/env python3
"""V12 cost breakdown v1.2: v1.1 (solo, itemised) + a 4-month end-to-end build plan with four detailed cost tables:
(1) build cost, (2) subscriptions of AI and all other tools/platforms, (3) costs during the build, (4) costs after the
build to sustain usage, plus the technology / languages / skills list.

Usage: python3 blueprint/estimation/build_4m_v12.py
"""
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import solo_v12_model as S  # noqa: E402
import fastest_solo as F  # noqa: E402

BP = HERE.parent
OUT = BP / "final" / "estimation"
V11 = "AI_Growth_Engine_V12_Solo_Builder_Cost_Breakdown_v1.1"
V11_MD = OUT / (V11 + ".md")
V11_XLSX = OUT / (V11 + ".xlsx")
NAME = "AI_Growth_Engine_V12_Cost_Breakdown_v1.2_4_Month_and_Fastest_Solo"
FX, GST = S.FX, 0.18
WD = 84                     # working days in the 4 build months (21 per month)
MOB = 10                    # mobilisation working days before Day 1
MONTHS = 4

# ------------------------------------------------------------------ effort
PLAN = S.plan(S.REC, 1)
SOLO_PD = sum(r["pd"] for r in PLAN)
AGENT_PD = sum(r["agent_pd"] for r in PLAN)
TRAD = 6374
SOLO_SAVING_BACK = 0.04 * TRAD           # the 4% solo-coordination saving does not apply to a team
COMPRESSION = 0.12                       # large-team coordination and schedule compression
REQ_PD = (SOLO_PD + SOLO_SAVING_BACK) * (1 + COMPRESSION)

# (id, role, count, ₹/day, delivery share, area, mobilisation count, uses Claude Max)
TEAM = [
    ("T01", "Founder / product owner-in-chief (you)", 1, 5682, 0.3, "Product", 1, True),
    ("T02", "Programme director", 1, 25000, 0.0, "Management", 1, False),
    ("T03", "Delivery leads / scrum masters (1 per 3 squads)", 4, 12000, 0.0, "Management", 2, False),
    ("T04", "Product owners / business analysts", 4, 10000, 0.5, "Product", 2, False),
    ("T05", "Solution architects (platform, data/security)", 2, 20000, 0.5, "Architecture", 2, True),
    ("T06", "Tech leads (1 per 2 squads)", 6, 15000, 0.6, "Engineering", 3, True),
    ("T07", "Senior backend / full-stack engineers (Python, Django, PostgreSQL)", 16, 9000, 1.0, "Backend", 0, True),
    ("T08", "Frontend engineers (React, TypeScript): Website, tenant portal, Admin", 7, 8000, 1.0, "Frontend", 0, True),
    ("T09", "AI/LLM engineers (agents, model gateway, RAG, evaluations)", 5, 12000, 1.0, "AI", 0, True),
    ("T10", "Voice and telephony engineer (ASR/TTS, CPaaS, recordings)", 1, 11000, 1.0, "AI", 0, True),
    ("T11", "Payments and agentic-commerce engineer (PSP, mandates, reconciliation)", 1, 11000, 1.0, "Backend", 0, True),
    ("T12", "Data/analytics engineer (KPIs, dashboards, benchmarks)", 1, 9000, 1.0, "Data", 0, True),
    ("T13", "QA automation engineers (pytest, Playwright, combinatorial suites)", 5, 7000, 1.0, "Quality", 0, True),
    ("T14", "Performance and resilience test engineer (k6, DR drills)", 1, 9000, 1.0, "Quality", 0, True),
    ("T15", "DevOps / SRE engineers (Terraform, AWS, Vercel, Supabase, CI/CD)", 3, 10000, 1.0, "DevOps", 1, True),
    ("T16", "Security engineers (AppSec, RLS, IAM, pen-test liaison)", 2, 14000, 1.0, "Security", 0, True),
    ("T17", "UX/UI designers (368 screens, design system)", 3, 8000, 1.0, "Design", 1, True),
    ("T18", "Accessibility and localisation specialist (WCAG 2.2 AA, RTL)", 1, 7000, 1.0, "Design", 0, True),
    ("T19", "GRC / compliance lead (SOC 2, ISO, DPDP, GDPR, AI Act)", 1, 12000, 0.8, "Compliance", 1, False),
    ("T20", "Technical writer (docs, runbooks, help)", 1, 5000, 1.0, "Docs", 0, False),
    ("T21", "Independent second reviewer (separation of duties)", 1, 10000, 0.5, "Quality", 0, True),
]
HEAD = sum(t[2] for t in TEAM)
CAP_PD = sum(t[2] * t[4] for t in TEAM) * WD
N_MAX = sum(t[2] for t in TEAM if t[7])
N_TEAMSEAT = HEAD - N_MAX
N_ENG = sum(t[2] for t in TEAM if t[5] in ("Backend", "Frontend", "AI", "Data", "Quality", "DevOps", "Security", "Engineering", "Architecture"))
LAB_BUILD = sum(t[2] * t[3] for t in TEAM) * WD
LAB_MOB = sum(t[6] * t[3] for t in TEAM) * MOB
LABOUR = LAB_BUILD + LAB_MOB
AGENT_API = AGENT_PD * S.USD_PD * FX

# ------------------------------------------------------------------ subscriptions during the build
# (id, category, tool, purpose, unit, $ per unit per month, qty, months active)
SUBS = [
    ("S01", "AI tools", "Claude Max 20x (Claude Code)", "Agentic coding, review, specs for every engineer, designer and architect", "per seat", 200, N_MAX, 4),
    ("S02", "AI tools", "Claude Team Standard", "Chat, docs and analysis for management, product, GRC and writing roles", "per seat", 30, N_TEAMSEAT, 4),
    ("S03", "AI tools", "Claude API: CI review bots, evaluation judge, fixture generation", "Automated PR review, LLM-as-judge for 111 evaluation suites, test data", "per 5 engineers", 1000, round(N_ENG / 5), 4),
    ("S04", "AI tools", "Model-registry candidate evaluation (OpenAI, Google Gemini, Mistral, Llama hosting)", "DEC-788 provider-neutral registry: evaluation runs for alternates", "flat", 500, 1, 4),
    ("S05", "AI tools", "Voice AI development credits (ASR, TTS, realtime voice)", "SM-SVC-26 voice agents, transcription, coaching", "flat", 400, 1, 4),
    ("S06", "AI tools", "Embedding and reranking API credits", "RAG pipeline development and evaluation", "flat", 150, 1, 4),
    ("S07", "Engineering", "GitHub Enterprise Cloud", "Repos, SAML SSO, audit log (SOC 2 evidence)", "per user", 21, HEAD, 4),
    ("S08", "Engineering", "GitHub Advanced Security (Secret Protection + Code Security)", "Secret scanning, CodeQL, dependency review", "per committer", 49, N_ENG, 4),
    ("S09", "Engineering", "GitHub Actions minutes and larger runners", "CI/CD for 5 workflows and 19 jobs, combinatorial test runs", "flat", 600, 1, 4),
    ("S10", "Engineering", "Jira Software + Confluence (Standard)", "Backlog for 1,191 stories, sprint boards, documentation", "per user", 15, HEAD, 4),
    ("S11", "Engineering", "Slack Pro", "Team communication, alert channels", "per user", 8.75, HEAD, 4),
    ("S12", "Engineering", "Google Workspace Business Standard", "Mail, calendar, Meet, documents", "per user", 14, HEAD, 4),
    ("S13", "Engineering", "1Password Business", "Shared secrets and credentials hygiene", "per user", 8, HEAD, 4),
    ("S14", "Engineering", "Miro Business", "Workshops, journey and architecture boards", "per user", 16, 12, 4),
    ("S15", "Design", "Figma Organization: full seats", "UX/UI design of 368 screens and the design system", "per editor", 55, 4, 4),
    ("S16", "Design", "Figma Organization: Dev seats", "Developer hand-off for frontend engineers and tech leads", "per seat", 25, 13, 4),
    ("S17", "Design", "Chromatic (Storybook visual tests)", "Component visual regression", "flat", 149, 1, 3),
    ("S18", "Testing", "BrowserStack Automate (5 parallel)", "Cross-browser and device testing, desktop and mobile", "flat", 375, 1, 3),
    ("S19", "Testing", "Grafana k6 Cloud Pro", "Load, soak and performance tests", "flat", 299, 1, 2),
    ("S20", "Observability", "Sentry Business + usage", "Error tracking, dev/staging/pre-prod", "flat", 200, 1, 4),
    ("S21", "Observability", "Grafana Cloud Pro (OpenTelemetry traces, metrics, logs)", "Observability of non-production stacks", "flat", 300, 1, 4),
    ("S22", "Observability", "PagerDuty Business", "On-call paging from pre-prod and go-live", "per responder", 41, 10, 2),
    ("S23", "Observability", "Atlassian Statuspage", "Public status page from go-live", "flat", 79, 1, 1),
    ("S24", "Compliance", "Compliance automation (Vanta or Drata)", "SOC 2 / ISO 27001 control mapping and evidence collection in a compressed timeline", "flat", 1000, 1, 4),
    ("S25", "Platform (non-prod)", "Vercel Pro team", "Website, tenant portal and Admin previews, IN and EU functions", "per member", 20, 10, 4),
    ("S26", "Platform (non-prod)", "Vercel usage (builds, functions, bandwidth)", "Preview deployments across squads", "flat", 150, 1, 4),
    ("S27", "Platform (non-prod)", "Supabase Team organisation", "SSO, SOC 2 report access, longer log retention", "flat", 599, 1, 4),
    ("S28", "Platform (non-prod)", "Supabase compute: dev, staging, pre-prod IN; staging, pre-prod EU", "PostgreSQL with RLS and pgvector for 470 tables", "per project", 60, 5, 4),
    ("S29", "Platform (non-prod)", "Supabase branching and PITR on pre-prod", "Per-PR database branches; RPO drill rehearsal", "flat", 150, 1, 4),
    ("S30", "Platform (non-prod)", "AWS non-prod, Mumbai (ECS, Celery workers, Valkey, S3, SES sandbox, Secrets Manager)", "Django API and workers for dev, staging, pre-prod", "flat", 1200, 1, 4),
    ("S31", "Platform (non-prod)", "AWS non-prod, EU (Frankfurt)", "EU residency stack for staging and pre-prod", "flat", 600, 1, 3),
    ("S32", "Platform (non-prod)", "Amazon EKS pre-prod clusters IN and EU (control plane + nodes)", "Managed Kubernetes for regional stacks", "flat", 500, 1, 3),
    ("S33", "Platform (non-prod)", "Regional stamp validation UK, Middle East, APAC, US (short-lived)", "Prove the 4 further regional stamps before go-live", "flat", 400, 1, 2),
    ("S34", "Platform (non-prod)", "CPaaS sandboxes and test numbers (voice, SMS/RCS, WhatsApp)", "SM-SVC-26 and SM-SVC-38 testing", "flat", 200, 1, 4),
    ("S35", "Platform (non-prod)", "Domains, DNS and TLS", "≈ 10 domains incl. regional and developer-portal hosts", "flat", 15, 1, 4),
]
PROD_EARLY = [  # production provisioned before go-live: (id, line, ₹/month central, months)
    ("P01", "Production base: Vercel + Supabase + AWS Mumbai, AI, email, monitoring (B-S01)", 30734, 2),
    ("P02", "Production point-in-time recovery, RPO 15 min (B-S02)", 9150, 2),
    ("P03", "Production EU stack copy (B-S22)", 11025, 1),
    ("P04", "Production EU platform-decision lines (B-S23)", 25000, 1),
    ("P05", "Production IN platform-decision lines: standby, WAL archive, WAF, log drains (B-S03)", 30900, 1),
]


def subs_total(s):
    return s[5] * s[6] * s[7] * FX


SUBS_TOT = sum(subs_total(s) for s in SUBS)
# mobilisation fortnight: 12 Claude Max + 6 Team seats and core collaboration seats for 18 people, half a month
MOB_SUBS = (200 * 12 + 30 * 6 + (21 + 15 + 14 + 8.75 + 8) * 18) * FX * 0.5
PROD_EARLY_TOT = sum(p[2] * p[3] for p in PROD_EARLY)
SUBS_BY_CAT = {}
for s in SUBS:
    SUBS_BY_CAT[s[1]] = SUBS_BY_CAT.get(s[1], 0) + subs_total(s)

# ------------------------------------------------------------------ third-party and other one-time items
# timing: share paid during the 4 build months (rest after go-live), and the month
TIMING = {
    "X-01": (1.0, "M2"), "X-02": (1.0, "M1"), "X-03": (1.0, "M3"), "X-04": (1.0, "M2"), "X-05": (1.0, "M3"),
    "X-06": (1.0, "M2"), "X-07": (1.0, "M2"), "X-08": (1.0, "M4 (point-in-time at go-live)"), "X-09": (1.0, "M2–M3"),
    "X-10": (1.0, "M4"), "X-11": (1.0, "M2–M3"), "X-12": (1.0, "M1–M3"), "X-13": (1.0, "M2–M4"), "X-14": (1.0, "M2–M3"),
    "X-15": (0.4, "Stage 1 in M4; Stage 2 + certificate months 7–9"), "X-16": (1.0, "M4"), "X-17": (1.0, "M3"),
    "X-18": (0.0, "Months 10–14 (needs a running ISMS/PIMS/AIMS)"), "X-19": (1.0, "M2–M4"), "X-20": (1.0, "M3"),
    "X-21": (1.0, "M4"), "X-22": (1.0, "M3"), "X-23": (1.0, "M4"),
}
EXTRA_ONE = [  # (id, item, ₹ low, central, high, timing share during build, when)
    ("Y-01", "Cyber liability + professional indemnity insurance (first annual premium)", 400000, 600000, 900000, 1.0, "M3"),
    ("Y-02", "External WCAG 2.2 AA accessibility audit (Website, portal, Admin)", 150000, 250000, 400000, 1.0, "M4"),
    ("Y-03", "Customer legal pack: MSA, terms of service, privacy notice, DPA, AUP, SLA schedule", 200000, 300000, 450000, 1.0, "M2"),
    ("Y-04", "Hardware security keys for every team member (2 per person)", 60000 * HEAD / 67, 5000 * HEAD, 7000 * HEAD, 1.0, "M0"),
    ("Y-05", "Background verification of team members", 1500 * HEAD, 2000 * HEAD, 3000 * HEAD, 1.0, "M0"),
    ("Y-06", "Load-test and DR-drill burst infrastructure", 50000, 100000, 200000, 1.0, "M4"),
    ("Y-07", "Telephony numbers and toll-free/virtual number set-up per launch country", 30000, 50000, 100000, 1.0, "M3"),
    ("Y-08", "Trademark filing for the product name (India; EU optional)", 10000, 20000, 60000, 1.0, "M1"),
    ("Y-09", "Go-live readiness: production cut-over rehearsal, smoke-test window, launch-day war room", 100000, 150000, 250000, 1.0, "M4"),
]
EXT_C = sum(x[4] for x in S.EXTERNAL) * 1e5
EXT_DURING = sum(x[4] * TIMING[x[0]][0] for x in S.EXTERNAL) * 1e5
EXT_AFTER = EXT_C - EXT_DURING
EXTRA_C = sum(y[3] for y in EXTRA_ONE)

# ------------------------------------------------------------------ build cost roll-up (Table 1)
CONT = 0.15 * (LABOUR + AGENT_API)
RESERVE = 0.10 * LAB_BUILD
BUILD_CORE = LABOUR + AGENT_API + SUBS_TOT + MOB_SUBS + PROD_EARLY_TOT + CONT
BUILD_ALL = BUILD_CORE + RESERVE + EXT_DURING + EXTRA_C

# ------------------------------------------------------------------ after the build (Table 4)
HYPER = 20 * 9500 * 21                     # 20 core people for 4 weeks at the blended rate
SUSTAIN = [  # (option, FTE, ₹/month low, central, high, note)
    ("A (recommended)", "10 FTE: 1 lead, 4 backend, 2 frontend, 1 AI, 1 SRE, 1 QA", 1100000, 1375000, 1650000, "Matches the Part 11.20 sustain team (B-S33); 39 + 24 services, 24×7 second line"),
    ("B (lean)", "4 FTE: 1 lead, 2 full-stack, 1 SRE", 450000, 550000, 650000, "Bug fixes and small changes only; feature work slows sharply"),
    ("C (solo retainer)", "1 builder", 150000, 150000, 150000, "Not adequate for this scope after a team build; listed for completeness"),
]
SUSTAIN_TOOLS = [  # (tool, $/unit, qty)
    ("Claude Max 20x (sustain engineers)", 200, 9), ("Claude Team Standard (product, GRC)", 30, 3),
    ("Claude API: CI review and evaluation judge", 1000, 2), ("GitHub Enterprise Cloud", 21, 12),
    ("GitHub Advanced Security", 49, 10), ("Jira + Confluence", 15, 12), ("Slack Pro", 8.75, 12),
    ("Google Workspace Business Standard", 14, 12), ("1Password Business", 8, 12), ("Figma (1 full + 3 dev seats)", 130, 1),
    ("BrowserStack Automate", 375, 1), ("Sentry Business (prod usage is in B-S01/B-S07)", 80, 1),
    ("Compliance automation (Vanta or Drata)", 1000, 1), ("Grafana k6 Cloud (quarterly performance runs, averaged)", 100, 1),
]
SUSTAIN_TOOLS_M = sum(t[1] * t[2] for t in SUSTAIN_TOOLS) * FX
RUN = S.RUNNING
RUN_M = [sum(b[3 + i] for b in RUN) for i in range(3)]
INS_RENEW_M = 600000 / 12


def after_month(i, opt=0):
    return RUN_M[i] + SUSTAIN[opt][2 + i] + SUSTAIN_TOOLS_M + INS_RENEW_M


# ------------------------------------------------------------------ month-by-month during the build (Table 3)
MONTH_COLS = ["M0 (mobilisation, 2 weeks)", "M1", "M2", "M3", "M4 (go-live)"]


def month_split():
    rows = []
    lab = [LAB_MOB] + [LAB_BUILD / 4] * 4
    rows.append(("Team labour (§19.2.2)", lab))
    rows.append(("AI agent API: background agent fleet", [0] + [AGENT_API / 4] * 4))
    sub_m = [0] * 5
    for s in SUBS:
        start = 5 - s[7]                       # tools active in the last s[7] months
        for m in range(start, 5):
            sub_m[m] += s[5] * s[6] * FX
    # mobilisation: core seats only
    sub_m[0] = MOB_SUBS
    rows.append(("AI tools, engineering tools and non-prod platforms (§19.3)", sub_m))
    pe = [0, 0, 0, 0, 0]
    for p in PROD_EARLY:
        for m in range(5 - p[3], 5):
            pe[m] += p[2]
    rows.append(("Production environments provisioned before go-live", pe))
    tp = [0] * 5
    for x in S.EXTERNAL:
        share, when = TIMING[x[0]]
        amt = x[4] * 1e5 * share
        months = [int(c) for c in when.replace("–", " ").replace("M", " ").split() if c.isdigit() and int(c) <= 4] or [4]
        months = list(range(months[0], months[-1] + 1))
        for m in months:
            tp[m] += amt / len(months)
    rows.append(("Third-party items paid during the build (§19.4)", tp))
    ex = [0] * 5
    for y in EXTRA_ONE:
        m = int(y[6][1])
        ex[m] += y[3]
    rows.append(("Other one-time items (§19.4.2)", ex))
    cont = [0.15 * (rows[0][1][i] + rows[1][1][i]) for i in range(5)]
    rows.append(("Contingency 15% of labour and agent API", cont))
    rows.append(("Management reserve 10% of build labour (schedule compression)", [0] + [RESERVE / 4] * 4))
    return rows


MONTHLY = month_split()
MONTHLY_TOT = [sum(r[1][i] for r in MONTHLY) for i in range(5)]


# ------------------------------------------------------------------ formatting helpers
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


def inr(x):
    return "₹" + ind(x)


def cr(x):
    return f"₹{x / 1e7:,.2f} Cr"


def lakh(x):
    return f"₹{x / 1e5:,.2f} L"


def usd(x):
    v = x / FX
    return f"${v / 1e6:,.2f} M" if v >= 1e6 else f"${v:,.0f}"


def tbl(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "|".join(["---"] * len(head)) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out) + "\n"


# ------------------------------------------------------------------ technology, languages, skills (names only)
TECH = [
    ("Frontend: Website and tenant portal", "React 18, TypeScript, Vite, React Router, TanStack Query, Zod, design tokens, component library, ICU MessageFormat, CSS logical properties (RTL), responsive layouts, Storybook"),
    ("Frontend: Admin Command Centre", "React 18, TypeScript, Vite, data grids, charts, role-aware navigation, OIDC + PKCE via BFF"),
    ("Backend: API and services", "Python 3.12, Django 5, Django REST Framework, OpenAPI 3.1, BFF, Celery, Celery Beat, transactional outbox, Policy Decision Point, idempotency keys, signed webhooks"),
    ("Data", "PostgreSQL 15 (Supabase), Row-Level Security, pgvector, PL/pgSQL, SQL views and materialised views, migrations (schema.sql), PITR/WAL archiving"),
    ("Cache, queues, files", "Valkey, Amazon S3, Amazon SES"),
    ("AI and LLM", "Claude Sonnet (primary) and Haiku via provider-neutral model registry, model gateway, tool registry, prompt registry, RAG (chunking, embeddings, pgvector retrieval, reranking, citations), evaluation harness (111 suites), LLM-as-judge, HITL queues, guardrails"),
    ("Voice and messaging", "CPaaS voice and SMS/RCS, ASR, TTS, realtime voice, call recording, WhatsApp Business Cloud API, DLT templates"),
    ("Payments and commerce", "Licensed payment service provider APIs, mandates, signed agent identity, verifiable credentials, reconciliation"),
    ("Identity and security", "OIDC, OAuth 2.0, SAML 2.0, SCIM 2.0, JWT, RBAC/custom roles, AWS KMS, Secrets Manager, WAF, CodeQL, secret scanning, OWASP ZAP"),
    ("Infrastructure and DevOps", "Vercel, Supabase, AWS (ECS, EKS, S3, SES, CloudWatch, KMS), Docker, Helm, Terraform/OpenTofu, GitHub Actions, OpenTelemetry, Sentry, Grafana, PagerDuty, Statuspage"),
    ("Testing", "pytest, Playwright, Gherkin/behave, k6, axe-core, combinatorial (pairwise/3-way) generators, contract tests (OpenAPI), Chromatic, BrowserStack"),
    ("Compliance", "Evidence collectors, policy-as-code, Vanta/Drata, SOC 2, ISO 27001/27701/42001, DPDP, GDPR, EU AI Act, rule packs (YAML/JSON)"),
    ("Documentation", "Markdown, OpenAPI docs, developer portal, runbooks"),
]
LANGS = "TypeScript, JavaScript, Python, SQL, PL/pgSQL, HTML, CSS, HCL (Terraform), YAML, JSON, Bash, Gherkin, Markdown"
SKILLS = ("Product ownership, business analysis, UX/UI design, accessibility, localisation, solution architecture, backend engineering, frontend engineering, "
          "API design, data modelling, RLS security, LLM/agent engineering, RAG, prompt engineering, AI evaluation, voice AI, payments engineering, "
          "integration engineering, DevOps/SRE, infrastructure as code, observability, application security, penetration-test management, QA automation, "
          "performance testing, DR engineering, GRC/compliance, technical writing, delivery management")

FEAS = [
    ("Engineering of all 12 releases (R0–R4, INV-R1/R2, A1–A4)", "Yes, with the team in §19.2", "Requires every squad staffed on Day 1 and the AI agent fleet at the calibrated rate"),
    ("Go-live in India (Mumbai) and EU", "Yes", "Both stacks built in parallel; DR drill and pen test in M4"),
    ("Four further regional stamps (UK, ME, APAC, US)", "Built and validated; live only when counsel signs each market", "X-19 counsel work starts M2"),
    ("Counsel sign-off of all rule packs", "Most within 4 months", "Capabilities stay switched off per jurisdiction until each pack is signed (DEC-779…783)"),
    ("SOC 2 Type I report", "Yes, point-in-time at go-live", "Needs compliance automation (S24) from M1"),
    ("SOC 2 Type II report", "No: needs a 3–12-month observation period after go-live", "Audit cost is in the running line B-S15"),
    ("ISO 27001 certificate", "Stage 1 in M4; certificate months 7–9", "40% of X-15 in the build, 60% after"),
    ("ISO 27701 and ISO 42001", "No: months 10–14", "X-18 is paid after go-live"),
    ("Securities activation of the investment product", "Built; live only after securities counsel sign-off", "X-12, X-13"),
]


def build_md():
    L = []
    A = L.append
    A("\n\n# Part B: 4-month end-to-end build, from inception to live in production\n")
    A("## 19. 4-month build: plan and assumptions\n")
    A(f"Parts 1–18 above are the solo cost breakdown v1.1, unchanged. Part B prices the same full V12 scope, **every item in Parts 3 and 8**, delivered **end to end in 4 months**, from inception to live in production, starting Mon 7 Dec 2026 with go-live at the end of month 4 (early April 2027).\n")
    A(f"**A solo builder cannot do this in 4 months.** The scope needs {SOLO_PD:,.0f} AI-assisted builder-days; 4 months give one person {WD} days. A 4-month build needs a team of **{HEAD} people** working in parallel squads, every engineer with Claude Code and a shared AI agent fleet. You become the product owner-in-chief.\n")
    A("### 19.1 Effort and capacity\n")
    A(tbl(["Measure", "Value", "How it is derived"], [
        ["Traditional effort (Part 11.20, central)", f"{TRAD:,} pd", "After de-duplication"],
        ["AI-assisted solo effort (v1.1 Recommended)", f"{SOLO_PD:,.0f} pd", "§4 method"],
        ["Add back the solo-coordination saving", f"+{SOLO_SAVING_BACK:,.0f} pd", "4% of traditional effort does not apply to a team"],
        ["Add large-team coordination and schedule compression", f"+{COMPRESSION * 100:.0f}%", "Hand-offs, integration, parallel-squad overhead"],
        ["**Effort to deliver in 4 months**", f"**{REQ_PD:,.0f} pd**", ""],
        ["Working days available", f"{WD} (+ {MOB} mobilisation days)", "21 per month × 4"],
        ["Team size", f"**{HEAD} people**", "§19.2.1"],
        ["Delivery capacity of the team", f"{CAP_PD:,.0f} pd", f"Σ people × delivery share × {WD}; buffer {CAP_PD / REQ_PD * 100 - 100:.0f}%"],
        ["AI agent person-days (background agents)", f"{AGENT_PD:,.0f}", f"At ${S.USD_PD:,.2f} per agent person-day"],
    ]))
    A("### 19.1.1 Month plan\n")
    A(tbl(["Month", "Main work", "Exit gate"], [
        ["M0 (2 weeks before Day 1)", "Hire and onboard; architecture baseline; repos, IaC, environments; backlog of 1,191 stories sliced into 12 squads", "Every squad staffed; CI green on the skeleton"],
        ["M1", "R0 foundation; identity, tenancy, RLS, PDP, outbox, model gateway; design system; first services; counsel engagement", "R0 gate; SOC 2 controls mapped"],
        ["M2", "R1 core + SSO/SCIM + developer platform; 39-service catalogue build; mandates/payments/voice engines; INV services; EU stack", "R1 feature-complete; SOC 2 readiness"],
        ["M3", "R2-A/R2-B, INV-R1/R2, A1–A4 feature completion; regional stamps; rule-pack wiring; SIT", "Feature freeze; SIT pass; pen tests booked"],
        ["M4", "SIT/UAT, performance and soak, DR drill (RPO 15 min, RTO 120 min), pen tests, accessibility audit, SOC 2 Type I, cut-over, go-live", "Go/no-go; live in production IN + EU"],
    ]))

    # ---------------- TABLE 1
    A("## 20. Table 1: Build cost estimate (4-month end-to-end build)\n")
    A("### 20.1 Build cost summary\n")
    t1 = [
        ["1.1", "Team labour, 4 build months", f"{HEAD} people × day rates × {WD} days (§20.2)", inr(LAB_BUILD), usd(LAB_BUILD)],
        ["1.2", "Mobilisation labour, 2 weeks before Day 1", f"Core roles × {MOB} days (§20.2)", inr(LAB_MOB), usd(LAB_MOB)],
        ["1.3", "AI agent API (background agent fleet)", f"{AGENT_PD:,.0f} agent person-days × ${S.USD_PD:,.2f}", inr(AGENT_API), usd(AGENT_API)],
        ["1.4", "AI tools subscriptions during the build", "Table 2, AI tools", inr(SUBS_BY_CAT["AI tools"]), usd(SUBS_BY_CAT["AI tools"])],
        ["1.5", "Engineering, design, testing, observability and compliance tools", "Table 2", inr(SUBS_TOT - SUBS_BY_CAT["AI tools"] - SUBS_BY_CAT["Platform (non-prod)"]), usd(SUBS_TOT - SUBS_BY_CAT["AI tools"] - SUBS_BY_CAT["Platform (non-prod)"])],
        ["1.6", "Non-production platforms: Vercel, Supabase, AWS (IN, EU), EKS, regional stamps, CPaaS sandboxes", "Table 2", inr(SUBS_BY_CAT["Platform (non-prod)"]), usd(SUBS_BY_CAT["Platform (non-prod)"])],
        ["1.6a", "Tool seats during the 2-week mobilisation (18 core people)", "Claude Max, Claude Team, GitHub, Jira, Workspace, Slack, 1Password", inr(MOB_SUBS), usd(MOB_SUBS)],
        ["1.7", "Production environments provisioned before go-live", "§21.3", inr(PROD_EARLY_TOT), usd(PROD_EARLY_TOT)],
        ["1.8", "Contingency 15% of labour and agent API", "", inr(CONT), usd(CONT)],
        ["", "**Build cost (engineering)**", "1.1–1.8", f"**{inr(BUILD_CORE)}**", f"**{usd(BUILD_CORE)}**"],
        ["1.9", "Management reserve 10% of build labour (schedule compression risk)", "Released only by change control", inr(RESERVE), usd(RESERVE)],
        ["1.10", "Third-party one-time items paid during the build", "§22.1 (counsel, pen tests, SOC 2 Type I, DPIA, translation…)", inr(EXT_DURING), usd(EXT_DURING)],
        ["1.11", "Other one-time items (insurance, accessibility audit, legal pack, keys, BGV, DR burst, numbers, trademark, launch)", "§22.2", inr(EXTRA_C), usd(EXTRA_C)],
        ["", "**Total build cost, 4 months, excl. GST**", "1.1–1.11", f"**{inr(BUILD_ALL)}**", f"**{usd(BUILD_ALL)}**"],
        ["", "GST 18%", "", inr(BUILD_ALL * GST), usd(BUILD_ALL * GST)],
        ["", "**Total build cost incl. GST**", "", f"**{inr(BUILD_ALL * (1 + GST))}**", f"**{usd(BUILD_ALL * (1 + GST))}**"],
        ["", "Third-party items paid after go-live (ISO certificates)", "§22.1, not in the build total", inr(EXT_AFTER), usd(EXT_AFTER)],
    ]
    A(tbl(["#", "Build cost element", "Basis", "₹", "USD"], t1))
    A(f"In crore: engineering build {cr(BUILD_CORE)}; total build {cr(BUILD_ALL)} excl. GST ({cr(BUILD_ALL * (1 + GST))} incl. GST).\n")
    A("### 20.2 Team, rates and labour\n")
    rows = []
    for t in TEAM:
        rows.append([t[0], t[1], t[5], t[2], inr(t[3]), f"{t[4] * 100:.0f}%", f"{t[2] * t[4] * WD:,.0f}", t[6], inr(t[2] * t[3] * WD), inr(t[6] * t[3] * MOB), inr(t[2] * t[3] * WD + t[6] * t[3] * MOB)])
    rows.append(["", "**Total**", "", f"**{HEAD}**", "", "", f"**{CAP_PD:,.0f}**", f"**{sum(t[6] for t in TEAM)}**", f"**{inr(LAB_BUILD)}**", f"**{inr(LAB_MOB)}**", f"**{inr(LABOUR)}**"])
    A(tbl(["#", "Role", "Area", "People", "₹/day", "Delivery share", "Delivery pd", "Mobilised", f"Labour {WD} days", f"Mobilisation {MOB} days", "Labour total"], rows))
    A("Day rates are Indian contract market rates for senior AI-fluent practitioners, December 2026. Your own role is priced at the solo builder rate.\n")
    A("### 20.3 Build cost by release (allocation of engineering build cost by effort share)\n")
    rows = []
    for r in PLAN:
        sh = r["pd"] / SOLO_PD
        rows.append([r["id"], r["name"], f"{r['trad']:,.0f}", f"{sh * REQ_PD:,.0f}", f"{sh * 100:.1f}%", inr(sh * BUILD_CORE), usd(sh * BUILD_CORE)])
    rows.append(["**Total**", "", f"**{TRAD:,}**", f"**{REQ_PD:,.0f}**", "**100%**", f"**{inr(BUILD_CORE)}**", f"**{usd(BUILD_CORE)}**"])
    A(tbl(["Release", "Content", "Traditional pd", "4-month team pd", "Share", "Engineering build ₹", "USD"], rows))
    A("### 20.4 Build cost by item type (same allocation as the itemised register in Part 8)\n")
    A("Every item of the itemised register (§8) carries the same share of the 4-month engineering build cost as its share of the solo build cost. "
      f"Multiply any item's solo build cost in §8 by **{BUILD_CORE / 34354539:.3f}** to get its 4-month build cost. The Excel file applies this factor to every item.\n")

    # ---------------- TABLE 2
    A("## 21. Table 2: Subscriptions: AI tools and every other tool and platform\n")
    A(f"Prices are list prices in USD (₹{FX:.0f} = $1), monthly billing. Seats follow the team in §20.2: {N_MAX} Claude Max seats (every engineer, designer, architect, tech lead and the second reviewer), {N_TEAMSEAT} Claude Team seats (other roles), {N_ENG} engineering committers, {HEAD} users.\n")
    A("### 21.1 During the build (4 months)\n")
    rows = []
    for s in SUBS:
        mth = s[5] * s[6] * FX
        rows.append([s[0], s[1], s[2], s[3], s[4], f"${s[5]:,.2f}", s[6], f"${s[5] * s[6]:,.0f}", inr(mth), s[7], inr(subs_total(s))])
    rows.append(["", "", "**Total during the build**", "", "", "", "", "", "", "", f"**{inr(SUBS_TOT)}**"])
    A(tbl(["#", "Category", "Tool / platform", "What it is used for", "Unit", "$/unit/month", "Units", "$/month", "₹/month", "Months", "₹ total"], rows))
    A(tbl(["Category", "₹ total (4 months)", "USD"], [[k, inr(v), usd(v)] for k, v in SUBS_BY_CAT.items()] + [["**Total**", f"**{inr(SUBS_TOT)}**", f"**{usd(SUBS_TOT)}**"]]))
    A("### 21.2 Production subscriptions and usage after go-live (per month)\n")
    A("These are the 32 running lines of §9.2, each starting at go-live in month 5 because every release goes live together.\n")
    rows = [[b[0], b[1], inr(b[3]), inr(b[4]), inr(b[5]), inr(b[4] * 12)] for b in RUN]
    rows.append(["", "**Total per month**", f"**{inr(RUN_M[0])}**", f"**{inr(RUN_M[1])}**", f"**{inr(RUN_M[2])}**", f"**{inr(RUN_M[1] * 12)}**"])
    A(tbl(["#", "Production line (provider / what it pays for)", "₹/month low", "₹/month central", "₹/month high", "₹/year central"], rows))
    A("The base line B-S01 itemised (DEC-421/422, monthly ₹ low–high before contingency):\n")
    import model as M
    A(tbl(["#", "Category", "Item", "Pricing", "₹/month low", "₹/month high"], [[r[0], r[1], r[2], r[3], inr(r[4]), inr(r[5])] for r in M.LEDGER_B]))
    A("### 21.3 Production provisioned before go-live\n")
    A(tbl(["#", "Line", "₹/month", "Months before go-live", "₹ total"], [[p[0], p[1], inr(p[2]), p[3], inr(p[2] * p[3])] for p in PROD_EARLY] + [["", "**Total**", "", "", f"**{inr(PROD_EARLY_TOT)}**"]]))
    A("### 21.4 Tools for the sustain team after go-live (per month)\n")
    A(tbl(["Tool", "$/unit", "Units", "₹/month"], [[t[0], f"${t[1]:,.2f}", t[2], inr(t[1] * t[2] * FX)] for t in SUSTAIN_TOOLS] + [["**Total**", "", "", f"**{inr(SUSTAIN_TOOLS_M)}**"]]))

    # ---------------- TABLE 3
    A("## 22. Table 3: Cost estimates during the build of the application\n")
    A("### 22.0 Month by month\n")
    rows = [[r[0]] + [inr(v) for v in r[1]] + [f"**{inr(sum(r[1]))}**"] for r in MONTHLY]
    rows.append(["**Total per month**"] + [f"**{inr(v)}**" for v in MONTHLY_TOT] + [f"**{inr(sum(MONTHLY_TOT))}**"])
    rows.append(["Cumulative"] + [inr(sum(MONTHLY_TOT[:i + 1])) for i in range(5)] + [""])
    A(tbl(["Cost line"] + MONTH_COLS + ["Total"], rows))
    A(f"The month-by-month total equals Table 1 ({inr(BUILD_ALL)}). Peak cash month: {MONTH_COLS[MONTHLY_TOT.index(max(MONTHLY_TOT))]} at {inr(max(MONTHLY_TOT))}.\n")
    A("### 22.1 Third-party one-time items: when they are paid\n")
    rows = []
    for x in S.EXTERNAL:
        share, when = TIMING[x[0]]
        rows.append([x[0], x[1], x[2], inr(x[3] * 1e5), inr(x[4] * 1e5), inr(x[5] * 1e5), when, inr(x[4] * 1e5 * share), inr(x[4] * 1e5 * (1 - share))])
    rows.append(["", "**Total**", "", inr(sum(x[3] for x in S.EXTERNAL) * 1e5), f"**{inr(EXT_C)}**", inr(sum(x[5] for x in S.EXTERNAL) * 1e5), "", f"**{inr(EXT_DURING)}**", f"**{inr(EXT_AFTER)}**"])
    A(tbl(["#", "Item", "Release", "₹ low", "₹ central", "₹ high", "When", "Paid during build", "Paid after go-live"], rows))
    A("### 22.2 Other one-time items not in the blueprint's third-party list\n")
    A(tbl(["#", "Item", "₹ low", "₹ central", "₹ high", "When"], [[y[0], y[1], inr(y[2]), inr(y[3]), inr(y[4]), y[6]] for y in EXTRA_ONE]
          + [["", "**Total**", inr(sum(y[2] for y in EXTRA_ONE)), f"**{inr(EXTRA_C)}**", inr(sum(y[4] for y in EXTRA_ONE)), ""]]))
    A("### 22.3 What can and cannot finish inside 4 months\n")
    A(tbl(["Item", "Within 4 months?", "Note"], FEAS))

    # ---------------- TABLE 4
    A("## 23. Table 4: Cost after the build, to sustain usage\n")
    A("### 23.1 Monthly cost after go-live\n")
    rows = [
        ["Production running lines (32, §21.2)", inr(RUN_M[0]), inr(RUN_M[1]), inr(RUN_M[2])],
        ["Sustain team option A, 10 FTE (recommended)", inr(SUSTAIN[0][2]), inr(SUSTAIN[0][3]), inr(SUSTAIN[0][4])],
        ["Sustain-team tools (§21.4)", inr(SUSTAIN_TOOLS_M), inr(SUSTAIN_TOOLS_M), inr(SUSTAIN_TOOLS_M)],
        ["Insurance renewal (annual, per month)", inr(INS_RENEW_M), inr(INS_RENEW_M), inr(INS_RENEW_M)],
        ["**Total per month (option A)**", f"**{inr(after_month(0))}**", f"**{inr(after_month(1))}**", f"**{inr(after_month(2))}**"],
        ["Total per month incl. GST", inr(after_month(0) * 1.18), inr(after_month(1) * 1.18), inr(after_month(2) * 1.18)],
    ]
    A(tbl(["Cost line", "Low", "Central", "High"], rows))
    A("### 23.2 Sustain team options\n")
    A(tbl(["Option", "Team", "₹/month low", "₹/month central", "₹/month high", "Note"], [[o[0], o[1], inr(o[2]), inr(o[3]), inr(o[4]), o[5]] for o in SUSTAIN]))
    A("### 23.3 One-off costs right after go-live\n")
    A(tbl(["Item", "₹", "When"], [
        ["Hypercare: 20 core people for 4 weeks", inr(HYPER), "Month 5"],
        ["ISO 27001 Stage 2 audit and certificate (60% of X-15)", inr(0.6 * 14e5), "Months 7–9"],
        ["ISO 27701 and ISO 42001 certification (X-18)", inr(20e5), "Months 10–14"],
        ["**Total**", f"**{inr(HYPER + EXT_AFTER)}**", ""],
    ]))
    A("### 23.4 Years 1–3 after go-live (central, option A)\n")
    y1 = after_month(1) * 12 + HYPER + EXT_AFTER
    A(tbl(["Period", "Running lines", "Sustain team", "Tools + insurance", "One-offs", "**Total**", "Incl. GST"], [
        ["Year 1", inr(RUN_M[1] * 12), inr(SUSTAIN[0][3] * 12), inr((SUSTAIN_TOOLS_M + INS_RENEW_M) * 12), inr(HYPER + EXT_AFTER), f"**{inr(y1)}**", inr(y1 * 1.18)],
        ["Year 2", inr(RUN_M[1] * 12), inr(SUSTAIN[0][3] * 12), inr((SUSTAIN_TOOLS_M + INS_RENEW_M) * 12), "—", f"**{inr(after_month(1) * 12)}**", inr(after_month(1) * 12 * 1.18)],
        ["Year 3", inr(RUN_M[1] * 12), inr(SUSTAIN[0][3] * 12), inr((SUSTAIN_TOOLS_M + INS_RENEW_M) * 12), "—", f"**{inr(after_month(1) * 12)}**", inr(after_month(1) * 12 * 1.18)],
    ]))
    A("Customer-usage costs above the pilot volumes (AI tokens, messages, voice minutes, KYC checks) scale per tenant; see the unit economics in §10 and price them into the plans.\n")
    A("### 23.5 Ways to lower the cost after go-live\n")
    A("- Switch on 24×7 NOC/SOC (B-S14), the Enterprise topology (B-S16) and the SOC 2 Type II audit (B-S15) when the first Enterprise contract needs them.\n"
      "- Start voice minutes (B-S18/19) and investment KYC/counsel (B-S20/21) per market when the first paying customer goes live there.\n"
      "- Keep the four further regions (B-S27) dormant until a customer requires local residency.\n")

    # ---------------- grand summary and tech
    A("## 24. 4-month build: grand summary\n")
    A(tbl(["", "₹", "USD", "₹ incl. GST"], [
        ["Build cost (engineering): team, AI, tools, platforms, contingency", inr(BUILD_CORE), usd(BUILD_CORE), inr(BUILD_CORE * 1.18)],
        ["Management reserve", inr(RESERVE), usd(RESERVE), inr(RESERVE * 1.18)],
        ["Third-party and other one-time items during the build", inr(EXT_DURING + EXTRA_C), usd(EXT_DURING + EXTRA_C), inr((EXT_DURING + EXTRA_C) * 1.18)],
        ["**Total to go live in 4 months**", f"**{inr(BUILD_ALL)}**", f"**{usd(BUILD_ALL)}**", f"**{inr(BUILD_ALL * 1.18)}**"],
        ["Running after go-live, per month (option A)", inr(after_month(1)), usd(after_month(1)), inr(after_month(1) * 1.18)],
        ["Year 1 after go-live", inr(y1), usd(y1), inr(y1 * 1.18)],
        ["For comparison: solo build (14.6 years)", inr(34354539 + EXT_C + 0.49e7 + 0.21e7), usd(34354539 + EXT_C + 0.7e7), ""],
    ]))
    A("## 25. Technology, languages and skills\n")
    A(tbl(["Area", "Technology"], TECH))
    A(f"**Coding languages:** {LANGS}.\n")
    A(f"**Skills:** {SKILLS}.\n")
    return "\n".join(L) + "\n"


def date_at(months):
    import datetime as dt
    return (dt.date(2026, 12, 7) + dt.timedelta(days=months * 30.44)).strftime("%b %Y")


def part_c():
    txt = F.md(inr, cr, lakh, usd, tbl, date_at)
    y1 = after_month(1) * 12 + HYPER + EXT_AFTER
    txt += tbl(["", "4-month team build", "Fastest solo build"], [
        ["Calendar to live in production", f"4 months (+2 weeks mobilisation), {WD} working days", f"{F.PD:,.0f} working days ({F.MONTHS:.1f} months, {F.MONTHS / 12:.1f} years)"],
        ["People", f"{HEAD}", "1 builder + 1 part-time second reviewer"],
        ["Build cost excl. GST", inr(BUILD_ALL), inr(F.BUILD_ALL)],
        ["of which engineering / builder fee", inr(BUILD_CORE), inr(F.FEE)],
        ["Third-party and other one-time", inr(EXT_DURING + EXTRA_C), inr(F.EXT[1] + F.ONE_EXTRA_T)],
        ["Running during the build", "Production provisioned 2 months before go-live (in build cost)", f"{inr(F.RUN_DEFER)} deferred / {inr(F.RUN_GOLIVE)} at each go-live"],
        ["Running after go-live, per month", inr(after_month(1)) + " (10-FTE sustain team)", inr(F.AFTER_M[1]) + " (solo retainer)"],
        ["Revenue can start", "Month 5", "After R1 go-live (" + date_at(F.END["R1"]) + ") if sold in phases"],
    ])
    txt += "\n**Status: cost breakdown v1.2 (solo itemised + 4-month team build + fastest solo build) complete.**\n"
    return txt


def write_xlsx(path):
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.utils import get_column_letter
    shutil.copy(V11_XLSX, path)
    wb = openpyxl.load_workbook(path)
    HF = Font(bold=True, color="FFFFFF"); HFILL = PatternFill("solid", fgColor="0B3D66"); B = Font(bold=True)
    RUP = '"₹"#,##,##0'; USDF = '"$"#,##0.00'

    def sheet(title, head, rows, money_cols=(), usd_cols=(), widths=None, index=None):
        ws = wb.create_sheet(title, index) if index is not None else wb.create_sheet(title)
        ws.append(head)
        for c in ws[1]:
            c.font = HF; c.fill = HFILL; c.alignment = Alignment(wrap_text=True, vertical="top")
        for r in rows:
            ws.append(r)
        for col in money_cols:
            for row in ws.iter_rows(min_row=2, min_col=col, max_col=col):
                for c in row:
                    c.number_format = RUP
        for col in usd_cols:
            for row in ws.iter_rows(min_row=2, min_col=col, max_col=col):
                for c in row:
                    c.number_format = USDF
        ws.freeze_panes = "A2"
        ws.auto_filter.ref = ws.dimensions
        for i, w in enumerate(widths or [], 1):
            ws.column_dimensions[get_column_letter(i)].width = w
        return ws

    # Team
    rows = []
    for i, t in enumerate(TEAM, 2):
        rows.append([t[0], t[1], t[5], t[2], t[3], t[4], f"=D{i}*F{i}*{WD}", t[6], f"=D{i}*E{i}*{WD}", f"=H{i}*E{i}*{MOB}", f"=I{i}+J{i}"])
    n = len(TEAM) + 1
    rows.append(["", "TOTAL", "", f"=SUM(D2:D{n})", "", "", f"=SUM(G2:G{n})", f"=SUM(H2:H{n})", f"=SUM(I2:I{n})", f"=SUM(J2:J{n})", f"=SUM(K2:K{n})"])
    ws = sheet("4M Team", ["#", "Role", "Area", "People", "₹/day", "Delivery share", "Delivery pd", "Mobilised", f"Labour {WD} days", f"Mobilisation {MOB} days", "Labour total"], rows, (5, 9, 10, 11), widths=[6, 60, 14, 8, 10, 10, 12, 10, 16, 16, 16])
    # Subscriptions
    rows = []
    for i, s in enumerate(SUBS, 2):
        rows.append([s[0], s[1], s[2], s[3], s[4], s[5], s[6], f"=F{i}*G{i}", f"=H{i}*{FX}", s[7], f"=I{i}*J{i}"])
    n = len(SUBS) + 1
    rows.append(["", "", "TOTAL DURING BUILD", "", "", "", "", f"=SUM(H2:H{n})", f"=SUM(I2:I{n})", "", f"=SUM(K2:K{n})"])
    sheet("4M Subscriptions Build", ["#", "Category", "Tool / platform", "Used for", "Unit", "$/unit/month", "Units", "$/month", "₹/month", "Months", "₹ total"], rows, (9, 11), (6, 8), [6, 18, 50, 55, 14, 12, 8, 12, 14, 8, 16])
    rows = [[b[0], b[1], b[2], b[3], b[4], b[5], f"=E{i}*12"] for i, b in enumerate(RUN, 2)]
    n = len(RUN) + 1
    rows.append(["", "TOTAL PER MONTH", "", f"=SUM(D2:D{n})", f"=SUM(E2:E{n})", f"=SUM(F2:F{n})", f"=SUM(G2:G{n})"])
    sheet("4M Production Subs", ["#", "Production line", "Starts at (solo plan)", "₹/month low", "₹/month central", "₹/month high", "₹/year central"], rows, (4, 5, 6, 7), widths=[8, 75, 12, 14, 14, 14, 16])
    import model as M
    sheet("4M B-S01 Itemised", ["#", "Category", "Item", "Pricing", "₹/month low", "₹/month high"], [list(r[:6]) for r in M.LEDGER_B], (5, 6), widths=[8, 12, 90, 24, 14, 14])
    rows = [[t[0], t[1], t[2], f"=B{i}*C{i}*{FX}"] for i, t in enumerate(SUSTAIN_TOOLS, 2)]
    rows.append(["TOTAL PER MONTH", "", "", f"=SUM(D2:D{len(SUSTAIN_TOOLS) + 1})"])
    sheet("4M Sustain Tools", ["Tool", "$/unit", "Units", "₹/month"], rows, (4,), (2,), [55, 10, 8, 14])
    # During build monthly
    rows = [[r[0]] + [round(v) for v in r[1]] + [f"=SUM(B{i}:F{i})"] for i, r in enumerate(MONTHLY, 2)]
    n = len(MONTHLY) + 1
    rows.append(["TOTAL PER MONTH"] + [f"=SUM({c}2:{c}{n})" for c in "BCDEFG"])
    sheet("4M During Build", ["Cost line"] + MONTH_COLS + ["Total"], rows, (2, 3, 4, 5, 6, 7), widths=[60, 18, 16, 16, 16, 18, 18])
    rows = []
    for i, x in enumerate(S.EXTERNAL, 2):
        share, when = TIMING[x[0]]
        rows.append([x[0], x[1], x[2], x[3] * 1e5, x[4] * 1e5, x[5] * 1e5, when, share, f"=E{i}*H{i}", f"=E{i}-I{i}"])
    n = len(S.EXTERNAL) + 1
    rows.append(["", "TOTAL", "", f"=SUM(D2:D{n})", f"=SUM(E2:E{n})", f"=SUM(F2:F{n})", "", "", f"=SUM(I2:I{n})", f"=SUM(J2:J{n})"])
    sheet("4M Third-party", ["#", "Item", "Release", "₹ low", "₹ central", "₹ high", "When", "Share during build", "Paid during build", "Paid after go-live"], rows, (4, 5, 6, 9, 10), widths=[7, 70, 9, 14, 14, 14, 40, 10, 16, 16])
    rows = [[y[0], y[1], y[2], y[3], y[4], y[6]] for y in EXTRA_ONE]
    rows.append(["", "TOTAL", f"=SUM(C2:C{len(EXTRA_ONE) + 1})", f"=SUM(D2:D{len(EXTRA_ONE) + 1})", f"=SUM(E2:E{len(EXTRA_ONE) + 1})", ""])
    sheet("4M Other One-time", ["#", "Item", "₹ low", "₹ central", "₹ high", "When"], rows, (3, 4, 5), widths=[7, 80, 14, 14, 14, 10])
    # After build
    rows = [["Production running lines (32)", RUN_M[0], RUN_M[1], RUN_M[2]]]
    rows += [[f"Sustain team option {o[0]}: {o[1]}", o[2], o[3], o[4]] for o in SUSTAIN]
    rows += [["Sustain-team tools", SUSTAIN_TOOLS_M, SUSTAIN_TOOLS_M, SUSTAIN_TOOLS_M], ["Insurance renewal per month", INS_RENEW_M, INS_RENEW_M, INS_RENEW_M],
             ["TOTAL PER MONTH (option A)", "=B2+B3+B6+B7", "=C2+C3+C6+C7", "=D2+D3+D6+D7"], ["Incl. GST 18%", "=B8*1.18", "=C8*1.18", "=D8*1.18"],
             ["Hypercare, month 5 (one-off)", HYPER, HYPER, HYPER], ["ISO certificates after go-live (one-off)", EXT_AFTER, EXT_AFTER, EXT_AFTER],
             ["YEAR 1 after go-live", "=B8*12+B10+B11", "=C8*12+C10+C11", "=D8*12+D10+D11"], ["YEAR 2 after go-live", "=B8*12", "=C8*12", "=D8*12"], ["YEAR 3 after go-live", "=B8*12", "=C8*12", "=D8*12"]]
    sheet("4M After Build", ["Cost line", "Low", "Central", "High"], rows, (2, 3, 4), widths=[80, 16, 16, 16])
    sheet("4M Feasibility", ["Item", "Within 4 months?", "Note"], [list(f) for f in FEAS], widths=[55, 50, 70])
    sheet("Tech Stack", ["Area", "Technology"], [list(t) for t in TECH] + [["Coding languages", LANGS], ["Skills", SKILLS]], widths=[35, 160])
    # Summary with links to the sheets
    T = "'4M Team'"; SB = "'4M Subscriptions Build'"; TP = "'4M Third-party'"; OT = "'4M Other One-time'"
    nt, ns, nx, no = len(TEAM) + 2, len(SUBS) + 2, len(S.EXTERNAL) + 2, len(EXTRA_ONE) + 2
    rows = [
        ["1.1 Team labour, 4 build months", f"={T}!I{nt}"],
        ["1.2 Mobilisation labour", f"={T}!J{nt}"],
        ["1.3 AI agent API (background agent fleet)", round(AGENT_API)],
        ["1.4–1.6 Subscriptions during the build (AI tools, engineering tools, non-prod platforms) incl. mobilisation seats", f"={SB}!K{ns}+{round(MOB_SUBS)}"],
        ["1.7 Production provisioned before go-live", PROD_EARLY_TOT],
        ["1.8 Contingency 15% of labour and agent API", "=0.15*(B2+B3+B4)"],
        ["BUILD COST (ENGINEERING)", "=SUM(B2:B7)"],
        ["1.9 Management reserve 10% of build labour", "=0.1*B2"],
        ["1.10 Third-party paid during the build", f"={TP}!I{nx}"],
        ["1.11 Other one-time items", f"={OT}!D{no}"],
        ["TOTAL BUILD COST, 4 MONTHS, EXCL. GST", "=B8+B9+B10+B11"],
        ["GST 18%", "=B12*0.18"],
        ["TOTAL BUILD COST INCL. GST", "=B12+B13"],
        ["Running after go-live per month (option A, central)", "='4M After Build'!C8"],
        ["Year 1 after go-live (central)", "='4M After Build'!C12"],
        ["Team size", f"={T}!D{nt}"],
        ["Effort to deliver in 4 months (pd)", round(REQ_PD)],
        ["Team delivery capacity (pd)", f"={T}!G{nt}"],
    ]
    ws = sheet("4M Build Summary", ["4-month end-to-end build (go-live end of month 4)", "₹ / value"], rows, (2,), widths=[90, 20], index=0)
    for r in (8, 12, 14):
        ws.cell(r, 1).font = B; ws.cell(r, 2).font = B
    for r in (17, 18, 19):
        ws.cell(r, 2).number_format = "#,##0"

    # Fastest solo
    rows = []
    for i, r in enumerate(F.PLAN, 2):
        seat = 200 * FX * r["months"]
        rows.append([r["id"], r["name"], round(r["pd"], 1), round(r["agent_pd"], 1), round(r["months"], 2), round(r["labour"]), round(r["tokens"]),
                     round(r["subs"] + seat), round(r["cont"]), f"=F{i}+G{i}+H{i}+I{i}",
                     round(sum(x[4] for x in S.EXTERNAL if x[2] == r["id"]) * 1e5)])
    n = len(F.PLAN) + 1
    rows.append(["TOTAL", ""] + [f"=SUM({c}2:{c}{n})" for c in "CDEFGHIJK"])
    sheet("Fastest Solo by Release", ["Release", "Content", "Builder-days", "Agent person-days", "Months", "Labour", "Agent API", "Subscriptions", "Contingency", "Builder fee", "Third-party (central)"],
          rows, (6, 7, 8, 9, 10, 11), widths=[9, 70, 12, 12, 9, 14, 14, 14, 14, 16, 16])
    rows = [[s_[0], s_[1], f"=B{i}*{FX}", round(F.MONTHS, 2), f"=C{i}*D{i}", s_[2]] for i, s_ in enumerate(F.SUBS, 2)]
    n = len(F.SUBS) + 1
    rows.append(["TOTAL", f"=SUM(B2:B{n})", f"=SUM(C2:C{n})", "", f"=SUM(E2:E{n})", ""])
    sheet("Fastest Solo Subscriptions", ["Tool", "$/month", "₹/month", "Months", "₹ total", "Used for"], rows, (3, 5), (2,), [55, 10, 12, 9, 16, 60])
    rows = [[b[0], b[1], b[2], b[4], round(m, 1), f"=D{i}*E{i}"] for i, (b, m, v) in enumerate(F.RUN_ROWS, 2)]
    n = len(F.RUN_ROWS) + 1
    rows.append(["", "TOTAL (option A: every line at its go-live)", "", f"=SUM(D2:D{n})", "", f"=SUM(F2:F{n})"])
    sheet("Fastest Solo Running in Build", ["#", "Line", "Starts at", "₹/month central", "Months live during build", "₹ during build"], rows, (4, 6), widths=[8, 75, 10, 14, 12, 16])
    rows = [["Builder labour", round(F.LABOUR)], ["AI agent API", round(F.TOKENS)], ["Builder subscriptions", round(F.SUBS_TOT)], ["Contingency 15%", round(F.CONT)],
            ["SOLO BUILD COST (BUILDER FEE)", "=SUM(B2:B5)"], ["Independent second reviewer", round(F.REVIEWER)], ["Staging hosting", round(F.STAGING)],
            ["Third-party one-time (central)", round(F.EXT[1])], ["Other one-time items", round(F.ONE_EXTRA_T)],
            ["TOTAL BUILD COST EXCL. GST", "=B6+B7+B8+B9+B10"], ["GST 18%", "=B11*0.18"], ["TOTAL BUILD COST INCL. GST", "=B11+B12"],
            ["Running during build, option B deferred (recommended)", round(F.RUN_DEFER)], ["Running during build, option A at each go-live", round(F.RUN_GOLIVE)],
            ["Insurance during the build", round(F.INS_DURING)],
            ["After build: production running per month (central)", round(F.RUN_M[1])], ["After build: solo retainer per month", F.RETAINER],
            ["After build: insurance per month", round(F.INSURANCE_Y / 12)], ["AFTER BUILD TOTAL PER MONTH", "=B17+B18+B19"], ["AFTER BUILD PER YEAR", "=B20*12"],
            ["Builder-days (fastest)", round(F.PD)], ["Months", round(F.MONTHS, 1)], ["Calendar days", round(F.CAL_DAYS)]]
    ws = sheet("Fastest Solo Summary", ["Fastest solo build (one person using Claude)", "₹ / value"], rows, (2,), widths=[70, 20], index=1)
    for r in (22, 23, 24):
        ws.cell(r, 2).number_format = "#,##0.0"
    wb.save(path)


def main():
    md11 = V11_MD.read_text(encoding="utf-8")
    md11 = md11.replace("# AI Growth Engine: Solo-Builder Cost Breakdown", "# AI Growth Engine: Cost Breakdown v1.2 (Solo, itemised) + 4-Month End-to-End Build", 1)
    md = md11 + build_md() + part_c()
    p = OUT / f"{NAME}.md"
    p.write_text(md, encoding="utf-8")
    subprocess.run(["bash", str(BP / "make_pdf.sh"), str(p), "Cost Breakdown v1.2 (Solo + 4-Month Build)"], check=True)
    write_xlsx(OUT / f"{NAME}.xlsx")
    print(f"team {HEAD} req {REQ_PD:,.0f} cap {CAP_PD:,.0f} labour {LABOUR:,.0f} subs {SUBS_TOT:,.0f} build_core {BUILD_CORE:,.0f} "
          f"build_all {BUILD_ALL:,.0f} monthly_sum {sum(MONTHLY_TOT):,.0f} after/month {after_month(1):,.0f}")


if __name__ == "__main__":
    main()
