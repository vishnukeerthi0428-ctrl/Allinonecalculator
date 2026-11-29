#!/usr/bin/env python3
"""Itemised register of every buildable element of Application Blueprint v1.2, costed from the solo-builder model.

Every item carries: id, name, type, what it does, release, epic, service (optional), size (S/M/L/XL) and weight.
The builder fee of `solo_v12_model.plan(REC, 1)` is allocated to items release by release, pool by pool
(POOL_MAP), so that the itemised register reconciles exactly to the model totals by type, release and epic.

Usage: python3 blueprint/estimation/solo_items.py   (prints counts, completeness checks and reconciliation)
"""
import collections
import csv
import functools
import glob
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import solo_v12_model as S  # noqa: E402

BP = HERE.parent
FINAL = BP / "final"
BUILD = FINAL / "build"
WB = FINAL / "AI_Growth_Engine_Blueprint_Workbook_v1.2.xlsx"
SRC = HERE / "data" / "v12_src"   # copies of the V12 source-archive catalogue CSVs
SM_CSV = SRC / "Sales_Marketing_Automation_Master_Automation_Service_Catalog_2031_39_Services_156_Workflows(1)_csv"
INV_CSV = SRC / "Investment_Automation_Master_Automation_Service_Catalog_2031_24_Services_96_Workflows(1)_csv"
WEB_CSV = SRC / "Sales_Marketing_Automation_34_Neutral_SaaS_Website(1)" / "commercial_website_route_reconciliation.csv"

REL_IDS = [r[0] for r in S.RELEASES]
SIZE_W = {"S": 1.0, "M": 2.0, "L": 3.5, "XL": 6.0}
STAFFED_RATE = 16.08e7 / 6374      # Part 11.20b staffed-plan labour ₹16.08 Cr over 6,374 pd (third-party excluded)

EPICS = collections.OrderedDict([
    ("EP-01", "Platform foundation, identity reuse and tenancy"), ("EP-02", "Product truth and knowledge"),
    ("EP-03", "Consent, privacy, eligibility and compliance"), ("EP-04", "AI gateway, cost control and AI quality"),
    ("EP-05", "Market intelligence and discovery"), ("EP-06", "Opportunity scoring, contacts and research review"),
    ("EP-07", "CRM, lead capture and Customer 360"), ("EP-08", "Messaging: drafting, email, inbound, sequences, omnichannel"),
    ("EP-09", "Meetings, webinars and demos"), ("EP-10", "WhatsApp and website assistant"),
    ("EP-11", "Content, SEO and social publishing"), ("EP-12", "Campaigns, landing pages, ads and referrals"),
    ("EP-13", "Proposal, quote, negotiation and contract"), ("EP-14", "Bids, orders and fulfilment (vertical routes)"),
    ("EP-15", "Payment, closure, revenue and attribution"), ("EP-16", "Onboarding, retention, partners and expansion pilots"),
    ("EP-17", "Dashboards, forecast and Command Centre"), ("EP-18", "Workflow, autonomy and automation engine"),
    ("EP-19", "Public website and external portal"), ("EP-20", "SaaS client lifecycle and portability"),
    ("EP-21", "Release readiness, QA and observability"), ("EP-22", "Voice and intelligent telephony"),
    ("EP-23", "SMS, RCS and business messaging"), ("EP-24", "Agentic commerce and AI-to-AI transactions"),
    ("EP-25", "Marketplace and e-commerce channel operations"), ("EP-26", "Procurement and supplier management"),
    ("EP-27", "Customer service and support operations"), ("EP-28", "Multimodal creative production"),
    ("EP-29", "Automation service catalogue, SKU entitlement and metering"),
    ("EP-30", "Investment Automation I: platform, investor-mode website, discovery and engagement"),
    ("EP-31", "Investment Automation II-a: diligence, offers, applications and receipts"),
    ("EP-32", "Investment closing, investor lifecycle and engagement operations"),
    ("EP-33", "Specialised funding, ownership, governance, verification and securities compliance"),
    ("EP-34", "Global expansion, certification and multi-market operations"),
])
PROGRAMME = "PRG"          # pseudo-parent for cross-cutting programme items (infra, test programmes, compliance, docs, PM)
EPIC_NAMES = dict(EPICS, **{PROGRAMME: "Cross-cutting programme (infrastructure, test programmes, compliance, docs, PM)"})

# ------------------------------------------------------------------ item types
# code: (sheet / label, pool group)
TYPES = collections.OrderedDict([
    ("EPIC", ("Epics/features", "roll-up")),
    ("STORY", ("User stories", "REQ")),
    ("FR", ("Functional requirements", "REQ")),
    ("SVC", ("Automation services", "CFG")),
    ("SKU", ("SKU/plan/bundle configurations", "CFG")),
    ("SWF", ("Service workflows", "WFL")),
    ("PWF", ("Platform workflows", "WFL")),
    ("AGENT", ("AI agents", "AGT")),
    ("AUTO", ("AI automations", "AUT")),
    ("LLM", ("LLM/RAG/AI platform components", "LLM")),
    ("ENGINE", ("Platform engines and modules", "ENG")),
    ("INTEG", ("Integrations and connectors", "ENG")),
    ("API", ("API operations", "API")),
    ("SCREEN", ("Screens (desktop and mobile)", "UXS")),
    ("UIF", ("UI foundation and localisation", "UXS")),
    ("PROTO", ("Prototype-derived UI items", "UXP")),
    ("KPI", ("KPI/OKPI dashboards", "UXK")),
    ("REPORT", ("Reports", "UXR")),
    ("NOTIF", ("Notifications and templates", "UXN")),
    ("TABLE", ("Database tables", "TBL")),
    ("RULEPACK", ("Rule packs and rule-pack engine", "RPK")),
    ("JURIS", ("Jurisdiction activations", "RPK")),
    ("INFRA", ("Infrastructure and DevOps", "OPS")),
    ("TESTP", ("Cross-cutting test programmes", "TST")),
    ("COMPL", ("Compliance/enterprise engineering", "CMP")),
    ("DOC", ("Documentation and handover", "DOC")),
    ("PM", ("Programme management", "PMG")),
])

A_REQ = "Requirements analysis, backlog and user-story drafting"
A_UX = "UX/UI design and accessibility"
A_ARCH = "Architecture, security and data design"
A_BE = "Backend development (APIs, rules, workflows, data)"
A_FE = "Frontend development (Website and Admin)"
A_AI = "AI engineering (agents, gateway, RAG, evaluations)"
A_TD = "Test strategy and test-case drafting"
A_TA = "Test automation and execution (unit, SIT, UAT, performance, security)"
A_OPS = "DevOps, infrastructure, observability and release"
A_PM = "Project management, ceremonies and reporting"
A_DOC = "Documentation, training content and handover"
TEST_FOLD = 0.70           # share of test pools folded into every item ("test" column); 30% to test programmes

# Pool → item groups (shares). Groups are the second element of TYPES.
POOL_MAP = {
    A_REQ: {"REQ": 1.0},
    A_UX: {"UXS": 0.80, "UXK": 0.06, "UXR": 0.05, "UXN": 0.06, "UXP": 0.03},
    A_FE: {"UXS": 0.80, "UXK": 0.06, "UXR": 0.05, "UXN": 0.06, "UXP": 0.03},
    A_ARCH: {"TBL": 0.50, "ENG": 0.50},
    A_BE: {"API": 0.45, "WFL": 0.35, "CFG": 0.10, "RPK": 0.10},
    A_AI: {"AGT": 0.55, "AUT": 0.25, "LLM": 0.20},
    A_TD: {"TST": 1 - TEST_FOLD},
    A_TA: {"TST": 1 - TEST_FOLD},
    A_OPS: {"OPS": 0.85, "CMP": 0.15},
    A_PM: {"PMG": 1.0},
    A_DOC: {"DOC": 1.0},
}
# Within a group, the split between item types (by type weight sum, unless fixed here)
GROUP_TYPE_SHARE = {"REQ": {"STORY": 0.60, "FR": 0.40}, "CFG": {"SVC": 0.70, "SKU": 0.30},
                    "WFL": {"SWF": 0.80, "PWF": 0.20}, "ENG": {"ENGINE": 0.75, "INTEG": 0.25},
                    "RPK": {"RULEPACK": 0.75, "JURIS": 0.25}}

MONEY_LAW = re.compile(r"payment|invoice|refund|mandate|commerce|money|financ|ledger|reconcil|invest|securit|offer|kyc|kyb|aml|"
                       r"cap.?table|closing|contract|agreement|e-?sign|legal|counsel|tax|gst|vat|billing|bid|tender|escrow|"
                       r"consent|dnd|recording|voice|call|dpdp|gdpr|privacy|rights|pdp|policy decision|audit", re.I)


def size_up(s, n=1):
    order = ["S", "M", "L", "XL"]
    return order[min(3, max(0, order.index(s) + n))]


# ------------------------------------------------------------------ release helpers
def part_release(part):
    """Default release from the blueprint part number (e.g. '11.16c')."""
    p = (part or "").strip()
    if re.match(r"^9\.7", p): return "A1"
    if re.match(r"^9\.8", p): return "A2"
    if re.match(r"^9\.9", p): return "A3"
    if re.match(r"^11\.16[abe]", p): return "INV-R1"
    if re.match(r"^11\.16[cd]", p): return "INV-R2"
    if re.match(r"^11\.1[78]", p) or re.match(r"^11\.15[de]", p): return "R2-B"
    if re.match(r"^11\.13", p): return "A2"
    if re.match(r"^11\.(1[ab]?|2|3|4|10)[a-d]?$", p): return "R2-A"
    if re.match(r"^11\.", p): return "R1"
    return "R1"


def text_release(t, default):
    t = t or ""
    m = re.search(r"\b(?:Release )?A([1-4])\b", t)
    if m: return "A" + m.group(1)
    if re.search(r"INV-R2|Investment Automation II", t): return "INV-R2"
    if re.search(r"INV-R1|Investment Automation I\b", t): return "INV-R1"
    if re.search(r"\bR2-B\b|\bCR-V12-P\b", t): return "R2-B"
    if re.search(r"Release 4|\bR4\b", t): return "R4"
    if re.search(r"Release 3|\bR3\b", t): return "R3"
    if re.search(r"Release 2|\bR2(?:-A|-CR)?\b|Phase 2|\bP2\b|CR-V12-F", t): return "R2-A"
    if re.search(r"Release 1|\bR1(?:-CR)?\b", t): return "R1"
    if re.search(r"\bW6", t): return "R3"
    if re.search(r"\bW[45]\b", t): return "R2-A"
    if re.search(r"\bW[1-3]\b", t): return "R1"
    if re.search(r"\bW0", t): return "R1"
    return default


