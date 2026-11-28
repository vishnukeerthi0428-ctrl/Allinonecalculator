# AI Growth Engine: Solo-Builder Cost Breakdown for the Full V12 Scope

| Field | Value |
|---|---|
| Document | Solo-builder cost breakdown, v1.0 |
| Date | 28 Nov 2026 |
| Scope priced | Application Blueprint v1.2 (Parts 0–11.25): the original 38-document scope, V11 alignment and advanced A1–A3, and customer revision V12 with every Founder decision DEC-770…791 |
| Builder | One senior full-stack builder using Claude Code and a parallel AI agent fleet |
| Currency | INR, with USD at ₹90 = $1. All amounts exclude GST at 18% unless stated |
| Effort source | Part 11.20 master implementation plan (traditional effort 4,283 / 6,374 / 9,302 person-days) |
| Method | Cost Estimate v1.1 AI-built method (DEC-420) and solo quote v2.0, plus V12 credits; model in `estimation/solo_v12_model.py` |

## 1. Summary

**The honest headline: the full V12 scope is too large for one person to finish in a commercially useful time.** With AI doing a large share of the work, one builder still needs about **3,690 builder-days, or 14.6 years** (range 9.8–21.4 years). The cost is affordable; the calendar is the problem. This document prices the full scope as asked, release by release, and then shows the phased way a solo builder can make it pay (§10).

| Cost element (one-time unless stated) | Low | **Central** | High | USD central | Who pays |
|---|---|---|---|---|---|
| A. Builder fee: labour, AI subscriptions, agent API, 15% contingency (§5) | ₹2.31 Cr | **₹3.44 Cr** | ₹5.01 Cr | $381,717 | Fee to the builder |
| B. Independent second reviewer, 4 days/month (separation of duties) (§7) | ₹0.33 Cr | **₹0.49 Cr** | ₹0.72 Cr | $54,667 | Client, at actuals |
| C. Staging hosting while building (§7) | ₹0.14 Cr | **₹0.21 Cr** | ₹0.30 Cr | $23,020 | Client, at actuals |
| D. Third-party one-time: counsel, audits, certifications, pen tests, translation (§6) | ₹1.70 Cr | **₹3.03 Cr** | ₹4.55 Cr | $336,889 | Client, at actuals |
| **Total one-time (A+B+C+D)** | **₹4.48 Cr** | **₹7.17 Cr** | **₹10.58 Cr** | **$796,293** |  |
| E. Running costs during the build, as each release goes live (§8) | ₹4.98 Cr | **₹14.09 Cr** | ₹33.59 Cr | $1.57 M | Client (recurring) |
| F. Steady-state running after full go-live, per month, incl. solo retainer (§8) | ₹10.55 L | **₹19.27 L** | ₹31.63 L | $21,407 | Client (recurring) |
| Calendar to complete everything | 9.8 yrs | **14.6 yrs** | 21.4 yrs |  |  |

**Quote a solo builder can give (central):** builder fee **₹3.44 Cr + GST** (= ₹4.05 Cr incl. GST), invoiced monthly at about **₹1.96 L per month** for 176 months, plus third-party and hosting costs at actuals (estimate ₹3.73 Cr).

For comparison, the staffed plan of Part 11.20 delivers the same scope in 21 months (8 Sep 2028) for ₹19.11 Cr development. The solo route costs about a third of that in cash but takes about eight times longer.

## 2. Scope being priced

| Item | Count (blueprint v1.2) |
|---|---|
| Automation services and workflows | 39 SM-SVC services with 156 workflows; Investment Automation 24 INV-SVC services with 96 workflows |
| AI agents / automations / platform workflows | 179 / 273 / 58 |
| User stories / executable tests | 1,191 stories (4,269–7,502 SP) / 16,548 tests (13,710 in the consolidated register) |
| API operations / database tables | 1,122 operations (OpenAPI 3.1) / 470 tables, 1,610 RLS policies |
| Screens | 368 (Website and Admin, desktop and mobile) |
| Regions | India (Mumbai) and EU, then UK, Middle East, APAC, US |
| Rule packs for counsel | 27 drafts; each capability activates per jurisdiction only after counsel sign-off |
| Enterprise | SSO/SCIM, developer platform and connectors, SLA tiers 99.9%/99.95%, 24×7 on-call, SOC 2, ISO 27001/27701/42001 |