# ------------------------------------------------------------------ epic keyword classifier
EPIC_KW = [
    ("EP-30", r"investor|fundrais|funding|investment|data room|issuer"),
    ("EP-22", r"voice|telephon|call |calls|recording|ivr|dial|caller"),
    ("EP-23", r"\bsms\b|\brcs\b|dlt"),
    ("EP-24", r"mandate|agentic|ai-to-ai|a2a|commerce gateway"),
    ("EP-25", r"marketplace|e-?commerce|storefront channel"),
    ("EP-26", r"procure|supplier|rfq|purchase order"),
    ("EP-27", r"support ticket|service desk|helpdesk|ticket"),
    ("EP-28", r"creative|multimodal|image|video|locali[sz]ation asset"),
    ("EP-29", r"\bsku\b|entitlement|meter|catalog(?:ue)? of services|service catalog|bundle|rate card|rating"),
    ("EP-13", r"proposal|quot|negotiat|contract|agreement|e-?sign|mou"),
    ("EP-14", r"\bbid|tender|order|fulfil|inventory|vertical"),
    ("EP-15", r"payment|invoice|revenue|attribution|ledger|closure|refund|receipt|dunning|collection"),
    ("EP-20", r"saas|subscription|tenant client|billing|plan\b|developer|api key|webhook|oauth app|portability|export|sandbox|sdk|tax"),
    ("EP-01", r"login|sign-?in|role|user|tenant|sso|scim|identity|mfa|session|passkey|membership|access|byok|residency|region"),
    ("EP-02", r"knowledge|catalog|claim|offering|product truth|document|brochure|faq"),
    ("EP-03", r"consent|privacy|rights|dsr|compliance|legal|eligib|suppression|dnd|retention|erasure|dpia|rule pack|jurisdiction"),
    ("EP-04", r"\bai\b|model|prompt|llm|evaluation|eval|rag|embedding|guardrail|copilot|token|budget|cost"),
    ("EP-05", r"research|market|source|signal|discovery|trend|competitor"),
    ("EP-06", r"opportunit|contact|scor|qualif|match|lead review|decision-maker"),
    ("EP-07", r"crm|lead|customer 360|account|organization|organisation|pipeline|deal"),
    ("EP-09", r"meeting|webinar|demo|calendar|booking|appointment|event"),
    ("EP-10", r"whatsapp|chat|assistant"),
    ("EP-08", r"messag|email|e-mail|inbox|sequence|draft|outreach|follow-?up|nurtur|deliverab"),
    ("EP-11", r"content|seo|social|blog|article|publish"),
    ("EP-12", r"campaign|landing|\bads?\b|advert|referral|experiment|a/b"),
    ("EP-16", r"onboard|renewal|partner|retention|pilot|feedback|expansion|churn"),
    ("EP-17", r"dashboard|command|forecast|report|portfolio|kpi|analytics|notification|search|approval"),
    ("EP-18", r"workflow|automation|autonom|run\b|runs|trigger|orchestrat|supervisor|swarm|plan(?:ner)?"),
    ("EP-19", r"website|portal|public|page|route|storefront"),
    ("EP-21", r"release|status|incident|observab|health|audit|job|slo|sla|monitor|backup|drill|test|qa\b|log"),
]


def epic_from_text(t, default="EP-18"):
    t = (t or "").lower()
    for ep, rx in EPIC_KW:
        if re.search(rx, t):
            return ep
    return default


def first_epic(t):
    m = re.search(r"EP-(\d\d)", t or "")
    return f"EP-{m.group(1)}" if m else None


def first_service(t):
    m = re.search(r"\b((?:SM|INV)-SVC-\d\d)\b", t or "")
    return m.group(1) if m else None


# ------------------------------------------------------------------ source loaders
@functools.lru_cache(None)
def workbook_sheet(name):
    import openpyxl
    wb = openpyxl.load_workbook(WB, read_only=True)
    rows = [list(r) for r in wb[name].iter_rows(values_only=True)]
    wb.close()
    return rows


def kv(details):
    """Parse 'Key: value | Key: value' detail strings."""
    out = {}
    for part in str(details or "").split(" | "):
        if ":" in part:
            k, v = part.split(":", 1)
            out.setdefault(k.strip(), v.strip())
    return out


def read_src_csv(path):
    rows = list(csv.reader(open(path, encoding="utf-8-sig")))
    head = rows[3]
    return [dict(zip(head, r)) for r in rows[4:] if r and r[0].strip()]


@functools.lru_cache(None)
def parts_text():
    out = []
    for f in sorted(glob.glob(str(BP / "Part-*.md"))):
        part = re.match(r"Part-(\d+)-(\w+?)_", Path(f).name)
        pn = f"{int(part.group(1))}.{part.group(2)}" if part else "?"
        pn = pn.replace("-", ".")
        out.append((Path(f).name, pn, open(f, encoding="utf-8").read().splitlines()))
    return out


def table_rows(id_rx, ncols=2):
    """First definition of each ID as the first column of a Markdown table: {id: (part, [col2, col3, …])}."""
    rx = re.compile(r"^\|\s*\**`?(" + id_rx + r")`?\**\s*\|(.*)$")
    out = collections.OrderedDict()
    for fname, pn, lines in parts_text():
        for line in lines:
            m = rx.match(line)
            if m and m.group(1) not in out:
                cols = [c.strip().strip("*").strip() for c in m.group(2).split("|")]
                out[m.group(1)] = (pn, cols[:ncols])
    return out


def clean(s, n=220):
    s = re.sub(r"\s+", " ", str(s or "")).strip()
    s = s.replace("*", "").replace("`", "").replace("|", "/").replace("<=", "≤").replace(">=", "≥").replace("<", "‹").replace(">", "›")
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


# ------------------------------------------------------------------ items
ITEMS = []
CHECKS = []   # (register, found, expected, source of the expected count)


def add(id, type, name, what, release, epic, service=None, size="M", weight=None, autonomy="", runtime="", extra=None):
    assert release in REL_IDS, (id, release)
    assert epic in EPIC_NAMES, (id, epic)
    it = dict(id=id, type=type, name=clean(name, 120), what=clean(what, 240), release=release, epic=epic, service=service or "",
              size=size, weight=weight if weight is not None else SIZE_W[size], runtime=runtime, extra=extra or {})
    it["build_mode"] = autonomy or build_mode(it)
    ITEMS.append(it)
    return it


def build_mode(it):
    t, s = it["type"], it["size"]
    if t in ("PM",):
        return "Builder-only"
    if t == "TABLE":
        return "Fully automated by AI agents"          # generated from final/build/schema.sql, builder reviews RLS
    if t in ("STORY", "FR", "DOC", "KPI", "REPORT", "NOTIF", "SKU"):
        return "Fully automated by AI agents" if s in ("S", "M", "L") else "Partially automated"
    if t in ("API", "SCREEN", "PWF", "SWF", "AUTO", "INTEG"):
        return "Fully automated by AI agents" if s in ("S", "M") else "Partially automated"
    if t in ("JURIS", "RULEPACK", "COMPL", "AGENT", "LLM", "ENGINE", "SVC", "PROTO", "INFRA", "TESTP"):
        return "Partially automated"
    return "Partially automated"


# (a) epics + stories ------------------------------------------------------------
def pts(s):
    s = str(s or "")
    m = re.search(r"(\d+)\s*[–-]\s*(\d+)", s)
    if m:
        return (int(m.group(1)) + int(m.group(2))) / 2
    m = re.search(r"(?:^|·\s*)(\d{1,2})(?:\s|$)", s.strip())
    if m and int(m.group(1)) in (1, 2, 3, 5, 8, 13, 21):
        return float(m.group(1))
    return None


def story_release(sid, epic, text):
    fam = re.match(r"US-\d\d-([A-Z]+)", sid)
    fam = fam.group(1)[:2] if fam else ("B" if re.match(r"US-\d{4}$", sid) else "")
    if epic in ("EP-30", "EP-31"): return "INV-R1"
    if epic in ("EP-32", "EP-33"): return "INV-R2"
    if fam in ("ZP", "ZQ"): return "R2-B"
    if fam == "ZR":
        n = int(re.search(r"ZR(\d+)", sid).group(1))
        return "R2-A" if n in (24, 25) else ("R0" if n in (26, 27) else "R1")
    if epic == "EP-34": return "R4" if re.search(r"Release 4|R4", text) else "R3"
    if re.search(r"\bW0", text) and not re.search(r"Release|\bR\d", text): return "R0"
    r = text_release(text, None)
    if r == "R2-A" and epic in ("EP-22", "EP-24"): r = "R2-B"
    if r: return r
    return {"YM": "A2", "YG": "R1", "YE": "R1", "YH": "R1", "YI": "R1", "YK": "R1", "YL": "R1", "ZV": "R0", "V": "A1",
            "B": "R1"}.get(fam, "R2-B" if epic in ("EP-22", "EP-24") else ("R2-A" if fam.startswith("Y") else "R1"))


def load_stories():
    rows = workbook_sheet("User Stories")[1:]
    raw = []
    for r in rows:
        sid, ep, title = r[0], r[1], r[2]
        if not sid:
            continue
        text = " · ".join(str(x) for x in r[7:10] if x)
        p = pts(r[9]) or pts(r[7]) or pts(r[8])
        raw.append((sid, ep, title, r[5], text, p, r[12]))
    stated = collections.defaultdict(list)
    for x in raw:
        if x[5]:
            stated[x[1]].append(x[5])
    allp = [p for v in stated.values() for p in v]
    gmean = sum(allp) / len(allp)
    for sid, ep, title, stmt, text, p, src in raw:
        imputed = p is None
        if imputed:
            p = sum(stated[ep]) / len(stated[ep]) if stated.get(ep) else gmean
        rel = story_release(sid, ep, text)
        nm = title if title and title != sid else (stmt if stmt and stmt != sid else f"{EPICS.get(ep, '')} story")
        what = stmt if stmt and stmt != sid else f"Story under {ep} ({clean(src, 60)})"
        it = add(sid, "STORY", nm, what, rel, ep, size="M", weight=p,
                 extra={"points": round(p, 1), "points_imputed": "yes" if imputed else "no", "source": clean(src, 70)})
        it["size"] = "S" if p <= 3 else "M" if p <= 6.5 else "L" if p <= 10.5 else "XL"
    CHECKS.append(("User stories (US-*)", len(raw), 1191, "Workbook v1.2 'User Stories' sheet; Part 11.25 register 1,191"))
    eps = sorted({x[1] for x in raw})
    CHECKS.append(("Epics EP-01…EP-34", len(eps), 34, "Workbook v1.2 'User Stories' epics; Part 11.22f epic map"))


def load_epics():
    st = collections.defaultdict(list)
    for it in ITEMS:
        if it["type"] == "STORY":
            st[it["epic"]].append(it)
    for ep, nm in EPICS.items():
        sp = sum(s["extra"]["points"] for s in st[ep])
        rels = collections.Counter(s["release"] for s in st[ep])
        add(ep, "EPIC", nm, f"Epic/feature: {nm}; {len(st[ep])} stories, {sp:,.0f} story points (central)", rels.most_common(1)[0][0] if rels else "R1",
            ep, size="L", weight=0, extra={"stories": len(st[ep]), "points": round(sp, 1)})


# FRs -----------------------------------------------------------------------------
def load_frs():
    story_epic = {it["id"]: it["epic"] for it in ITEMS if it["type"] == "STORY"}
    # baseline FR (Functional Requirements sheet)
    n0 = 0
    for r in workbook_sheet("Functional Requirements")[1:]:
        if not r[0]:
            continue
        d = kv(r[1]); n0 += 1
        nm = d.get("Interface") or d.get("Requirement") or d.get("Title") or d.get("Name") or list(d.values())[0] if d else r[0]
        what = d.get("Functional requirement (FRD §11 + §16.2)") or d.get("Functional requirement") or d.get("Automation") or str(r[1])
        we = d.get("Wave · Epic", "")
        ep = first_epic(we) or first_epic(str(r[1])) or epic_from_text(str(nm))
        size = "L" if MONEY_LAW.search(str(r[1])) else "M"
        add(r[0], "FR", nm, what, text_release(we, "R1"), ep, size=size, extra={"family": "Baseline FR", "source": clean(r[2], 60)})
    # FR-ENH (Traceability sheet)
    n1 = 0
    for r in workbook_sheet("Traceability")[1:]:
        if r[0] == "FR-ENH":
            n1 += 1
            ep = first_epic(str(r[3])) or epic_from_text(str(r[2]))
            add(r[1], "FR", r[2], r[2], text_release(str(r[4]), "R1"), ep, size="L" if MONEY_LAW.search(str(r[2])) else "M",
                extra={"family": "FR-ENH (source pack)"})
    # FR-ADV
    n2 = 0
    for r in workbook_sheet("Advanced FRs (v1.1)")[1:]:
        if not r[0]:
            continue
        n2 += 1
        d = kv(r[1]); re_ = d.get("Release · Epic", "")
        x = re.search(r"FR-ADV-(X\d)", r[0]).group(1)
        rel = text_release(re_, {"X1": "A1", "X2": "A2", "X3": "A3"}[x])
        req = d.get("Requirement", str(r[1]))
        add(r[0], "FR", req[:110], req, rel, first_epic(re_) or epic_from_text(req), size="L" if MONEY_LAW.search(req) else "M",
            extra={"family": f"FR-ADV ({x})"})
    # FR-V12 (RTM_v12 is the register; details from the FR-V12 sheet or the defining Part table row)
    det = {r[0]: r for r in workbook_sheet("FR-V12")[1:] if r[0]}
    md = table_rows(r"FR-V12-[A-Z]-\d{3}", 3)
    rtm = [r for r in csv.DictReader(open(FINAL / "RTM_v12.csv", encoding="utf-8")) if r["Kind"] == "FR-V12"]
    for r in rtm:
        fid, part = r["ID"], r["Part"]
        if fid in det:
            d = kv(det[fid][1]); req = d.get("Requirement", str(det[fid][1])); ep = first_epic(d.get("Epic", "")) or None
            wave = d.get("Wave", "") + " " + d.get("Release", "")
        elif fid in md:
            cols = md[fid][1]; req = max(cols, key=len) if cols else fid; ep = first_epic(" ".join(cols)); wave = " ".join(cols)
        else:
            req, ep, wave = f"V12 functional requirement defined in Part {part}", None, ""
        if not ep:
            s1 = r["Linked stories"].split(";")[0].strip()
            ep = story_epic.get(s1) or epic_from_text(req)
        rel = text_release(wave, part_release(part)) if wave.strip() else part_release(part)
        if ep in ("EP-30", "EP-31"): rel = "INV-R1"
        if ep in ("EP-32", "EP-33"): rel = "INV-R2"
        add(fid, "FR", req[:110], req, rel, ep, size="L" if MONEY_LAW.search(req) else "M", extra={"family": f"FR-V12 (Part {part})"})
    CHECKS.append(("Baseline FRs (FR-W/FR-A/cross-cutting)", n0, 181, "Workbook v1.2 'Functional Requirements' sheet"))
    CHECKS.append(("FR-ENH (source-pack FRs)", n1, 180, "Workbook v1.2 'Traceability' sheet, type FR-ENH"))
    CHECKS.append(("FR-ADV (advanced X1–X3)", n2, 240, "Workbook v1.2 'Advanced FRs (v1.1)' sheet"))
    CHECKS.append(("FR-V12", len(rtm), 1448, "final/RTM_v12.csv Kind = FR-V12; Part 11.25 register 1,448"))


# (b)(c) services, SKU table, service workflows -------------------------------------
SVC_EPIC_INV = {**{f"INV-SVC-{i:02d}": "EP-30" for i in range(1, 9)}, **{f"INV-SVC-{i:02d}": "EP-31" for i in range(9, 13)},
                **{f"INV-SVC-{i:02d}": "EP-32" for i in range(13, 17)}, **{f"INV-SVC-{i:02d}": "EP-33" for i in range(17, 25)}}
SVC_INFO = {}


def svc_release(sid):
    if sid.startswith("INV"):
        return "INV-R1" if int(sid[-2:]) <= 12 else "INV-R2"
    return "R2-B" if sid in ("SM-SVC-26", "SM-SVC-28") else "R2-A"


def load_services():
    sku = {}   # Part 11.21b SKU table: service, bundle, meter, effect class, mandate type, max level, epic, first release, AI suites
    for fname, pn, lines in parts_text():
        if pn.startswith("11.21b"):
            for line in lines:
                m = re.match(r"^\| (SM-SVC-\d\d) \|(.*)$", line)
                if m:
                    c = [x.strip() for x in m.group(2).split("|")]
                    if len(c) >= 9 and re.match(r"R\d", c[3] or ""):
                        sku[m.group(1)] = c
    for prod, d in (("SM", SM_CSV), ("INV", INV_CSV)):
        idx = {r["Service ID"]: r for r in read_src_csv(d / "Service_Index.csv")}
        cat = {r["Automation ID"]: r for r in read_src_csv(d / "Service_Catalog.csv")}
        for sid, r in idx.items():
            c = cat.get(sid, {})
            eff = sku.get(sid, [""] * 9)[3] if prod == "SM" else ""
            ep = first_epic(sku.get(sid, [""] * 9)[6]) if prod == "SM" else SVC_EPIC_INV[sid]
            side = c.get("External side-effect classification", "")
            if prod == "SM":
                size = {"R0": "M", "R1": "M", "R2": "L", "R3": "XL"}.get(eff, "L")
            else:
                size = "XL" if MONEY_LAW.search(r["Independently purchasable automation service"]) else "L"
            SVC_INFO[sid] = dict(name=r["Independently purchasable automation service"], family=r["Service family"],
                                 bundle=r["Suggested partial bundle"], meter=r["Meter unit"], epic=ep, effect=eff)
            add(sid, "SVC", r["Independently purchasable automation service"],
                clean(c.get("Business objective") or c.get("Expected output") or r["Service family"], 240), svc_release(sid), ep,
                service=sid, size=size,
                extra={"family": r["Service family"], "bundle": r["Suggested partial bundle"], "meter": r["Meter unit"],
                       "effect_class": eff or "—", "operating_mode": clean(c.get("Automation operating mode"), 90),
                       "max_level": sku.get(sid, [""] * 9)[5] if prod == "SM" else "",
                       "screens": c.get("Related UI screen IDs", ""), "side_effect": clean(side, 80)})
        wf = read_src_csv(d / "Workflow_Catalog.csv")
        for r in wf:
            sid = r["Automation ID"]
            wid, _, nm = r["Sub-automation name"].partition(" — ")
            wid = wid.strip()
            steps = len([x for x in r["Workflow steps"].split(";") if x.strip()])
            side = r["External side-effect classification"]
            size = "M"
            if re.search(r"external|send|publish|dispatch", side, re.I): size = "L"
            if re.search(r"financial|legal|commit|payment|money|contract|securit|binding", side + " " + nm, re.I): size = "XL"
            if steps >= 5 and size != "XL": size = size_up(size)
            add(wid, "SWF", nm.strip(), clean(r["Business objective"] + " — " + r["Detailed functionality"], 240), svc_release(sid),
                SVC_INFO[sid]["epic"], service=sid, size=size,
                runtime=clean(r["Automation operating mode"], 80),
                extra={"steps": steps, "side_effect": clean(side, 90), "approval": clean(r["Human approval requirements"], 90),
                       "screens": r["Related UI screen IDs"], "apis": r["Related API operations"], "entities": r["Related database entities"],
                       "agent_roles": clean(r["AI agent responsibilities"], 80), "engine": clean(r["Shared execution engine"], 60)})
        CHECKS.append((f"{prod} automation services", len(idx), 39 if prod == "SM" else 24, f"src {prod} Service_Index.csv; workbook 'AI Agents & Automations'"))
        CHECKS.append((f"{prod} service workflows", len(wf), 156 if prod == "SM" else 96, f"src {prod} Workflow_Catalog.csv"))


def load_skus():
    n = 0
    for sid, info in SVC_INFO.items():
        add(f"SKU-{sid}", "SKU", f"SKU configuration: {info['name']}",
            f"Entitlement, meter ({info['meter']}), allowance, price card and bundle membership ({info['bundle']}) for the independently purchasable SKU",
            svc_release(sid), "EP-29", service=sid, size="M"); n += 1
    bundles = collections.OrderedDict()
    for sid, info in SVC_INFO.items():
        bundles.setdefault((sid.split("-")[0], info["bundle"]), []).append(sid)
    for i, ((prod, b), members) in enumerate(bundles.items(), 1):
        add(f"BND-{prod}-{i:02d}", "SKU", f"Partial bundle: {b} ({'Sales & Marketing' if prod == 'SM' else 'Investment'})",
            f"Bundle configuration over {len(members)} SKUs: {', '.join(members)}", "INV-R1" if prod == "INV" else "R2-A", "EP-29",
            size="S" if len(members) < 4 else "M"); n += 1
    for code, nm, rel in (("FULL-SM", "Full suite: Sales & Marketing Automation (39 SKUs, 156 workflows, 25 foundations)", "R2-A"),
                          ("FULL-INV", "Full suite: Investment Automation (24 SKUs, 96 workflows)", "INV-R1")):
        add(f"BND-{code}", "SKU", nm, "Full-suite selection mode, foundations always included, quote request only (DEC-630)", rel, "EP-29", size="M"); n += 1
    for code, nm, what in (
            ("PLAN-STARTER", "Plan archetype: Starter", "1 workspace, 3 users, email, 1,000 AI tasks/month (DEC-047)"),
            ("PLAN-GROWTH", "Plan archetype: Growth", "3 workspaces, 10 users, email + WhatsApp + website, 5,000 AI tasks/month (DEC-047)"),
            ("PLAN-SCALE", "Plan archetype: Scale / Enterprise", "Custom limits; negotiated SLA schedule (DEC-047, DEC-326)"),
            ("ARR-SELF", "Service arrangement: self-service", "Client operates; platform supports (DEC-210)"),
            ("ARR-MANAGED", "Service arrangement: managed", "Platform staff operate defined tasks under client approval (DEC-210)"),
            ("SLA-995", "SLA tier 99.5%", "Standard availability tier with credits (DEC-773…777)"),
            ("SLA-999", "SLA tier 99.9%", "Scale availability tier with credits"),
            ("SLA-9995", "SLA tier 99.95% (Enterprise topology)", "Enterprise availability tier; multi-AZ failover (DEC-774)")):
        add(code, "SKU", nm, what, "R2-A", "EP-20" if code.startswith(("SLA", "ARR")) else "EP-29", size="M"); n += 1
    CHECKS.append(("SKU/plan/bundle configurations", n, 63 + len(bundles) + 2 + 8,
                   "63 SKUs + partial bundles of the two Service_Index files + 2 full suites + 3 plans + 2 arrangements + 3 SLA tiers"))