| Release | Content | Traditional effort pd (L / C / H) |
|---|---|---|
| R0 | Foundation and V12 platform controls | 64 / 88 / 115 |
| R1 | Core platform + SSO/SCIM + developer platform and connectors | 848 / 1,226 / 1,725 |
| R2-A | Full V12 catalogue: 39 services, 156 workflows, billing, SLA tiers, 24×7 set-up, SOC 2 Type I | 910 / 1,407 / 2,173 |
| R2-B | Bounded mandates, agentic commerce and payments, automatic bids, AI voice and recordings | 480 / 704 / 1,022 |
| INV-R1 | Investment Automation I: investor mode, INV-SVC-01…12 | 315 / 496 / 751 |
| INV-R2 | Investment Automation II: INV-SVC-13…24, securities packs | 244 / 358 / 526 |
| R3 | EU region, SOC 2 Type II, ISO 27001, managed Kubernetes, de/fr | 203 / 294 / 411 |
| R4 | Global regions UK/ME/APAC/US, tax engine, Arabic RTL, ISO 27701/42001 | 91 / 138 / 204 |
| A1 | Advanced foundations (X1–X3) | 368 / 538 / 765 |
| A2 | Growth intelligence | 401 / 592 / 847 |
| A3 | Scale | 322 / 478 / 685 |
| A4 | AI improvement | 36 / 55 / 80 |
| **Total** |  | **4,283 / 6,374 / 9,302** |

## 3. Method

1. **Traditional effort** per release is taken from Part 11.20 §11.20.3.2, after its removal of double-counted work (7,908 → 6,374 pd central).
2. **AI acceleration per activity** is the Cost Estimate v1.1 central case (`ai_model.py`): each activity's share of the work (Requirements 7%, UX 6%, Architecture 6%, Backend 27%, Frontend 15%, AI engineering 10%, Test drafting 4%, Test automation 11%, DevOps 6%, PM 5%, Docs 3%) is reduced by the share AI agents take on.
3. **AI overheads are added back:** agent orchestration and specs 4%, human review of AI output 7%, security and provenance review 1.5%, rework of AI defects 3% of traditional effort.
4. **Solo saving:** no team ceremonies or hand-offs, 4% of traditional effort.
5. **V12 blueprint credit (new):** the v1.2 blueprint already ships a validated database schema, an OpenAPI contract, 16,548 test cases and 1,191 Gherkin stories. Remaining builder effort is reduced by: Requirements 50%, Architecture/data 40%, Test drafting 60%, Test automation 15%, Documentation 20%, Backend 5%.
6. **Parallel agent fleet (new):** a second Claude Max seat runs agent sessions in parallel, taking a further 15% of remaining Backend, Frontend, AI and Test-automation work, with 1.5% added for orchestration and merging.
7. **Calendar:** 21 productive days per month; releases built one after another from Mon 7 Dec 2026.
8. **Prices:** builder day ₹5,682 (₹1.25 L per month, senior); agent API $6.78 per agent person-day; contingency 15% of labour and agent API.

| Scenario (central effort) | Builder-days | Calendar | Builder fee |
|---|---|---|---|
| Calibrated (Cost Estimate v1.1 central, no V12 credits) | 4,283 | 17.0 years | ₹3.92 Cr |
| Recommended (blueprint credit + parallel agent fleet) | 3,690 | 14.6 years | ₹3.44 Cr |
| Stretch (high acceleration + credit + larger fleet) | 3,048 | 12.1 years | ₹2.93 Cr |

The **Recommended** scenario is used throughout. As under DEC-420, it is confirmed or corrected at the Sprint 2 calibration gate with measured data.

## 4. Effort and calendar by release (central)