# (d)(e)(f) platform workflows, agents, automations ---------------------------------
def load_ai():
    rows = workbook_sheet("AI Agents & Automations")[1:]
    na = nu = nw = 0
    for r in rows:
        rid, det = r[0], str(r[1])
        if not rid:
            continue
        d = kv(det)
        part = d.get("Part", "9.4")
        if rid.startswith("AG-"):
            na += 1
            nm = d.get("Agent", rid)
            what = d.get("Functionality and business outcome", "")
            aut = d.get("Autonomy and HITL") or d.get("Autonomy", "")
            lvl = re.search(r"L[0-4]", aut)
            lvl = lvl.group(0) if lvl else "L1"
            reltxt = d.get("Wave · Release") or d.get("Release", "")
            rel = part_release(part) if part.startswith(("11.16", "11.17", "11.18")) else text_release(reltxt, part_release(part))
            size = {"L0": "S", "L1": "M", "L2": "L", "L3": "L", "L4": "XL"}[lvl]
            if re.search(r"orchestrat|supervisor|coordinator|planner", det, re.I) or MONEY_LAW.search(nm): size = size_up(size)
            svc = first_service(det)
            ep = first_epic(d.get("Linked BR / FR", "") + " " + reltxt) or (SVC_INFO[svc]["epic"] if svc in SVC_INFO else None) \
                or {"INV-R1": "EP-30", "INV-R2": "EP-32", "R2-B": "EP-24" if part.startswith("11.17") else "EP-22"}.get(rel) or "EP-04"
            if part.startswith("11.18"): ep = "EP-22"
            add(rid, "AGENT", nm, what, rel, ep, service=svc, size=size,
                runtime=f"{lvl} — " + {"L0": "advisory/read-only", "L1": "drafts; human decides", "L2": "acts after human approval",
                                        "L3": "acts within policy, human on exception", "L4": "bounded autonomy under an active mandate"}[lvl],
                extra={"model_tier": clean(d.get("Model tier", ""), 50), "trigger": clean(d.get("Trigger", ""), 80),
                       "pattern": clean(d.get("Pattern") or d.get("Type", ""), 60), "part": part,
                       "pilot_cost": d.get("Pilot cost/month", "")})
        elif rid.startswith("AU-"):
            nu += 1
            nm = d.get("Automation", rid)
            what = d.get("Functionality (deterministic logic)", "")
            aut = d.get("Autonomy", "")
            reltxt = d.get("Wave · Release", "")
            rel = part_release(part) if part.startswith(("11.16", "11.17", "11.18")) else text_release(reltxt, part_release(part))
            full = bool(re.search(r"L3|L4|deterministic", aut)) and not re.search(r"approv|human|review", aut, re.I)
            size = "M"
            if MONEY_LAW.search(nm + " " + d.get("Guardrail", "")): size = "L"
            if re.search(r"ledger|reconcil|mandate|payment|securit|cap.?table|settle", nm, re.I): size = "XL"
            svc = first_service(det)
            ep = first_epic(reltxt) or (SVC_INFO[svc]["epic"] if svc in SVC_INFO else None) or \
                {"INV-R1": "EP-30", "INV-R2": "EP-33", "R2-B": "EP-24"}.get(rel) or epic_from_text(nm, "EP-18")
            if part.startswith("11.18"): ep = "EP-22"
            add(rid, "AUTO", nm, what, rel, ep, service=svc, size=size,
                runtime=("Fully automated (deterministic, within policy)" if full else "Partially automated (human gate or approval)") + f" · {clean(aut, 50)}",
                extra={"trigger": clean(d.get("Trigger", ""), 80), "guardrail": clean(d.get("Guardrail", ""), 90), "part": part})
        elif rid.startswith("WF-"):
            nw += 1
            nm = d.get("Workflow", rid)
            what = d.get("Functionality (purpose)", "")
            scr = d.get("Main screens", "")
            rel = text_release(det, part_release(part)) if part != "9.4" else ("R2-A" if re.search(r"proposal|contract|payment|order|closure|onboard|renew|SaaS", nm, re.I) else "R1")
            n_scr = len(re.findall(r"[AW]\d{2,3}", scr))
            size = "M" if n_scr <= 3 else "L" if n_scr <= 6 else "XL"
            if MONEY_LAW.search(nm) and size != "XL": size = size_up(size)
            add(rid, "PWF", nm, what, rel, first_epic(det) or epic_from_text(nm + " " + what), service=first_service(det), size=size,
                extra={"screens": scr, "part": part})
    CHECKS.append(("AI agents AG-…", na, 179, "Workbook v1.2 'AI Agents & Automations' (Part 9.4: 80 + Part 11.25b: 99)"))
    CHECKS.append(("AI automations AU-…", nu, 273, "Workbook v1.2 'AI Agents & Automations' (Part 9.4: 119 + Part 11.25b: 154)"))
    CHECKS.append(("Platform workflows WF-01…60", nw, 58, "Workbook v1.2; Part 11.25 (WF-24 and WF-40 unused)"))


# (g) LLM / RAG / AI platform ----------------------------------------------------------
LLM_COMPONENTS = [
    ("LLM-01", "Model gateway (single egress for every AI call)", "Routes every AI request through policy, budget, cache and provider adapters; no direct provider calls (BRL-AI-01, AU-001)", "R1", "XL"),
    ("LLM-02", "Provider-neutral model registry", "Approves models per DPA, region, data class and passed suites before use; Claude Sonnet primary via registry (DEC-788)", "R1", "L"),
    ("LLM-03", "Model routing and tiering policy (Tier 0 cache → 1a → 1b, open-weight fallback)", "Chooses cheapest model meeting the gate; fallback rule and degrade-to-template (DEC-007, DEC-192)", "R1", "L"),
    ("LLM-04", "Prompt registry and prompt contracts (PRM)", "Versioned prompts with owners, contracts, result envelope v2 and canary promotion", "R1", "L"),
    ("LLM-05", "RAG ingest pipeline", "Pulls approved documents after malware scan; extracts text, tables and pages with provenance", "R1", "L"),
    ("LLM-06", "RAG chunking", "Structure-aware chunking with page and section anchors; tenant/startup namespace", "R1", "M"),
    ("LLM-07", "Embedding service", "Creates vectors for approved knowledge (EmbeddingPort, AD-14); re-embed on version change", "R1", "M"),
    ("LLM-08", "pgvector index and namespace isolation", "HNSW/IVF indexes per scope with RLS; semantic cache ≥ 0.92 cosine (Public/Internal only)", "R1", "L"),
    ("LLM-09", "Retrieval service (hybrid lexical + vector)", "Scoped hybrid search with filters for data class, freshness and claim approval", "R1", "L"),
    ("LLM-10", "Reranker", "Cross-encoder or LLM rerank of top-k passages with cost cap", "R1", "M"),
    ("LLM-11", "Citation and claim-grounding service", "Attaches page citations; blocks unsupported claims against the claim registry", "R1", "L"),
    ("LLM-12", "Guardrails and prompt-injection defence (AI-INJ-01…12)", "Input/output filters, canaries, tool allowlists, content policy", "R1", "XL"),
    ("LLM-13", "PDP integration for AI actions", "Every agent tool call evaluated by the policy decision point (rules 0–14) before effect", "R1", "XL"),
    ("LLM-14", "AI cost metering and budget enforcement", "Per-tenant/startup/agent token metering, reservations and hard caps (DEC-008, M53)", "R1", "L"),
    ("LLM-15", "Evaluation harness and judge calibration", "Replays labelled + adversarial cases, judge kappa ≥ 0.8, promotion gates (AU-154/155/156)", "R1", "XL"),
    ("LLM-16", "Drift monitoring and canary", "Nightly drift sample (AU-057), canary (AU-054), rollback", "R2-A", "M"),
    ("LLM-17", "HITL review queues", "Approval and review queues with SLAs, two-person rules and audit (A-screens, BRL-APR)", "R1", "L"),
    ("LLM-18", "Agent tool registry and sandboxed tool runtime", "Registered tools with scopes, rate limits, idempotency and read-only worker sets", "R1", "L"),
    ("LLM-19", "Agent memory and run workspace", "Scoped short-term run memory; no cross-tenant leakage; retention rules", "A1", "M"),
    ("LLM-20", "Voice AI: ASR (speech-to-text) adapter", "Streaming transcription with language detection and redaction (Part 11.18)", "R2-B", "L"),
    ("LLM-21", "Voice AI: TTS (text-to-speech) adapter", "Approved voices, self-identification and disclosure prompts", "R2-B", "L"),
    ("LLM-22", "Voice AI: telephony/CPaaS bridge and barge-in", "Call control, DTMF, warm transfer, recording consent, 140/160 series pools", "R2-B", "XL"),
    ("LLM-23", "Multimodal AI engine (image, document, video understanding)", "Shared ENG-04 capability for creative and document services", "R2-A", "L"),
    ("LLM-24", "Open-weight model hosting (masked personal data)", "MDL-S1 open-weight models with masking for permitted data classes", "R3", "L"),
]


UI_FOUNDATION = [
    ("UI-01", "Design system and component library", "Tokens, accessible components, domain-panel component (ADR-202) shared by Website and Admin", "R0", "EP-19", "XL"),
    ("UI-02", "Website and Admin application shells and route manifest", "App shells, navigation, route manifest as the single source for inventory and parity tests (ADR-201)", "R0", "EP-17", "L"),
    ("UI-03", "Responsive mobile-parity layout classes", "One responsive build per frontend with layout classes; full mobile parity (ADR-200, DEC-623)", "R1", "EP-19", "L"),
    ("UI-04", "Hindi localisation of the product chrome", "ICU message catalogue en → hi, pseudo-locale checks (DEC-625)", "R1", "EP-19", "M"),
    ("UI-05", "German and French localisation of Website and Admin", "de/fr catalogues for all 368 screens, locale formats, parity CI (DEC-625, R3)", "R3", "EP-34", "XL"),
    ("UI-06", "Arabic localisation and right-to-left mirroring", "ar catalogue, logical CSS properties, RTL mirroring without overflow (ENT-GLB-03, R4)", "R4", "EP-34", "XL"),
    ("UI-07", "AI-improvement console uplifts (A4)", "UI changes for the A4 AI-improvement automations (tuning bands, revert controls)", "A4", "EP-04", "M"),
]


def load_llm():
    for u in UI_FOUNDATION:
        add(u[0], "UIF", u[1], u[2], u[3], u[4], size=u[5])
    add("LLM-00", "LLM", "Model registry seed and gateway skeleton", "Registry seed, provider adapter stub and budget guard so R1 agents can be built (R0 foundation)", "R0", "EP-04", size="M")
    add("LLM-25", "LLM", "Regional-language AI evaluation slices (ar and market locales)", "Adds Arabic and regional slices to the evaluation suites before R4 activation", "R4", "EP-34", size="M")
    for i, (cid, nm, what, rel, size) in enumerate(LLM_COMPONENTS):
        add(cid, "LLM", nm, what, rel, "EP-22" if "Voice" in nm else "EP-04", size=size)
    n = 0
    for fname, pn, lines in parts_text():
        if not pn.startswith("11.6b"):
            continue
        for line in lines:
            m = re.match(r"^\| (TC-V12-F-\d+) \| (EVAL-[A-Z0-9-]+) \| ([^|]+)\| (\d+) \| ([^|]*)\| ([^|]*)\| ([^|]*)\|", line)
            if m:
                n += 1
                wid = m.group(2)[5:]
                svc = re.match(r"((?:SM|INV)-SVC-\d\d)", wid).group(1)
                ai = int(m.group(4)); fam = m.group(7).strip()
                size = "M" if ai <= 1 else "L"
                if len(fam) >= 3: size = size_up(size)
                add(m.group(2), "LLM", f"Evaluation suite: {m.group(3).strip()}",
                    f"50 labelled + 20 adversarial cases per locale for {wid}; gate families {fam}; agents {m.group(6).strip()}; test {m.group(1)}",
                    svc_release(svc), SVC_INFO[svc]["epic"], service=svc, size=size)
    CHECKS.append(("AI evaluation suites EVAL-…", n, 111, "Part 11.6b §11.6.5.5 (TC-V12-F-201…311)"))


# (h) engines and modules + integrations ---------------------------------------------
ENGINES = [
    ("ENG-FND", "Foundation architecture and security baseline", "ADRs, tenancy and RLS model, security baseline, coding standards and service skeletons (R0)", "R0", "EP-01", "L"),
    ("ENG-TEN", "Tenancy and scope engine", "Tenant → startup → business line scope, membership-derived scope, RLS context", "R1", "EP-01", "XL"),
    ("ENG-IDN", "Identity, BFF sessions, SSO (SAML/OIDC) and SCIM", "OIDC + PKCE BFF, per-tenant SAML/OIDC broker, SCIM provisioning, MFA/passkeys", "R1", "EP-01", "XL"),
    ("ENG-RBAC", "RBAC and custom roles", "Roles R01–R22, custom roles, capability flags, separation of duties", "R1", "EP-01", "L"),
    ("ENG-PDP", "Policy decision point (PDP)", "Rules 0–14 for every consequential action; deny by default; decision log", "R1", "EP-18", "XL"),
    ("ENG-OUTBOX", "Transactional outbox and event bus", "Exactly-once publication of domain events, retries, dead-letter, idempotency keys", "R1", "EP-18", "L"),
    ("ENG-SCHED", "Scheduler and job runner (Celery/Beat)", "Scheduled and triggered jobs, concurrency caps, backoff, job audit", "R1", "EP-18", "M"),
    ("ENG-WFE", "Workflow engine and service registry", "Executes the 310 workflows; registry of services, versions, immutable run snapshots", "R1", "EP-18", "XL"),
    ("ENG-SUB", "Subscription and entitlement engine", "SKU/plan entitlements, allowances, selective/partial/full modes, revocation", "R2-A", "EP-29", "XL"),
    ("ENG-BILL", "Billing, metering and rating", "Unique usage events, rate cards, invoices, credit notes, collections (E13–E18)", "R2-A", "EP-20", "XL"),
    ("ENG-TAX", "Tax engine abstraction (GST/VAT/sales tax)", "India GST, EU VAT/OSS, UK/UAE/SG/AU GST/VAT, US sales tax via provider", "R4", "EP-20", "L"),
    ("ENG-OPS", "Operator administration", "Platform operator console, tenant provisioning, support grants, offboarding (O01–O08)", "R1", "EP-20", "L"),
    ("ENG-PCC", "Portfolio command centre", "Unified Command Centre A089, approvals, action centre, cross-startup oversight", "R1", "EP-17", "L"),
    ("ENG-MND", "Bounded mandate engine", "Mandate drafting, simulation, approval, limits, revocation, L3/L4 execution under mandate", "R2-B", "EP-24", "XL"),
    ("ENG-PAY", "Payments and agentic commerce gateway", "PSP adapters, payment intents, refunds, disputes, AI-to-AI transaction protocol", "R2-B", "EP-24", "XL"),
    ("ENG-BID", "Automatic bid submission engine", "Bid eligibility, document assembly, portal submission under mandate, evidence", "R2-B", "EP-14", "XL"),
    ("ENG-VOICE", "Voice and recording engine", "Inbound/outbound AI calls, recording consent, retention, redaction, QA sampling", "R2-B", "EP-22", "XL"),
    ("ENG-CONSENT", "Consent, DND and suppression engine", "Consent records, purpose, withdrawal, DND/NCPR checks, suppression lists", "R1", "EP-03", "XL"),
    ("ENG-RES", "Residency router (IN/EU/regional zones)", "Pins tenant data to its zone; routes requests and AI calls to region (DEC-772)", "R1", "EP-01", "L"),
    ("ENG-DEV", "Developer platform: API keys and OAuth apps", "Scoped API keys, OAuth client registration, rotation, rate plans", "R1", "EP-20", "L"),
    ("ENG-HOOK", "Developer platform: webhooks", "Signed webhook delivery, retries, replay, endpoint health", "R1", "EP-20", "M"),
    ("ENG-PORTAL", "Developer portal, SDKs and sandbox", "W47 developer portal, OpenAPI docs, generated SDKs, sandbox tenants", "R1", "EP-20", "L"),
    ("ENG-CONN", "Connector framework (CF-01…12)", "Common connector contract, activation state machine, credential refs, health probes", "R1", "EP-18", "L"),
    ("ENG-BENCH", "Benchmarks engine", "Provider and service benchmarks with privacy thresholds (US-17-ZR24/25)", "R2-A", "EP-17", "M"),
    ("ENG-NOTIF", "Notification engine", "In-app, email and digest notifications NT-*, preferences, quiet hours", "R1", "EP-17", "M"),
    ("ENG-AUDIT", "Audit log with hash chain", "Append-only audit events with hash chain and SIEM export", "R1", "EP-21", "L"),
    ("ENG-SEARCH", "Search service", "Scoped full-text search over records the user may see", "R1", "EP-17", "M"),
    ("ENG-FILES", "Files and document store", "Quarantine, malware scan (AD-20), versioning, signed URLs, retention", "R1", "EP-02", "M"),
    ("ENG-I18N", "Internationalisation and RTL", "ICU messages, locale formats, en/hi then de/fr then ar RTL (DEC-625)", "R1", "EP-19", "M"),
    ("ENG-DSR", "Rights request (DSR) and retention engine", "Access/erasure/portability requests, legal hold, retention schedules", "R1", "EP-03", "L"),
    ("ENG-BYOK", "BYOK and per-tenant keys", "Customer-managed keys, rotation, crypto-shredding", "R4", "EP-01", "L"),
    ("ENG-FLAGS", "Feature-flag and activation control plane", "Flag AND pack state AND region readiness (ADR-266), kill switches", "R1", "EP-21", "M"),
    ("ENG-IMPORT", "Import, export and client portability", "Dry-run imports, deduplication, permitted exports (A103)", "R1", "EP-20", "M"),
    ("ENG-SITE", "Website publishing and storefront projection", "Anonymous catalogue projection, route manifest, SEO, cookie consent", "R1", "EP-19", "M"),
    ("ENG-INVMODE", "Investor mode and data room", "Investor-mode website, invite-only W55–W99, secure data room with watermarking", "INV-R1", "EP-30", "XL"),
    ("ENG-SECREG", "Securities compliance register", "Offer limits, investor eligibility, closing checks, cap-table integrity", "INV-R2", "EP-33", "XL"),
]


def load_engines():
    for e in ENGINES:
        add(e[0], "ENGINE", e[1], e[2], e[3], e[4], size=e[5])
    for prod, d in (("SM", SM_CSV), ("INV", INV_CSV)):
        for r in read_src_csv(d / "Shared_Engines.csv"):
            svcs = re.findall(r"(?:SM|INV)-SVC-\d\d", r["Primary mapped services"])
            ep = SVC_INFO[svcs[0]]["epic"] if svcs else ("EP-30" if prod == "INV" else "EP-18")
            add(f"{prod}-{r['Engine ID']}", "ENGINE", f"Shared engine: {r['Logical engine']} ({'Sales & Marketing' if prod == 'SM' else 'Investment'})",
                f"Reusable logical engine for {r['Primary mapped services']}", "INV-R1" if prod == "INV" else "R2-A", ep,
                service=svcs[0] if len(svcs) == 1 else None, size="M" if len(svcs) <= 2 else "L")
    n_eng = len([i for i in ITEMS if i["type"] == "ENGINE"])
    CHECKS.append(("Platform engines/modules (named in brief + 2 × 15 shared engines)", n_eng, len(ENGINES) + 30,
                   "Brief §1(h) list + src Shared_Engines.csv (ENG-01…15 per product)"))
    ad = {}
    for fname, pn, lines in parts_text():
        if pn == "3.2":
            for line in lines:
                m = re.match(r"^\| (AD-\d\d) \| ([^|]+)\| ([^|]+)\|", line)
                if m and m.group(1) not in ad:
                    ad[m.group(1)] = (m.group(2), m.group(3))
    epmap = {"AD-01": "EP-08", "AD-02": "EP-10", "AD-03": "EP-09", "AD-04": "EP-09", "AD-05": "EP-05", "AD-06": "EP-05", "AD-07": "EP-05",
             "AD-08": "EP-11", "AD-09": "EP-12", "AD-10": "EP-13", "AD-11": "EP-15", "AD-12": "EP-21", "AD-13": "EP-04", "AD-14": "EP-04",
             "AD-15": "EP-21", "AD-16": "EP-21", "AD-17": "EP-11", "AD-18": "EP-09", "AD-19": "EP-06", "AD-20": "EP-02"}
    for k, (nm, what) in ad.items():
        size = "L" if k in ("AD-02", "AD-08", "AD-09", "AD-10", "AD-11", "AD-13") else "M"
        add(k, "INTEG", re.sub(r"\*\*", "", nm), what, "R2-A" if k in ("AD-10", "AD-11", "AD-18") else "R1", epmap[k], size=size)
    intg = {}
    for fname, pn, lines in parts_text():
        if pn == "11.7b":
            for line in lines:
                m = re.match(r"^\| (INT-\d\d) \| ([^|]+)\| ([^|]+)\| ([^|]+)\| ([^|]+)\|", line)
                if m:
                    intg[m.group(1)] = [x.strip() for x in m.groups()[1:]]
    iep = {"INT-01": "EP-07", "INT-02": "EP-08", "INT-03": "EP-10", "INT-04": "EP-23", "INT-05": "EP-22", "INT-06": "EP-09",
           "INT-07": "EP-12", "INT-08": "EP-15", "INT-09": "EP-20", "INT-10": "EP-01", "INT-11": "EP-06"}
    isvc = {"INT-04": "SM-SVC-38", "INT-05": "SM-SVC-26", "INT-08": "SM-SVC-28", "INT-01": "SM-SVC-05"}
    for k, (cat, ex, auth, scope) in intg.items():
        size = "XL" if k == "INT-01" else "L" if k in ("INT-05", "INT-08", "INT-10") else "M"
        rel = {"INT-05": "R2-B", "INT-08": "R2-B", "INT-09": "R2-A", "INT-11": "R3"}.get(k, "R1")
        add(k, "INTEG", f"V12 connector: {cat} ({ex})", f"{scope}; auth {auth}", rel, iep[k], service=isvc.get(k), size=size)
    CHECKS.append(("Integration adapters AD-01…20 + V12 connectors INT-01…11", len(ad) + len(intg), 31, "Part 3.2 adapter table; Part 11.7b connector catalogue"))