| Release | Traditional pd | Solo builder-days | AI agent person-days | Months | Start | Go-live |
|---|---|---|---|---|---|---|
| R0 | 88 | 51 | 45 | 2.4 | Dec 2026 | Feb 2027 |
| R1 | 1,226 | 710 | 623 | 33.8 | Feb 2027 | Dec 2029 |
| R2-A | 1,407 | 815 | 715 | 38.8 | Dec 2029 | Mar 2033 |
| R2-B | 704 | 408 | 358 | 19.4 | Mar 2033 | Oct 2034 |
| INV-R1 | 496 | 287 | 252 | 13.7 | Oct 2034 | Dec 2035 |
| INV-R2 | 358 | 207 | 182 | 9.9 | Dec 2035 | Oct 2036 |
| R3 | 294 | 170 | 149 | 8.1 | Oct 2036 | Jun 2037 |
| R4 | 138 | 80 | 70 | 3.8 | Jun 2037 | Oct 2037 |
| A1 | 538 | 311 | 273 | 14.8 | Oct 2037 | Dec 2038 |
| A2 | 592 | 343 | 301 | 16.3 | Dec 2038 | May 2040 |
| A3 | 478 | 277 | 243 | 13.2 | May 2040 | Jun 2041 |
| A4 | 55 | 32 | 28 | 1.5 | Jun 2041 | Jul 2041 |
| **Total** | **6,374** | **3,690** | **3,237** | **175.7** | Dec 2026 | **Jul 2041** |

| Effort case | Traditional pd | Builder-days | Months | Years | Finish |
|---|---|---|---|---|---|
| Low | 4,282 | 2,479 | 118 | 9.8 | Oct 2036 |
| Central | 6,374 | 3,690 | 176 | 14.6 | Jul 2041 |
| High | 9,304 | 5,386 | 256 | 21.4 | Apr 2048 |

## 5. Builder fee breakdown

### 5.1 By release (central)

| Release | Builder labour | AI and dev subscriptions | Agent API | Contingency 15% | Builder fee | USD |
|---|---|---|---|---|---|---|
| R0 | ₹2.89 L | ₹1.10 L | ₹0.27 L | ₹0.48 L | **₹4.74 L** | $5,270 |
| R1 | ₹40.33 L | ₹15.33 L | ₹3.80 L | ₹6.62 L | **₹66.08 L** | $73,421 |
| R2-A | ₹46.28 L | ₹17.59 L | ₹4.36 L | ₹7.60 L | **₹75.83 L** | $84,260 |
| R2-B | ₹23.16 L | ₹8.80 L | ₹2.18 L | ₹3.80 L | **₹37.94 L** | $42,160 |
| INV-R1 | ₹16.32 L | ₹6.20 L | ₹1.54 L | ₹2.68 L | **₹26.73 L** | $29,704 |
| INV-R2 | ₹11.78 L | ₹4.48 L | ₹1.11 L | ₹1.93 L | **₹19.30 L** | $21,439 |
| R3 | ₹9.67 L | ₹3.68 L | ₹0.91 L | ₹1.59 L | **₹15.85 L** | $17,607 |
| R4 | ₹4.54 L | ₹1.73 L | ₹0.43 L | ₹0.75 L | **₹7.44 L** | $8,264 |
| A1 | ₹17.70 L | ₹6.73 L | ₹1.67 L | ₹2.90 L | **₹29.00 L** | $32,219 |
| A2 | ₹19.47 L | ₹7.40 L | ₹1.84 L | ₹3.20 L | **₹31.91 L** | $35,453 |
| A3 | ₹15.72 L | ₹5.98 L | ₹1.48 L | ₹2.58 L | **₹25.76 L** | $28,626 |
| A4 | ₹1.81 L | ₹0.69 L | ₹0.17 L | ₹0.30 L | **₹2.96 L** | $3,294 |
| **Total** | **₹209.66 L** | **₹79.70 L** | **₹19.76 L** | **₹34.41 L** | **₹343.55 L** | **$381,717** |

### 5.2 Low / central / high

| Component | Low | Central | High |
|---|---|---|---|
| Builder labour (builder-days × ₹5,682) | ₹1.41 Cr | ₹2.10 Cr | ₹3.06 Cr |
| AI and development subscriptions | ₹0.54 Cr | ₹0.80 Cr | ₹1.16 Cr |
| Agent API (background agents) | ₹0.13 Cr | ₹0.20 Cr | ₹0.29 Cr |
| Contingency | ₹0.23 Cr | ₹0.34 Cr | ₹0.50 Cr |
| **Builder fee** | ₹2.31 Cr | ₹3.44 Cr | ₹5.01 Cr |

### 5.3 Effort by activity (central, all releases)

| Activity | Traditional pd | Builder-days | AI agent person-days | Builder saving |
|---|---|---|---|---|
| Requirements analysis, backlog and user-story drafting | 446 | 94 | 276 | 79% |
| UX/UI design and accessibility | 382 | 268 | 96 | 30% |
| Architecture, security and data design | 382 | 172 | 113 | 55% |
| Backend development (APIs, rules, workflows, data) | 1,721 | 585 | 1,069 | 66% |
| Frontend development (Website and Admin) | 956 | 342 | 590 | 64% |
| AI engineering (agents, gateway, RAG, evaluations) | 637 | 355 | 258 | 44% |
| Test strategy and test-case drafting | 255 | 33 | 182 | 87% |
| Test automation and execution (unit, SIT, UAT, performance, security) | 701 | 284 | 353 | 59% |
| DevOps, infrastructure, observability and release | 382 | 233 | 134 | 39% |
| Project management, ceremonies and reporting | 319 | 253 | 48 | 20% |
| Documentation, training content and handover | 191 | 57 | 119 | 70% |
| Added by AI-built delivery: Agent orchestration, specification and prompt engineering | 0 | 238 | 0 | added |
| Added by AI-built delivery: Human review and verification of AI output | 0 | 417 | 0 | added |
| Added by AI-built delivery: Security, licence and provenance review of AI-generated code | 0 | 89 | 0 | added |
| Added by AI-built delivery: Rework allowance for AI defects | 0 | 179 | 0 | added |
| Added by AI-built delivery: Parallel agent-fleet orchestration and merge | 0 | 89 | 0 | added |
| **Total** | **6,374** | **3,690** | **3,237** | **42%** |

### 5.4 What AI does and what the builder does

| Area | Fully automated by AI agents (builder reviews) | Partially automated (builder leads, AI drafts) | Builder only |
|---|---|---|---|
| Requirements | Story refinement from the 1,191 blueprint stories, Gherkin expansion, traceability updates | Backlog ordering, acceptance with the client | Scope decisions, client sign-off |
| Design | Component variants, design tokens, accessibility checks | Screen layouts for 368 screens | UX decisions, brand |
| Backend | CRUD/API scaffolding from openapi.yaml, migrations from schema.sql, serializers, unit tests | Workflow engine, PDP, billing, mandates, payments | Security-critical paths, money paths, final review |
| Frontend | Screens from the component library, i18n wiring, RTL | Complex flows (approvals, mandates, data room) | Usability review |
| AI | Prompt and evaluation-case generation, golden sets | Agent tools, RAG, gateway policies | Model-registry approvals, safety sign-off |
| Testing | Generated combinatorial cases (2,670 + 6,604 Examples rows) into automated suites | SIT, performance, DR drills | UAT with the client, go/no-go |
| DevOps | Terraform from the IaC outline, CI workflows, dashboards | Region stamps, managed Kubernetes | Production access, secrets, incident command |

## 6. Third-party one-time costs (paid by the client at actuals)

A solo builder cannot replace these. Counsel, auditors, certification bodies and penetration testers must be independent. Amounts are from Part 11.20b §11.20.9.4; they are estimates until quotes arrive.