# (i) APIs ------------------------------------------------------------------------------
TAG_EPIC = {
    "Investment Automation I (Part 11.16a)": "EP-30", "V12 developer platform and enterprise API-V12-H": "EP-20",
    "Platform decisions: identity, developer platform, connectors (Part 11.19a)": "EP-01",
    "Intelligence: sources, research, evidence, organizations, signals, matching, qualification": "EP-05",
    "AI voice and recordings (Part 11.18)": "EP-22", "Bounded mandates, agentic commerce, payments, bids (Part 11.17)": "EP-24",
    "Engagement: drafting, messaging, inbox, sequences, meetings, chat": "EP-08",
    "Marketing: content, social, SEO, landing pages, campaigns, ads, events, referrals": "EP-12",
    "Advanced AI agents (Part 9.7b)": "EP-18", "Automation: workflows, plans, triggers, runs, conflicts, templates": "EP-18",
    "SaaS service lifecycle and portability": "EP-20", "V12 platform architecture (Part 11.5b)": "EP-29",
    "Commerce: proposals, quotes, negotiation, contracts": "EP-13",
    "Lifecycle: onboarding, partners, renewals, feedback, pilots, licensing, expansion, support": "EP-16",
    "Governance: consent, eligibility, privacy, compliance": "EP-03", "CRM, leads and Customer 360": "EP-07",
    "Finance: invoices, payments, ledgers, closure, revenue, forecast": "EP-15", "Investment Automation II (Part 11.16c)": "EP-32",
    "AI improvement (Part 11.13b)": "EP-04", "Identity, session and BFF": "EP-01", "AI gateway, cost, quality and Copilot": "EP-04",
    "Source-pack additions API-ENH-D": "EP-18", "Vertical desks: bids, orders, fulfilment, inventory": "EP-14",
    "Tenancy, configuration and business templates": "EP-01", "Integrations and channel configuration": "EP-18",
    "Events, audit, jobs, health and release": "EP-21", "Command Centre, approvals, notifications, search, reports": "EP-17",
    "Catalogue and knowledge": "EP-02", "Website publishing": "EP-19",
    "Platform decisions: RPO, model registry, benchmarks (Part 11.19b)": "EP-21",
}
SIDE = {"R": ("read", "S"), "Q": ("query/report", "S"), "W": ("write", "M"), "I": ("internal/idempotent", "M"), "S": ("session", "M"),
        "A": ("approval", "L"), "X": ("external side effect", "L"), "F": ("financial", "XL")}


def norm_path(p):
    return re.sub(r"\{[^}]*\}", "{}", p.strip().rstrip("/"))


def load_apis():
    svc_of = collections.defaultdict(set)
    for it in ITEMS:
        if it["type"] == "SWF":
            for op in re.split(r";\s*", it["extra"].get("apis", "")):
                m = re.match(r"(GET|POST|PUT|PATCH|DELETE)\s+(\S+)", op.strip())
                if m:
                    svc_of[(m.group(1), norm_path(m.group(2)))].add(it["service"])
    n = 0
    for r in csv.DictReader(open(BUILD / "api_index.csv", encoding="utf-8")):
        n += 1
        kind, size = SIDE.get(r["side_effect"], ("other", "M"))
        if r["pdp"] in ("P+D", "P", "D") and size != "XL": size = size_up(size)
        if MONEY_LAW.search(r["path"]) and r["side_effect"] in ("W", "A", "X", "F") and size != "XL": size = size_up(size)
        svcs = svc_of.get((r["method"], norm_path(r["path"])), set())
        svc = next(iter(svcs)) if len(svcs) == 1 else None
        ep = TAG_EPIC.get(r["tag"]) or epic_from_text(r["path"])
        if r["tag"].startswith("Investment Automation II"):
            ep = "EP-33" if re.search(r"cap|kyc|verif|governance|securit|grant|debt|esg", r["path"]) else "EP-32"
        sp = r["source_part"]
        rel = part_release(sp) if sp not in ("3.2", "3.5b") else ("R2-A" if TAG_EPIC.get(r["tag"]) in ("EP-13", "EP-14", "EP-15", "EP-16", "EP-20") else "R1")
        if sp == "9.7b": rel = "A1"
        if sp == "11.13b": rel = "A2"
        if sp == "11.5b": rel = "R2-A"
        add(r["operationId"], "API", f"{r['method']} {r['path']}", r["summary"] or f"{kind} operation", rel, ep, service=svc, size=size,
            extra={"namespace": r["namespace"], "tag": r["tag"], "side_effect": f"{r['side_effect']} ({kind})", "pdp": r["pdp"] or "—",
                   "rate_limit": r["rate_limit"], "source_part": sp, "baseline": r["baseline"]})
    CHECKS.append(("API operations", n, 1122, "final/build/api_index.csv; Part 11.25 register 1,122"))


# (j) screens -----------------------------------------------------------------------------
BAD = {"admin", "public", "portal", "website", "new", "—", "-", "", "private demo", "demo entry", "yes", "no", "delta", "alias"}


def load_screens():
    web = {r["id"]: r for r in csv.DictReader(open(WEB_CSV, encoding="utf-8-sig"))}
    cand = collections.defaultdict(list)
    hx = re.compile(r"^#{3,6}\s+((?:V12-)?[AW]\d{2,3})\s+(.+)$")
    tx = re.compile(r"^\|\s*\**`?([AW]\d{2,3})`?\**\s*\|(.*)$")
    sx = re.compile(r"I want ([AW]\d{2,3}) (.+?) so that")

    def good(nm):
        return not (nm.lower() in BAD or re.fullmatch(r"[\d\s.,;:/A-Z\-]{0,6}", nm) or nm.startswith(("Route:", "SM-", "INV-", "API-")) or re.match(r"^[AW]\d{2,3} \(alias\)", nm))
    for fname, pn, lines in parts_text():
        for line in lines:
            m = hx.match(line)
            cells = [m.group(2)] if m else None
            if not m:
                m = tx.match(line)
                cells = m.group(2).split("|")[:3] if m else None
            if m:
                sid = m.group(1)
                if sid.startswith("V12-"):
                    continue
                for c in cells:
                    nm = re.sub(r"\s*\(V12;.*$|\s*\(FR-V12.*$|\s*←.*$", "", c).strip().strip("*").strip()
                    if good(nm):
                        cand[sid].append((pn, nm))
                        break
            for m2 in sx.finditer(line):
                cand[m2.group(1) + "~"].append((pn, m2.group(2).strip()))
    svc_screens = collections.defaultdict(set)
    for it in ITEMS:
        if it["type"] in ("SWF", "SVC"):
            for s in re.findall(r"\b[AW]\d{2,3}\b", it["extra"].get("screens", "")):
                svc_screens[s].add(it["service"])
    ids = [f"A{i:03d}" for i in range(1, 270)] + [f"W{i:02d}" for i in range(1, 100)]
    missing = 0
    for sid in ids:
        if sid in web and int(sid[1:]) <= 34:
            pn, nm = "11.7b", web[sid]["current_name"] + f" (previously “{web[sid]['previous_name']}”)"
        elif cand.get(sid):
            pn, nm = cand[sid][0]
        elif cand.get(sid + "~"):
            pn, nm = cand[sid + "~"][0]
        else:
            pn, nm = "11.25", f"Screen {sid} (registry DEC-962)"; missing += 1
        svcs = svc_screens.get(sid, set())
        svc = next(iter(svcs)) if len(svcs) == 1 else None
        n = int(sid[1:])
        if sid.startswith("W"):
            rel = "R1" if n <= 34 or 50 <= n <= 54 else ("INV-R1" if n >= 55 else part_release(pn))
            ep = "EP-30" if n >= 55 else ("EP-19" if not svc else SVC_INFO[svc]["epic"])
            if 35 <= n <= 49: ep = "EP-19"
        else:
            rel = part_release(pn)
            if 170 <= n <= 183: rel = "R2-A"
            if 184 <= n <= 204: rel = "R1"
            if 260 <= n <= 269: rel = "R2-B"
            ep = SVC_INFO[svc]["epic"] if svc else epic_from_text(nm, "EP-17")
            if pn.startswith("11.16"): ep = "EP-30" if pn[5] in "abe" else "EP-32"
            if pn.startswith("11.18"): ep = "EP-22"
        size = "M"
        if re.search(r"wizard|workspace|console|command|builder|data room|mandate|approval|editor|designer|studio|calendar|inbox|pipeline|board", nm, re.I): size = "L"
        if MONEY_LAW.search(nm) and size == "L": size = "XL"
        if re.search(r"login|status|help|privacy|terms|contact|preferences|list$", nm, re.I) and size == "M": size = "S"
        add(sid, "SCREEN", nm, f"{'Website' if sid[0] == 'W' else 'Admin'} screen; responsive desktop + mobile parity (DEC-623); defined in Part {pn}",
            rel, ep, service=svc, size=size, extra={"surface": "Website" if sid[0] == "W" else "Admin", "part": pn})
    CHECKS.append(("Screens A001–A269 + W01–W99", len(ids), 368, "Part 11.25 screen-ID registry (DEC-962): 269 Admin + 99 Website"))
    CHECKS.append(("Screens with a name found in the Parts", len(ids) - missing, 368, "Names scripted from Parts 2.5, 2.7, 9.x, 11.7, 11.16–11.19 and the route CSV"))
    for pid, nm, what in (("UX-AE-01", "Access experience: Platform operator", "Operator navigation preset, operator screens A184–A191, support grants (DEC-624)"),
                          ("UX-AE-02", "Access experience: Tenant workspace", "Tenant navigation preset over the 39 service workspaces and portal (DEC-624)"),
                          ("UX-AE-03", "Access experience: Automation operations", "Automation-ops preset: runs, queues, SLOs, workflow registry (DEC-624)"),
                          ("UX-AE-04", "Access experience: Portfolio oversight", "Portfolio command-centre preset with read-only cross-startup views (DEC-624)")):
        add(pid, "PROTO", nm, what + "; derived from the V12 HTML prototype's audience selector", "R1", "EP-17", size="L")
    CHECKS.append(("Prototype-derived UI items (four access experiences)", 4, 4, "Part 11.7a §11.7.1.3 item 6, DEC-624"))


# KPIs, reports, notifications/templates ----------------------------------------------------
def load_kpi_reports_notifs():
    k = table_rows(r"KPI-\d{2}|KPI-[A-Z0-9]+-[A-Z0-9]+-\d+", 3)
    for kid, (pn, c) in k.items():
        rel = "A2" if "ADV-X2" in kid else ("R2-A" if "V12" in kid or pn.startswith("11.10") else "R1")
        add(kid, "KPI", f"KPI: {c[0]}", f"Formula: {c[1] if len(c) > 1 else ''}; computed, trended and shown on dashboards", rel,
            epic_from_text(c[0], "EP-17"), size="S")
    o = table_rows(r"OKPI-\d{2}", 3)
    for kid, (pn, c) in o.items():
        add(kid, "KPI", f"Optimization KPI: {c[0]}", f"Measured control outcome ({clean(c[1], 80) if len(c) > 1 else ''}); part of OKPI-01…35", "R1", "EP-21", size="S")
    db = table_rows(r"DB-\d{2}", 3)
    for kid, (pn, c) in db.items():
        add(kid, "KPI", f"Operations dashboard: {c[0]}", f"Audience {c[1] if len(c) > 1 else ''}; panels {clean(c[2], 90) if len(c) > 2 else ''}",
            "R1", "EP-21", size="M")
    CHECKS.append(("KPIs (KPI-01…35, KPI-ENH/ADV/V12)", len(k), 79, "Parts 1, 2.6, 9.8b, 11.1b, 11.10a KPI tables"))
    CHECKS.append(("OKPI-01…35", len(o), 35, "Workbook v1.2 'Traceability' OKPI rows"))
    CHECKS.append(("Operations dashboards DB-01…10", len(db), 10, "Part 4.3 dashboard table"))
    rp = table_rows(r"RP-\d{2}", 3)
    for kid, (pn, c) in rp.items():
        add(kid, "REPORT", c[0], f"Report/dashboard view ({c[1] if len(c) > 1 else ''}); scoped, as-of time, export rules RPT-R1…R10", "R1",
            epic_from_text(c[0], "EP-17"), size="M")
    CHECKS.append(("Reports RP-01…30", len(rp), 30, "Part 2.4 reports register"))
    nt = table_rows(r"NT-\d{3}|NT-[A-Z]+-[A-Z0-9]+-\d+", 3)
    for kid, (pn, c) in nt.items():
        add(kid, "NOTIF", f"Notification: {c[0]}", f"Recipients {c[1] if len(c) > 1 else ''}; in-app/email/digest with preferences", part_release(pn) if "ADV" in kid else "R1",
            epic_from_text(c[0], "EP-17"), size="S")
    tp = table_rows(r"TPL-[A-Z0-9-]+", 3)
    for kid, (pn, c) in tp.items():
        rel = part_release(pn)
        if re.match(r"TPL-(EU|EDU|HEALTH|PLAT)", kid): rel = "R3"
        if re.match(r"TPL-(US|UK|AE|SG|AU|GL)-", kid) and not pn.startswith("11.16"): rel = "R4"
        ep = "EP-22" if "-VO-" in kid else ("EP-33" if pn.startswith("11.16") else "EP-24" if re.search(r"PAY|AGC|A2A|PROC", kid) else
                                          "EP-01" if re.fullmatch(r"TPL-\d+", kid) else "EP-03")
        add(kid, "NOTIF", f"Template: {c[0]}", ("Business template (vertical preset)" if re.fullmatch(r"TPL-\d+", kid) else "Approved legal/disclosure or prompt template") + f"; {clean(c[1], 90) if len(c) > 1 else ''}",
            rel, ep, size="S")
    CHECKS.append(("Notifications NT-…", len(nt), 90, "Parts 2.4, 2.6, 9.8a notification tables"))
    CHECKS.append(("Templates TPL-…", len(tp), 152, "Parts 7.4b, 11.15a–e, 11.16d, 11.18a template tables"))