| # | Item | Release | ₹ L low | ₹ L central | ₹ L high |
|---|---|---|---|---|---|
| X-01 | Counsel review and sign-off of the 11 marketing rule packs | R1 | 1.00 | 1.75 | 2.75 |
| X-02 | Platform-decision legal: Vercel DPA, CRM transfers, edge-transit opinion | R1 | 2.00 | 3.50 | 5.00 |
| X-03 | Penetration test incl. SSO, SCIM, developer host, webhooks, connectors | R1 | 2.00 | 3.25 | 4.50 |
| X-04 | Independent differential-privacy review; DLT registrations | R1 | 1.10 | 1.95 | 2.80 |
| X-05 | Hindi translation of the product chrome | R1 | 0.38 | 0.50 | 0.75 |
| X-06 | Tax adviser and legal review: order form, e-sign, refunds | R2-A | 1.00 | 2.25 | 3.50 |
| X-07 | SOC 2 readiness assessment | R2-A | 3.00 | 5.50 | 8.00 |
| X-08 | SOC 2 Type I audit | R2-A | 9.00 | 18.00 | 27.00 |
| X-09 | Counsel: 8 payment, agent-commerce and procurement packs; portal terms | R2-B | 8.00 | 16.00 | 27.00 |
| X-10 | Pen test: agent gateway, PSP webhooks, approval flows; PSP certification | R2-B | 3.00 | 5.50 | 9.50 |
| X-11 | Voice: counsel per country (6), DPIA, voice pen test, telecom registrations | R2-B | 9.20 | 20.10 | 41.50 |
| X-12 | Investment I: regulatory opinions IN/US/EU/UK, counsel UAT, DPIA, data-room pen test | INV-R1 | 27.50 | 49.75 | 72.00 |
| X-13 | Investment II: counsel for 7 securities packs, KYC sandbox | INV-R2 | 48.80 | 76.40 | 104.00 |
| X-14 | EU: DPIA, EU AI Act file, member-state counsel, Art. 27 representative | R3 | 5.00 | 9.00 | 15.00 |
| X-15 | ISO/IEC 27001 certification | R3 | 8.00 | 14.00 | 20.00 |
| X-16 | EU-stack penetration test | R3 | 1.50 | 2.75 | 4.00 |
| X-17 | German and French translation | R3 | 0.75 | 1.25 | 2.00 |
| X-18 | ISO/IEC 27701 and ISO/IEC 42001 certification | R4 | 10.00 | 20.00 | 30.00 |
| X-19 | Per-market counsel: UK, UAE, Singapore, Australia, US | R4 | 20.00 | 35.00 | 50.00 |
| X-20 | Tax adviser per market (6 markets) | R4 | 6.00 | 12.00 | 18.00 |
| X-21 | Multi-region and BYOK penetration test | R4 | 1.50 | 2.75 | 4.00 |
| X-22 | Arabic translation and RTL legal templates | R4 | 0.38 | 0.75 | 1.25 |
| X-23 | Independent red-team before A3 enablement | A3 | 0.75 | 1.25 | 2.00 |
|  | **Total** |  | **169.86** | **303.20** | **454.55** |

Investment Automation (X-12, X-13) is ₹1.26 Cr central of this, mostly securities counsel. Removing or deferring the investment product is the single largest lever on third-party cost.

## 7. Subscriptions and support while building

### 7.1 Builder's subscriptions (inside the builder fee)

| Subscription | $ / month | ₹ / month | Purpose |
|---|---|---|---|
| Claude Max 20x seat 1 (Claude Code, interactive) | $200 | ₹18,000 | Specs, code, review with the builder |
| Claude Max 20x seat 2 (parallel agent sessions) | $200 | ₹18,000 | Second stream of agent work running in parallel |
| GitHub Team (1 seat) + Actions minutes | $20 | ₹1,800 | Repos, CI/CD, code scanning |
| Figma Professional | $16 | ₹1,440 | UX design (design-heavy months averaged) |
| BrowserStack Live | $29 | ₹2,610 | Cross-browser and device checks |
| Sentry Team (dev and staging) | $26 | ₹2,340 | Error tracking while building |
| Google Workspace Business Starter | $7 | ₹630 | Mail, docs |
| Password manager, 2FA keys, VPN (amortised) | $6 | ₹540 | Builder security hygiene |
| **Total** | **$504** | **₹45,360** | × 176 months = ₹0.80 Cr |

### 7.2 Client-owned staging and support (at actuals)

| Item | Per month | Months (central) | Total (central) |
|---|---|---|---|
| Vercel Pro (staging) | ₹1,800 | 176 | ₹3.16 L |
| Supabase Pro (staging project, IN) | ₹2,250 | 176 | ₹3.95 L |
| AWS ap-south-1 staging (API, workers, Valkey, S3) | ₹3,600 | 176 | ₹6.33 L |
| Telephony/SMS/payment sandboxes and test numbers | ₹1,350 | 176 | ₹2.37 L |
| Domain names (≈ 8) | ₹720 | 176 | ₹1.27 L |
| EU staging copy (from R3 build start) | ₹6,300 | 58 | ₹3.64 L |
| Independent second reviewer: 4 days × ₹7,000 (two-person approval, separation of duties for SOC 2) | ₹28,000 | 176 | ₹49.20 L |
| **Total** |  |  | **₹69.92 L** |

## 8. Running costs (recurring, paid by the client)