# (k) tables --------------------------------------------------------------------------------
def load_tables():
    n = 0
    for r in csv.DictReader(open(BUILD / "table_index.csv", encoding="utf-8")):
        n += 1
        cols = int(r["columns"] or 0); pol = int(r["policies"] or 0)
        size = "S" if cols <= 6 else "M" if cols <= 12 else "L" if cols <= 20 else "XL"
        if r["imm"] in ("A", "V") and size in ("S", "M"): size = size_up(size)
        t, src = r["table"], r["source"]
        if src.startswith("Part 11.16a"): rel, ep = "INV-R1", "EP-30"
        elif src.startswith("Part 11.16c"): rel, ep = "INV-R2", "EP-32"
        elif src.startswith("Part 11.17"): rel, ep = "R2-B", "EP-24"
        elif src.startswith("Part 11.18"): rel, ep = "R2-B", "EP-22"
        elif src.startswith("Part 11.19"): rel, ep = "R1", epic_from_text(t.replace("_", " "), "EP-01")
        elif "FSD V12" in src: rel, ep = "R2-A", epic_from_text(t.replace("_", " "), "EP-29")
        elif "9.9" in r["ent"]: rel, ep = "A3", epic_from_text(t.replace("_", " "), "EP-21")
        else: rel, ep = "R1", epic_from_text(t.replace("_", " "), "EP-01")
        if t.startswith("inv_"): ep = "EP-33" if re.search(r"cap|kyc|verif|board|securit|grant|debt|esg|owner", t) else ep
        add(t, "TABLE", t, f"{cols} columns, RLS forced {r['rls_forced']}, {pol} policies; migration {r['migration']}; {src}", rel, ep, size=size,
            extra={"columns": cols, "policies": pol, "migration": r["migration"], "source": src})
    CHECKS.append(("Database tables", n, 470, "final/build/table_index.csv; schema.sql"))


# (l) rule packs + jurisdiction activations ----------------------------------------------------
def load_rulepacks():
    n = 0
    for r in csv.DictReader(open(BUILD / "config" / "rulepack_gates.csv", encoding="utf-8")):
        n += 1
        pk = r["pack"]; j = pk.split("-")[1]
        rel = {"IN": "R1", "EU": "R3", "GL": "R2-B"}.get(j, "R4")
        if re.search(r"PAY|AGC|A2A|PROC|VO|REC|COMMIT", pk) and j in ("IN", "GL"): rel = "R2-B"
        if re.search(r"SEC|INV|ADVICE", pk) or r["source"].startswith("Part 11.16"): rel = "INV-R2"
        ep = "EP-22" if re.search(r"VO|REC", pk) else "EP-24" if re.search(r"PAY|AGC|A2A|PROC", pk) else "EP-33" if rel == "INV-R2" else "EP-03"
        size = "XL" if re.search(r"SEC|PAY|AGC|FINPROM|REGD|PROSP", pk) else "L"
        add(pk, "RULEPACK", r["title"][:110], f"Machine-checkable rule pack for {clean(r['jurisdiction'], 80)}; channels {r['channels']}; {r['state']}; owner {r['owner']}",
            rel, ep, size=size, extra={"jurisdiction": j, "source": r["source"]})
    add("RPE-01", "RULEPACK", "Rule-pack engine", "Versioned pack registry, evaluator, expiry fail-closed, counsel sign-off state, CP-0x checks", "R1", "EP-03", size="XL")
    CHECKS.append(("Rule packs", n, 32, "final/build/config/rulepack_gates.csv"))
    m = 0
    for r in csv.DictReader(open(BUILD / "config" / "activation_matrix.csv", encoding="utf-8")):
        m += 1
        j = r["jurisdiction"]
        rel = {"IN": "R1", "EU": "R3"}.get(j, "R4")
        cap = r["capability"]
        if re.search(r"voice|payment|commerce|mandate|bid", cap) and j == "IN": rel = "R2-B"
        if re.search(r"invest|securit", cap): rel = "INV-R2"
        ep = epic_from_text(cap.replace(".", " "), "EP-03")
        add(r["flag"], "JURIS", f"Activation: {cap} in {j}", f"Requires packs {r['required_packs']}; default {r['default']}; enable when {clean(r['can_enable_when'], 90)}; today: {r['status_today']}",
            rel, ep, size="S" if "no pack" in r["packs_drafted"] else "M")
    CHECKS.append(("Jurisdiction activations", m, 70, "final/build/config/activation_matrix.csv"))


# (m)(n)(o)(p) infra, tests, compliance, docs, PM -----------------------------------------------
def load_programme():
    infra = [
        ("ENV-LOCAL", "Local development environment", "Docker compose, seeded fixtures, fake providers", "R0", "S"),
        ("ENV-DEV", "Dev environment (IN)", "Shared integration environment per APP_ENV", "R0", "M"),
        ("ENV-STAGING", "Staging environment (IN)", "Production-like staging with provider sandboxes", "R0", "M"),
        ("ENV-PREPROD", "Pre-production environment", "Release candidate validation and DR rehearsals", "R1", "M"),
        ("ENV-PROD", "Production environment (IN, ap-south-1)", "Production zone stack IN", "R1", "L"),
        ("ENV-RECOVERY", "Recovery environment and DR standby", "Warm standby, WAL archive, PITR (RPO 15 min)", "R1", "L"),
        ("STAMP-IN", "Zone stamp: India (Mumbai)", "Vercel + Supabase + AWS zone stack IN", "R1", "L"),
        ("STAMP-EU", "Zone stamp: EU", "EU zone stack, EU staging copy, residency routing", "R3", "XL"),
        ("STAMP-UK", "Regional stamp: UK", "UK zone stack copy", "R4", "L"),
        ("STAMP-ME", "Regional stamp: Middle East", "UAE zone stack copy", "R4", "L"),
        ("STAMP-APAC", "Regional stamp: APAC", "Singapore/Australia zone stack copy", "R4", "L"),
        ("STAMP-US", "Regional stamp: US", "US zone stack copy", "R4", "L"),
        ("K8S-01", "Managed Kubernetes for IN and EU stacks", "Migration of workers to managed Kubernetes (R3)", "R3", "XL"),
    ]
    for mod in sorted(p.name for p in (BUILD / "terraform" / "modules").iterdir() if p.is_dir()):
        infra.append((f"IAC-{mod}", f"IaC module: {mod}", f"Terraform module {mod} (final/build/terraform/modules)", "R0", "M"))
    for wf in sorted(p.name for p in (BUILD / "ci" / ".github" / "workflows").glob("*.yml")):
        infra.append((f"CI-{wf[:-4]}", f"CI workflow: {wf}", f"GitHub Actions workflow {wf}: build, test, scan, deploy gates", "R0", "M"))
    infra += [
        ("OBS-01", "Observability stack (logs, metrics, traces, alerts)", "CloudWatch/Sentry/OTel pipelines, SLOs and alert routing", "R1", "L"),
        ("OBS-02", "Status page and incident communication", "Public status host, SEV declaration and comms (W45)", "R2-A", "M"),
        ("OBS-03", "24×7 paging and on-call tooling", "Paging tool, rotations, runbooks, game days (DEC-773)", "R2-A", "M"),
        ("SEC-01", "Secrets management and credential references", "Secrets Manager, rotation, CredentialRef only in DB", "R1", "M"),
        ("SEC-02", "WAF, rate limiting and edge protection", "WAF rules, bot control, RL-* rate-limit classes", "R1", "M"),
        ("SEC-03", "Backup, PITR and DR drills", "Logical dumps, PITR, quarterly DR drills (dr-drill.yml)", "R1", "L"),
        ("SEC-04", "SIEM sinks and log drains", "Audit export to SIEM, log drains, retention", "R2-A", "M"),
        ("CFG-ENV", "Environment variable catalogue (51 ENV + 6 FE)", "Fail-closed configuration validation (config/env_catalogue.csv)", "R0", "S"),
        ("CFG-FLAGS", "Feature-flag catalogue (55 flags)", "Flags default OFF in production (config/feature_flags.csv)", "R1", "S"),
        ("REL-01", "Release automation and progressive delivery", "Canary, rollback, migrations ordering (migration_order.csv)", "R1", "M"),
    ]
    for code, nm, what, rel, size in infra:
        add(code, "INFRA", nm, what, rel, PROGRAMME, size=size)
    tests = [
        ("TP-01", "Unit and component test suites", "Unit tests generated with code; coverage gates", "R1", "L"),
        ("TP-02", "API contract tests (OpenAPI 1,122 operations)", "Schema, auth, RLS and error contracts per operation", "R1", "L"),
        ("TP-03", "RLS and tenant-isolation suite (1,610 policies)", "Cross-tenant denial, scope leakage and policy tests", "R1", "XL"),
        ("TP-04", "Combinatorial platform cases (Part 11.21b)", "Pairwise/3-wise parameter catalogue for platform behaviour", "R2-A", "L"),
        ("TP-05", "Combinatorial money, law and safety cases (Part 11.21c)", "Mandates, payments, consent, residency, isolation, resilience", "R2-B", "XL"),
        ("TP-06", "Combinatorial localization, accessibility, performance, AI cases (Part 11.21d)", "Locale, WCAG, load and AI evaluation permutations", "R2-A", "L"),
        ("TP-07", "End-to-end suites and regression (Part 11.21e)", "Persona journeys, regression packs, traceability roll-up", "R2-A", "L"),
        ("TP-08", "Service workflow scenarios (156 AT01 + 1,342 scenarios + 517 step tests)", "V12 workflow acceptance per SKU", "R2-A", "XL"),
        ("TP-09", "Investment workflow scenarios (96 AT01)", "INV workflow acceptance and securities checks", "INV-R1", "L"),
        ("TP-10", "Performance and load testing", "Baseline, stress 3×, soak 24/72 h, noisy neighbour", "R2-A", "L"),
        ("TP-11", "DR and resilience testing (chaos, failover)", "PITR restore, failover, worker crash after checkpoint", "R2-A", "M"),
        ("TP-12", "Security testing (SAST, DAST, dependency, pen-test prep)", "Automated scanning and pen-test readiness", "R1", "L"),
        ("TP-13", "Accessibility testing (WCAG 2.2 AA)", "Automated + manual audit, ACR/VPAT", "R2-A", "M"),
        ("TP-14", "Localization testing (en, hi, de, fr, ar RTL)", "Pseudo-locale, parity CI, RTL mirroring", "R3", "M"),
        ("TP-15", "Prototype-parity regression classes (14)", "TC-V12-J-101…114 production parity", "R1", "S"),
        ("TP-16", "SKU entitlement tests (39 + 24)", "Single-service purchase and entitlement per SKU", "R2-A", "M"),
        ("TP-17", "Voice and recording test programme", "Call flows, consent, recording retention, country activations", "R2-B", "L"),
        ("TP-18", "Advanced capability test programme (X1–X3)", "TC-ADV-X1/X2/X3 suites", "A1", "L"),
        ("TP-19", "UAT with the client and go/no-go", "UAT-E2E-01 and exceptions; release gate votes", "R2-A", "L"),
        ("TP-20", "Global-region and tax test programme", "Region stamps, BYOK, tax lines per market", "R4", "M"),
        ("TP-21", "AI improvement test programme (A2–A4)", "Swarm, tuning loops, red-team before A3", "A3", "M"),
        ("TP-22", "R0 foundation smoke and pipeline tests", "Environment and pipeline verification", "R0", "S"),
        ("TP-23", "EU-region test programme", "EU residency, DPIA controls, de/fr", "R3", "M"),
        ("TP-24", "Investment II securities test programme", "Closing, cap table, securities packs", "INV-R2", "L"),
        ("TP-25", "Advanced growth-intelligence tests (A2)", "TC-ADV-X2 suites", "A2", "M"),
        ("TP-26", "AI improvement A4 verification", "A4 automations acceptance", "A4", "S"),
    ]
    for code, nm, what, rel, size in tests:
        add(code, "TESTP", nm, what, rel, PROGRAMME, size=size, autonomy="Builder-only" if code == "TP-19" else None)
    comp = [
        ("CMP-01", "SOC 2 Type I evidence automation", "Control mapping, evidence collectors, auditor exports", "R2-A", "L"),
        ("CMP-02", "SOC 2 Type II continuous evidence", "≥ 6-month observation evidence and exception tracking", "R3", "L"),
        ("CMP-03", "ISO/IEC 27001 ISMS tooling", "Risk register, SoA, Annex A evidence", "R3", "L"),
        ("CMP-04", "ISO/IEC 27701 privacy extension", "PIMS controls and evidence", "R4", "M"),
        ("CMP-05", "ISO/IEC 42001 AI management system", "AI policy, impact assessment, model inventory evidence", "R4", "M"),
        ("CMP-06", "DPIA hooks and records of processing", "DPIA triggers on new processing; RoPA generation", "R1", "M"),
        ("CMP-07", "EU AI Act logs and transparency file", "Logging, technical documentation, human-oversight records", "R3", "L"),
        ("CMP-08", "DPDP Act 2023 / Rules 2025 controls", "Notice, consent, rights and processor obligations evidence", "R1", "M"),
        ("CMP-09", "Access recertification and separation-of-duties evidence", "Recert campaigns, two-person approval logs", "R2-A", "M"),
        ("CMP-10", "Vulnerability SLA and bug-bounty operations", "Triage, SLA tracking, disclosure", "R2-A", "S"),
        ("CMP-11", "Voice/telecom compliance evidence", "Country registrations, recording consent proofs", "R2-B", "M"),
        ("CMP-12", "Securities and KYC compliance evidence", "Counsel UAT evidence, KYC sandbox logs", "INV-R1", "M"),
        ("CMP-13", "Investment II compliance evidence", "Securities pack evidence, closing audit trail", "INV-R2", "M"),
        ("CMP-14", "Advanced capability governance (X1–X3)", "Model risk and agent governance evidence", "A1", "S"),
        ("CMP-15", "AI improvement governance (A2–A4)", "Tuning-loop guardrail evidence, red-team records", "A2", "S"),
        ("CMP-16", "Foundation security baseline", "Baseline controls and policy-as-code in R0", "R0", "S"),
    ]
    for code, nm, what, rel, size in comp:
        add(code, "COMPL", nm, what, rel, PROGRAMME, size=size)
    for rid, name, _ in S.RELEASES:
        add(f"REL-{rid}", "INFRA", f"Release engineering and deployment: {rid}", f"Environment promotion, pipeline changes, migrations, feature-flag set-up and rollback runbook for {rid} ({name})",
            rid, PROGRAMME, size="M")
        add(f"DOC-{rid}", "DOC", f"Documentation and handover pack: {rid}", f"User/admin guides, runbooks, API docs, training content and monthly handover for {rid} ({name})",
            rid, PROGRAMME, size="M")
        add(f"PM-{rid}", "PM", f"Programme management: {rid}", f"Planning, client reporting, gate reviews, risk and change control for {rid}", rid, PROGRAMME, size="M")