Each line starts when the release that needs it goes live. The 10-person sustain team of the staffed plan (B-S33) is replaced by the solo retainer; optional compliance tooling (B-S34) is excluded.

| # | Running line | Starts at | ₹/month low | ₹/month central | ₹/month high | Months live during build | Cost during build (central) |
|---|---|---|---|---|---|---|---|
| B-S01 | Pilot hosting base: Vercel + Supabase + AWS Mumbai, AI, email, monitoring (DEC-422) | R0 | ₹26,105 | ₹30,734 | ₹35,362 | 173 | ₹53.26 L |
| B-S02 | Point-in-time recovery add-on (RPO 15 min) | R0 | ₹8,500 | ₹9,150 | ₹9,800 | 173 | ₹15.86 L |
| B-S03 | Platform decisions IN: standby, WAL archive, log drains, WAF, evaluations, benchmarks | R1 | ₹13,800 | ₹30,900 | ₹48,000 | 139 | ₹43.10 L |
| B-S04 | AI evaluation lines and new-agent tokens | R1 | ₹580 | ₹1,676 | ₹4,586 | 139 | ₹2.34 L |
| B-S05 | Translation maintenance and parity CI | R1 | ₹750 | ₹2,625 | ₹4,500 | 139 | ₹3.66 L |
| B-S06 | Webhook workers, SMS-DLT, status host | R1 | ₹300 | ₹2,000 | ₹3,700 | 139 | ₹2.79 L |
| B-S07 | SLA, status page, paging tool, game days, help maintenance | R1 | ₹5,030 | ₹9,924 | ₹14,818 | 139 | ₹13.84 L |
| B-S08 | Literal-alignment running items | R1 | ₹1,495 | ₹5,808 | ₹10,120 | 139 | ₹8.10 L |
| B-S09 | Status host, help, metric projections | R2-A | ₹300 | ₹3,050 | ₹5,800 | 101 | ₹3.07 L |
| B-S10 | V12 workflow AI, SMS/RCS, agent gateway, workers | R2-A | ₹2,589 | ₹3,725 | ₹4,860 | 101 | ₹3.75 L |
| B-S11 | Logical dumps, SIEM sinks, e-sign envelopes | R2-A | ₹150 | ₹1,050 | ₹1,950 | 101 | ₹1.06 L |
| B-S12 | Annual pen test, bug bounty, audit-sink egress | R2-A | ₹12,500 | ₹35,667 | ₹58,833 | 101 | ₹35.92 L |
| B-S13 | CI and provider sandboxes for the SKU test catalogue | R2-A | ₹0 | ₹3,250 | ₹6,500 | 101 | ₹3.27 L |
| B-S14 | 24×7 on-call: contracted NOC/SOC first line (DEC-773) | R2-A | ₹1,10,000 | ₹1,85,000 | ₹2,60,000 | 101 | ₹186.30 L |
| B-S15 | SOC 2 Type II annual audit, per month | R2-A | ₹1,50,000 | ₹2,62,500 | ₹3,75,000 | 101 | ₹264.35 L |
| B-S16 | Enterprise 99.95% topology uplift (recovered via Enterprise pricing) | R2-A | ₹55,000 | ₹1,02,500 | ₹1,50,000 | 101 | ₹103.22 L |
| B-S17 | Mandates, agentic commerce, payments, bids | R2-B | ₹33,774 | ₹73,314 | ₹1,14,540 | 81 | ₹59.60 L |
| B-S18 | Voice and recordings at 20,000 minutes per month | R2-B | ₹62,734 | ₹1,36,184 | ₹2,79,725 | 81 | ₹110.71 L |
| B-S19 | Voice annual items (counsel review, relabelling, QA sample), per month | R2-B | ₹57,500 | ₹1,15,000 | ₹2,30,000 | 81 | ₹93.49 L |
| B-S20 | Investment Automation I (KYC, e-sign, counsel retainer, AI) | INV-R1 | ₹59,377 | ₹1,21,691 | ₹2,34,472 | 68 | ₹82.29 L |
| B-S21 | Investment Automation II (KYC/KYB, screening, counsel, reviewer, AI) | INV-R2 | ₹95,787 | ₹2,38,957 | ₹5,62,871 | 58 | ₹138.01 L |
| B-S22 | EU stack hosting copy | R3 | ₹8,400 | ₹11,025 | ₹13,650 | 50 | ₹5.47 L |
| B-S23 | EU cell of the platform-decision lines | R3 | ₹11,500 | ₹25,000 | ₹38,500 | 50 | ₹12.41 L |
| B-S24 | EU increment for mandates and commerce | R3 | ₹2,500 | ₹4,650 | ₹7,300 | 50 | ₹2.31 L |
| B-S25 | Managed Kubernetes for IN and EU stacks | R3 | ₹20,000 | ₹40,000 | ₹60,000 | 50 | ₹19.86 L |
| B-S26 | ISO 27001 surveillance audits, per month | R3 | ₹25,000 | ₹45,833 | ₹66,667 | 50 | ₹22.76 L |
| B-S27 | Four further regions: hosting copy + managed Kubernetes | R4 | ₹73,600 | ₹1,23,250 | ₹1,74,600 | 46 | ₹56.50 L |
| B-S28 | Global tax-engine subscription | R4 | ₹15,000 | ₹37,500 | ₹60,000 | 46 | ₹17.19 L |
| B-S29 | Translation maintenance de, fr, ar | R4 | ₹2,250 | ₹5,625 | ₹9,000 | 46 | ₹2.58 L |
| B-S30 | ISO 27701 and 42001 surveillance audits, per month | R4 | ₹33,333 | ₹66,667 | ₹1,00,000 | 46 | ₹30.56 L |
| B-S31 | Advanced X1–X3 running | A1 | ₹12,546 | ₹29,382 | ₹46,218 | 31 | ₹9.11 L |
| B-S32 | AI improvement running A2–A4 | A2 | ₹4,364 | ₹12,986 | ₹21,965 | 15 | ₹1.91 L |
|  | Solo maintenance and enhancement retainer (after full go-live) | All | ₹1,50,000 | ₹1,50,000 | ₹1,50,000 | — | — |
|  | **Total per month at steady state** |  | **₹10,54,764** | **₹19,26,623** | **₹31,63,337** |  | **₹14.09 Cr** during build |

The largest recurring items are the 24×7 NOC/SOC contract, the SOC 2 Type II audit, voice minutes and the investment-product KYC and counsel retainers. A solo route should switch these on **only when the first paying customer needs them**, not at each release gate. That alone avoids most of the running cost during the build.

### 8.1 Run-rate by stage (central, per month)

| After release | Added per month | Cumulative per month | From (central) |
|---|---|---|---|
| R0 | ₹39,884 | ₹39,884 | Feb 2027 |
| R1 | ₹52,933 | ₹92,817 | Dec 2029 |
| R2-A | ₹5,96,742 | ₹6,89,559 | Mar 2033 |
| R2-B | ₹3,24,498 | ₹10,14,057 | Oct 2034 |
| INV-R1 | ₹1,21,691 | ₹11,35,748 | Dec 2035 |
| INV-R2 | ₹2,38,957 | ₹13,74,705 | Oct 2036 |
| R3 | ₹1,26,508 | ₹15,01,213 | Jun 2037 |
| R4 | ₹2,33,042 | ₹17,34,255 | Oct 2037 |
| A1 | ₹29,382 | ₹17,63,637 | Dec 2038 |
| A2 | ₹12,986 | ₹17,76,623 | May 2040 |
| A3 | ₹0 | ₹17,76,623 | Jun 2041 |
| A4 | ₹0 | ₹17,76,623 | Jul 2041 |

## 9. Grand total

|  | Low | Central | High | USD central |
|---|---|---|---|---|
| Builder fee (A) | ₹2.31 Cr | ₹3.44 Cr | ₹5.01 Cr | $381,717 |
| Reviewer + staging (B+C) | ₹0.47 Cr | ₹0.70 Cr | ₹1.02 Cr | $77,687 |
| Third-party one-time (D) | ₹1.70 Cr | ₹3.03 Cr | ₹4.55 Cr | $336,889 |
| **One-time total, excl. GST** | **₹4.48 Cr** | **₹7.17 Cr** | **₹10.58 Cr** | **$796,293** |
| One-time total, incl. 18% GST | ₹5.28 Cr | ₹8.46 Cr | ₹12.48 Cr | $939,626 |
| Running during the build if every line starts at go-live (E) | ₹4.98 Cr | ₹14.09 Cr | ₹33.59 Cr | $1.57 M |
| Running per month after full go-live (F) | ₹10.55 L | ₹19.27 L | ₹31.63 L | $21,407 |