@functools.lru_cache(None)
def build():
    ITEMS.clear(); CHECKS.clear(); FALLBACK_LOG.clear(); POOL_TOTALS.clear()
    load_stories(); load_epics(); load_frs(); load_services(); load_skus(); load_ai(); load_llm(); load_engines(); load_apis()
    load_screens(); load_kpi_reports_notifs(); load_tables(); load_rulepacks(); load_programme()
    ids = collections.Counter((i["type"], i["id"]) for i in ITEMS)
    dup = [k for k, v in ids.items() if v > 1]
    assert not dup, dup[:10]
    allocate()
    return ITEMS


# ------------------------------------------------------------------ costing
POOL_TOTALS = {}
FALLBACK_LOG = []   # (release, carried by, builder-days)


def allocate():
    plan = S.plan(S.REC, 1)
    by_rel = collections.defaultdict(list)
    for it in ITEMS:
        by_rel[it["release"]].append(it)
        for f in ("pd", "agent_pd", "trad_pd", "test_pd", "test_agent_pd", "ovh_pd"):
            it[f] = 0.0
    group_of = {t: v[1] for t, v in TYPES.items()}
    for r in plan:
        items = by_rel[r["id"]]
        assert items, r["id"]
        groups = collections.defaultdict(list)
        for it in items:
            groups[group_of[it["type"]]].append(it)
        direct, test_rows, ovh_rows = [], [], []
        for name, t, s, a in r["rows"]:
            if name.startswith("Added by AI-built delivery"):
                ovh_rows.append((name, s))
            elif name in (A_TD, A_TA):
                test_rows.append((name, t, s, a))
                direct.append((name, t * (1 - TEST_FOLD), s * (1 - TEST_FOLD), a * (1 - TEST_FOLD)))
            else:
                direct.append((name, t, s, a))
            POOL_TOTALS.setdefault(name, [0, 0, 0]);
            POOL_TOTALS[name][0] += t; POOL_TOTALS[name][1] += s; POOL_TOTALS[name][2] += a
        for name, t, s, a in direct:
            spread(POOL_MAP[name], groups, items, t, s, a, "pd", "agent_pd", "trad_pd")
        # 70% of the test pools folded into every item in proportion to its direct builder-days
        base = sum(it["pd"] for it in items)
        tt = sum(x[1] for x in test_rows) * TEST_FOLD; ts = sum(x[2] for x in test_rows) * TEST_FOLD; ta = sum(x[3] for x in test_rows) * TEST_FOLD
        for it in items:
            sh = it["pd"] / base
            it["test_pd"] += ts * sh; it["test_agent_pd"] += ta * sh; it["trad_pd"] += tt * sh
        base2 = sum(it["pd"] + it["test_pd"] for it in items)
        osum = sum(x[1] for x in ovh_rows)
        for it in items:
            it["ovh_pd"] += osum * (it["pd"] + it["test_pd"]) / base2
        # money: identical formulas to solo_v12_model.release_cost
        for it in items:
            it["builder_days"] = it["pd"] + it["test_pd"] + it["ovh_pd"]
            it["agent_days"] = it["agent_pd"] + it["test_agent_pd"]
            it["labour"] = it["builder_days"] * S.DAY_RATE
            it["subs"] = S.SUBS_USD * (it["builder_days"] / S.PROD_DAYS) * S.FX
            it["tokens"] = it["agent_days"] * S.USD_PD * S.FX
            it["cont"] = 0.15 * (it["labour"] + it["tokens"])
            it["total"] = it["labour"] + it["subs"] + it["tokens"] + it["cont"]
            tshare = (it["test_pd"] + it["ovh_pd"] * it["test_pd"] / max(1e-12, it["pd"] + it["test_pd"])) / max(1e-12, it["builder_days"])
            it["test_cost"] = it["total"] * tshare
            it["trad_cost"] = it["trad_pd"] * STAFFED_RATE
            it["avoided"] = it["trad_cost"] - it["total"]
        got = sum(it["total"] for it in items)
        assert abs(got - r["fee"]) < 1e-3, (r["id"], got, r["fee"])


def spread(gshares, groups, items, t, s, a, fs, fa, ft):
    present = {g: w for g, w in gshares.items() if groups.get(g)}
    if not present:
        # Where a release itemises no element of a pool's groups, the work is carried by the FRs it implements, else its stories,
        # else every costed item of the release (FALLBACK_LOG records each case).
        for kind in ("FR", "STORY", None):
            targets = [(it, it["weight"] or 1.0) for it in items if it["type"] not in ("EPIC", "PM", "DOC") and (kind is None or it["type"] == kind)]
            if targets:
                FALLBACK_LOG.append((items[0]["release"], kind or "all items", s))
                _put(targets, t, s, a)
                return
    tot = sum(present.values())
    for g, w in present.items():
        share = w / tot
        members = groups[g]
        ts = GROUP_TYPE_SHARE.get(g)
        if ts:
            bytype = collections.defaultdict(list)
            for it in members:
                bytype[it["type"]].append(it)
            pres = {k: v for k, v in ts.items() if bytype.get(k)}
            pt = sum(pres.values())
            for k, v in pres.items():
                _put([(it, it["weight"]) for it in bytype[k]], t * share * v / pt, s * share * v / pt, a * share * v / pt)
        else:
            _put([(it, it["weight"]) for it in members], t * share, s * share, a * share)


def _put(targets, t, s, a):
    W = sum(w for _, w in targets)
    if W <= 0:
        targets = [(it, 1.0) for it, _ in targets]; W = len(targets)
    for it, w in targets:
        it["trad_pd"] += t * w / W; it["pd"] += s * w / W; it["agent_pd"] += a * w / W


def model_totals():
    p = S.plan(S.REC, 1)
    return {f: sum(r[f] for r in p) for f in ("trad", "pd", "agent_pd", "labour", "subs", "tokens", "cont", "fee")}, p


if __name__ == "__main__":
    items = build()
    T, p = model_totals()
    c = collections.Counter(i["type"] for i in items)
    for t, (lab, _) in TYPES.items():
        tot = sum(i["total"] for i in items if i["type"] == t)
        print(f"{t:9} {lab:40} {c[t]:6,} ₹{tot / 1e5:9.2f} L")
    print("total items", len(items), "sum ₹", round(sum(i["total"] for i in items)), "model ₹", round(T["fee"]))
    print("builder-days", round(sum(i["builder_days"] for i in items), 2), "model", round(T["pd"], 2))
    for ch in CHECKS:
        print(("OK " if ch[1] == ch[2] else "DIFF"), ch)