## 10. Making a solo build work: phase it

Build and sell in phases. Each phase is a working product that earns revenue before the next starts, and later phases can be dropped or handed to a team without waste.

| Phase | Releases | Builder-days | Months | Builder fee | Third-party (central) | Ready (central) | Cumulative fee |
|---|---|---|---|---|---|---|---|
| Phase 1: sellable core | R0, R1 | 761 | 36 | ₹70.82 L | ₹10.95 L | Dec 2029 | ₹0.71 Cr |
| Phase 2: full V12 catalogue | R2-A | 815 | 39 | ₹75.83 L | ₹25.75 L | Mar 2033 | ₹1.47 Cr |
| Phase 3: consequential capabilities | R2-B | 408 | 19 | ₹37.94 L | ₹41.60 L | Oct 2034 | ₹1.85 Cr |
| Phase 4: Investment Automation | INV-R1, INV-R2 | 494 | 24 | ₹46.03 L | ₹126.15 L | Oct 2036 | ₹2.31 Cr |
| Phase 5: EU and global, certifications | R3, R4 | 250 | 12 | ₹23.28 L | ₹97.50 L | Oct 2037 | ₹2.54 Cr |
| Phase 6: advanced A1–A4 | A1, A2, A3, A4 | 963 | 46 | ₹89.63 L | ₹1.25 L | Jul 2041 | ₹3.44 Cr |

**Recommended solo commitment:** Phase 1 (R0 + R1): the core platform with SSO/SCIM and the developer platform, about 3 years and ₹0.71 Cr builder fee. Decide at its end whether to continue solo or add builders.

### 10.1 Adding builders shortens the calendar

| Builders (each with the same AI set-up) | Approximate calendar | Builder fee (central) |
|---|---|---|
| 1 | 14.6 years | ₹3.44 Cr |
| 2 | 8.1 years | ₹3.64 Cr |
| 3 | 5.7 years | ₹3.85 Cr |
| 5 | 3.7 years | ₹4.26 Cr |

Coordination costs about 6% more effort per additional builder; fees stay close to the solo figure because the work is the same.

## 11. What a solo builder cannot do alone, and how it is handled

| Requirement | Why solo is not enough | Handled by |
|---|---|---|
| Two-person approval and separation of duties (SOC 2, DEC-779 mandates) | No one may approve their own change or mandate | Independent second reviewer (§7.2); client approvers for mandates |
| 24×7 on-call (DEC-773) | One person cannot cover every hour | Contracted NOC/SOC first line (B-S14); builder is second line in business hours |
| Counsel sign-off of 27 rule packs | Legal opinion must be independent | Counsel at actuals (§6); capabilities stay off until sign-off |
| Penetration tests, audits, certifications | Must be independent | Vendors at actuals (§6) |
| Key-person risk | Illness or exit stops delivery | Code, IaC and runbooks in the client's repository; monthly handover pack; escrow of credentials |

## 12. Payment terms (recommended)

- Builder fee invoiced monthly at about ₹1.96 L + GST, against a monthly progress report (stories done, tests passing, measured AI saving).
- 10% of each release's fee held until its release gate passes.
- Third-party and hosting costs contracted by the client directly, or passed through at cost with receipts.
- Re-estimate at the Sprint 2 calibration gate and at each release gate; the fee per builder-day stays fixed.

## 13. Assumptions and exclusions

- Effort is the Part 11.20 central case; the low and high cases change the calendar and fee proportionally (§4, §5.2).
- AI savings are planning assumptions until measured at the Sprint 2 calibration gate (DEC-420).
- Prices are November 2026 list prices at ₹90 per US dollar; GST is 18%; no inflation over the build period is included. Over a multi-year solo build, expect builder rates and subscriptions to rise.
- Excluded: marketing, sales, customer support staff, office costs, the client's own approvers' time, and per-customer usage beyond the running lines.
- Third-party amounts are estimates until quotes are received (Part 11.20b GAP-1116).

**Status: solo-builder cost breakdown v1.0 complete.**
