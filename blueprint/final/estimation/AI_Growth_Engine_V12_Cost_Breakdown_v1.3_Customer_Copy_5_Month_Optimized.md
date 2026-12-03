# AI Growth Engine (V12 full scope): optimized solo build cost, 5-month build window

*Customer copy v1.3 · one optimized estimate · INR excl. GST · US$ at ₹90 · costs during the build only (no post-production costs)*

## 1. Optimized summary

| # | Cost category | ₹ (excl. GST) | US$ | Share |
|---|---|---|---|---|
| A | Solo builder labour | 1,16,33,628 | 1,29,263 | 83.5% |
| B | API and subscriptions during the build | 19,46,050 | 21,623 | 14.0% |
| C | Platform costs during the build | 3,50,968 | 3,900 | 2.5% |
|  | **TOTAL BUILD COST (optimized, excl. GST)** | **1,39,30,646** | **1,54,785** | **100.0%** |
|  | GST 18% | 25,07,516 | 27,861 |  |
|  | **TOTAL BUILD COST incl. GST** | **1,64,38,162** | **1,82,646** |  |

### 1.1 Category detail

| # | Category detail | ₹ (excl. GST) |
|---|---|---|
| A1 | Builder labour (2,048 builder-days of work content × ₹5,682) | 1,16,33,628 |
| B1 | Claude API usage by background agents | 16,29,250 |
| B2 | AI and developer tool subscriptions, 5 months | 3,16,800 |
| C1 | Staging and sandbox hosting, 5 months | 61,200 |
| C2 | Pre-launch production hosting, months 4–5 | 79,768 |
| C3 | One-time platform set-up items | 2,10,000 |

### 1.2 Key figures

| Key figure | Value |
|---|---|
| Build window | 5 months (Dec 2026 – May 2027) |
| Builder-days of work content | 2,048 |
| AI agent person-days (run by Claude agents) | 2,668 |
| Items built (register, excl. 34 epic roll-ups) | 6,972 |
| Services built end to end | 63 |
| Payment milestones | 7 (see Payment Schedule) |

Not included (by instruction): post-production running costs, maintenance retainer, insurance, third-party legal/audit/certification fees, independent reviewer, contingency.

## 2. A. Solo builder labour

| Release | Builder-days | Builder labour ₹ | AI agent person-days | Build month |
|---|---|---|---|---|
| R0 | 28.3 | 1,60,615 | 36.8 | M1 |
| R1 | 393.8 | 22,37,657 | 513.3 | M1, M2 |
| R2-A | 452.0 | 25,68,013 | 589.0 | M2, M3 |
| R2-B | 226.1 | 12,84,919 | 294.7 | M3 |
| INV-R1 | 159.3 | 9,05,284 | 207.6 | M3, M4 |
| INV-R2 | 115.0 | 6,53,411 | 149.9 | M4 |
| R3 | 94.4 | 5,36,600 | 123.1 | M4 |
| R4 | 44.3 | 2,51,873 | 57.8 | M4 |
| A1 | 172.8 | 9,81,941 | 225.2 | M4, M5 |
| A2 | 190.2 | 10,80,500 | 247.8 | M5 |
| A3 | 153.5 | 8,72,431 | 200.1 | M5 |
| A4 | 17.7 | 1,00,384 | 23.0 | M5 |
| **Total** | **2,047.5** | **1,16,33,628** | **2,668.5** |  |

## 3. B. API and subscriptions during the build (5 months)

| # | Item | $/month | ₹/month | Months | ₹ total |
|---|---|---|---|---|---|
| B2.1 | Claude Max 20x seat 1 (Claude Code, interactive) | 200 | 18,000 | 5 | 90,000 |
| B2.2 | Claude Max 20x seat 2 (parallel agent sessions) | 200 | 18,000 | 5 | 90,000 |
| B2.3 | GitHub Team (1 seat) + Actions minutes | 20 | 1,800 | 5 | 9,000 |
| B2.4 | Figma Professional | 16 | 1,440 | 5 | 7,200 |
| B2.5 | BrowserStack Live | 29 | 2,610 | 5 | 13,050 |
| B2.6 | Sentry Team (dev and staging) | 26 | 2,340 | 5 | 11,700 |
| B2.7 | Google Workspace Business Starter | 7 | 630 | 5 | 3,150 |
| B2.8 | Password manager, 2FA keys, VPN (amortised) | 6 | 540 | 5 | 2,700 |
| B2.9 | Claude Max 20x seat 3 (larger parallel agent fleet) | 200 | 18,000 | 5 | 90,000 |
| B1 | Claude API usage by background agents (2,668 agent person-days × $6.78) |  |  |  | 16,29,250 |
|  | B2 Tool subscriptions (5 months) |  |  |  | 3,16,800 |
|  | Tool subscriptions per month |  |  |  | 63,360 |
|  | **TOTAL API AND SUBSCRIPTIONS** |  |  |  | **19,46,050** |

## 4. C. Platform costs during the build (5 months)

| Group | Item | $/month | ₹/month | Months active | Months | ₹ total |
|---|---|---|---|---|---|---|
| Staging | Vercel Pro (staging) | 20 | 1,800 | M1, M2, M3, M4, M5 | 5 | 9,000 |
| Staging | Supabase Pro (staging project, IN) | 25 | 2,250 | M1, M2, M3, M4, M5 | 5 | 11,250 |
| Staging | AWS ap-south-1 staging (API, workers, Valkey, S3) | 40 | 3,600 | M1, M2, M3, M4, M5 | 5 | 18,000 |
| Staging | Telephony/SMS/payment sandboxes and test numbers | 15 | 1,350 | M1, M2, M3, M4, M5 | 5 | 6,750 |
| Staging | Domain names (≈ 8) | 8 | 720 | M1, M2, M3, M4, M5 | 5 | 3,600 |
| Staging | EU staging copy | 70 | 6,300 | M4, M5 | 2 | 12,600 |
| Production | Production hosting base: Vercel + Supabase + AWS Mumbai (pre-launch) |  | 30,734 | M4, M5 | 2 | 61,468 |
| Production | Point-in-time recovery add-on (pre-launch) |  | 9,150 | M4, M5 | 2 | 18,300 |
| One-time | Hardware security keys (2) |  |  | M1 |  | 10,000 |
| One-time | Telephony numbers set-up per launch country |  |  | M4 |  | 50,000 |
| One-time | Load-test and DR-drill burst infrastructure |  |  | M4 |  | 1,00,000 |
| One-time | Go-live cut-over rehearsal and launch window |  |  | M5 |  | 50,000 |
|  | **TOTAL PLATFORM COSTS** |  |  |  |  | **3,50,968** |

## 5. Month-by-month cost over the 5-month build

| Month | Releases in build | Builder labour ₹ | Claude API ₹ | Tool subscriptions ₹ | Platform ₹ | Month total ₹ | Cumulative ₹ |
|---|---|---|---|---|---|---|---|
| Month 1 | R0, R1 | 23,26,726 | 2,44,388 | 63,360 | 19,720 | 26,54,193 | 26,54,193 |
| Month 2 | R1, R2-A | 23,26,726 | 3,25,850 | 63,360 | 9,720 | 27,25,656 | 53,79,849 |
| Month 3 | R2-A, R2-B, INV-R1 | 23,26,726 | 4,07,312 | 63,360 | 9,720 | 28,07,118 | 81,86,967 |
| Month 4 | INV-R1, INV-R2, R3, R4, A1 | 23,26,726 | 4,07,312 | 63,360 | 2,05,904 | 30,03,302 | 1,11,90,269 |
| Month 5 | A1, A2, A3, A4 | 23,26,726 | 2,44,388 | 63,360 | 1,05,904 | 27,40,377 | 1,39,30,646 |
| **Total** |  | **1,16,33,628** | **16,29,250** | **3,16,800** | **3,50,968** | **1,39,30,646** |  |

## 6. Revised payment schedule

*Labour by milestone; API, subscriptions and platform invoiced at the start of each month at actuals*

| # | Milestone | Labour % | Labour ₹ | API and subscriptions ₹ | Platform ₹ | Invoice excl. GST ₹ | GST 18% ₹ | Invoice incl. GST ₹ | Cumulative excl. GST ₹ |
|---|---|---|---|---|---|---|---|---|---|
| P1 | On signing (mobilisation advance) (incl. month 1 API and platform) | 20.0% | 23,26,726 | 3,07,748 | 19,720 | 26,54,193 | 4,77,755 | 31,31,948 | 26,54,193 |
| P2 | End of month 1 (incl. month 2 API and platform) | 15.0% | 17,45,044 | 3,89,210 | 9,720 | 21,43,974 | 3,85,915 | 25,29,890 | 47,98,167 |
| P3 | End of month 2 (incl. month 3 API and platform) | 15.0% | 17,45,044 | 4,70,672 | 9,720 | 22,25,437 | 4,00,579 | 26,26,015 | 70,23,604 |
| P4 | End of month 3 (incl. month 4 API and platform) | 15.0% | 17,45,044 | 4,70,672 | 2,05,904 | 24,21,621 | 4,35,892 | 28,57,512 | 94,45,225 |
| P5 | End of month 4 (incl. month 5 API and platform) | 15.0% | 17,45,044 | 3,07,748 | 1,05,904 | 21,58,696 | 3,88,565 | 25,47,261 | 1,16,03,920 |
| P6 | Go-live, end of month 5 | 15.0% | 17,45,044 | 0 | 0 | 17,45,044 | 3,14,108 | 20,59,152 | 1,33,48,965 |
| P7 | Acceptance, 30 days after go-live | 5.0% | 5,81,681 | 0 | 0 | 5,81,681 | 1,04,703 | 6,86,384 | 1,39,30,646 |

## 7. Shared platform and items not specific to one service

- **Meaning:** the cost of everything that is built once and used by all 63 services, or that the blueprint does not tie to exactly one service.
- **Rule:** an item is given to a service only when the blueprint links it to exactly one service (service catalogue workflow, agent text or screen ID). Every other item is shared.
- **Shared items include:** login, roles, tenants and billing; the Admin Command Centre and common screens; common APIs and database tables; the AI gateway, RAG, guardrails and evaluation; rule packs and jurisdictions; platform workflows; infrastructure, CI/CD and monitoring; test programmes; compliance, documentation and programme management.
- **Why it is large:** services are thin layers on a common platform. Each service reuses the same identity, data, AI, workflow and UI foundations, so most of the build cost sits in the shared platform.
- Fully loaded cost per service = service-specific cost + equal share of the shared platform (see the last column of Build by Service E2E).

**These shared costs are already inside the total build cost** (they are part of labour, Claude API and tool subscriptions above).

| Type | Label | Shared items | Shared ₹ | Service-specific ₹ |
|---|---|---|---|---|
| STORY | User stories | 1,191 | 4,01,626 | 0 |
| FR | Functional requirements | 2,049 | 7,16,561 | 0 |
| SVC | Automation services | 0 | 0 | 1,19,691 |
| SKU | SKU/plan/bundle configurations | 23 | 9,905 | 41,391 |
| SWF | Service workflows | 0 | 0 | 5,13,020 |
| PWF | Platform workflows | 52 | 4,36,625 | 44,877 |
| AGENT | AI agents | 165 | 9,93,922 | 93,617 |
| AUTO | AI automations | 269 | 5,09,559 | 4,598 |
| LLM | LLM/RAG/AI platform components | 26 | 2,16,568 | 96,977 |
| ENGINE | Platform engines and modules | 62 | 2,63,667 | 7,791 |
| INTEG | Integrations and connectors | 27 | 85,670 | 15,442 |
| API | API operations | 1,054 | 15,13,592 | 54,683 |
| SCREEN | Screens (desktop and mobile) | 332 | 26,76,328 | 1,16,618 |
| UIF | UI foundation and localisation | 7 | 2,99,833 | 0 |
| PROTO | Prototype-derived UI items | 4 | 19,413 | 0 |
| KPI | KPI/OKPI dashboards | 124 | 1,11,017 | 0 |
| REPORT | Reports | 30 | 32,355 | 0 |
| NOTIF | Notifications and templates | 242 | 1,16,755 | 0 |
| TABLE | Database tables | 470 | 2,97,951 | 0 |
| RULEPACK | Rule packs and rule-pack engine | 33 | 2,75,008 | 0 |
| JURIS | Jurisdiction activations | 70 | 94,950 | 0 |
| INFRA | Infrastructure and DevOps | 51 | 10,56,568 | 0 |
| TESTP | Cross-cutting test programmes | 26 | 5,54,798 | 0 |
| COMPL | Compliance/enterprise engineering | 16 | 1,67,742 | 0 |
| DOC | Documentation and handover | 12 | 3,43,161 | 0 |
| PM | Programme management | 12 | 12,77,397 | 0 |
| **Total** |  | **6,347** | **1,24,70,973** | **11,08,705** |

Shared platform share of the build: **91.8%**; service-specific: **8.2%**.

## 8. Build cost by item type

| Type | Label | Items | Builder-days | AI agent person-days | Builder labour ₹ | Claude API (agents) ₹ | Tool subscriptions ₹ | Total build ₹ |
|---|---|---|---|---|---|---|---|---|
| EPIC | Epics/features | 34 | 0 | 0 | 0 | 0 | 0 | 0 |
| STORY | User stories | 1,191 | 52.8 | 153.5 | 2,99,739 | 93,725 | 8,162 | 4,01,626 |
| FR | Functional requirements | 2,049 | 102.7 | 191.9 | 5,83,498 | 1,17,173 | 15,889 | 7,16,561 |
| SVC | Automation services | 63 | 17.0 | 33.3 | 96,730 | 20,326 | 2,634 | 1,19,691 |
| SKU | SKU/plan/bundle configurations | 86 | 7.3 | 14.3 | 41,456 | 8,711 | 1,129 | 51,296 |
| SWF | Service workflows | 252 | 73.0 | 142.7 | 4,14,606 | 87,123 | 11,290 | 5,13,020 |
| PWF | Platform workflows | 58 | 68.5 | 133.9 | 3,89,134 | 81,771 | 10,597 | 4,81,502 |
| AGENT | AI agents | 179 | 170.7 | 149.5 | 9,69,865 | 91,264 | 26,411 | 10,87,540 |
| AUTO | AI automations | 273 | 80.4 | 73.2 | 4,57,024 | 44,688 | 12,445 | 5,14,157 |
| LLM | LLM/RAG/AI platform components | 137 | 49.2 | 42.9 | 2,79,749 | 26,178 | 7,618 | 3,13,545 |
| ENGINE | Platform engines and modules | 66 | 42.9 | 34.6 | 2,43,696 | 21,126 | 6,636 | 2,71,458 |
| INTEG | Integrations and connectors | 31 | 16.0 | 12.8 | 90,812 | 7,827 | 2,473 | 1,01,112 |
| API | API operations | 1,122 | 223.1 | 436.2 | 12,67,429 | 2,66,332 | 34,514 | 15,68,275 |
| SCREEN | Screens (desktop and mobile) | 368 | 422.8 | 533.2 | 24,02,010 | 3,25,526 | 65,410 | 27,92,946 |
| UIF | UI foundation and localisation | 7 | 45.3 | 57.7 | 2,57,579 | 35,239 | 7,014 | 2,99,833 |
| PROTO | Prototype-derived UI items | 4 | 2.9 | 3.7 | 16,696 | 2,263 | 455 | 19,413 |
| KPI | KPI/OKPI dashboards | 124 | 16.8 | 21.2 | 95,478 | 12,939 | 2,600 | 1,11,017 |
| REPORT | Reports | 30 | 4.9 | 6.2 | 27,827 | 3,771 | 758 | 32,355 |
| NOTIF | Notifications and templates | 242 | 17.6 | 22.8 | 1,00,103 | 13,926 | 2,726 | 1,16,755 |
| TABLE | Database tables | 470 | 47.1 | 37.8 | 2,67,599 | 23,065 | 7,287 | 2,97,951 |
| RULEPACK | Rule packs and rule-pack engine | 33 | 39.1 | 76.8 | 2,22,061 | 46,900 | 6,047 | 2,75,008 |
| JURIS | Jurisdiction activations | 70 | 13.5 | 26.9 | 76,442 | 16,427 | 2,082 | 94,950 |
| INFRA | Infrastructure and DevOps | 51 | 168.2 | 122.3 | 9,55,868 | 74,671 | 26,030 | 10,56,568 |
| TESTP | Cross-cutting test programmes | 26 | 79.9 | 145.0 | 4,53,929 | 88,508 | 12,361 | 5,54,798 |
| COMPL | Compliance/enterprise engineering | 16 | 26.7 | 19.3 | 1,51,800 | 11,808 | 4,134 | 1,67,742 |
| DOC | Documentation and handover | 12 | 47.8 | 105.6 | 2,71,324 | 64,448 | 7,389 | 3,43,161 |
| PM | Programme management | 12 | 211.4 | 71.3 | 12,01,174 | 43,514 | 32,710 | 12,77,397 |
| **Total** |  | **7,006** | **2,047.5** | **2,668.5** | **1,16,33,628** | **16,29,250** | **3,16,800** | **1,35,79,678** |

## 9. Build by service, end to end

| Service | Name | Items | End-to-end build ₹ | Fully loaded per service ₹ (incl. equal share of shared platform) |
|---|---|---|---|---|
| SM-SVC-01 | Market & Competitive Intelligence Automation | 14 | 24,686 | 2,22,638 |
| SM-SVC-02 | Global Business Opportunity Discovery Automation | 11 | 10,579 | 2,08,531 |
| SM-SVC-03 | B2B Contact & Decision-Maker Intelligence Automation | 10 | 9,530 | 2,07,482 |
| SM-SVC-04 | Lead Qualification & Intelligent Matching Automation | 14 | 11,418 | 2,09,370 |
| SM-SVC-05 | CRM & Sales Pipeline Automation | 11 | 16,954 | 2,14,906 |
| SM-SVC-06 | Email Marketing & Outreach Automation | 9 | 18,644 | 2,16,595 |
| SM-SVC-07 | WhatsApp Business Marketing Automation | 9 | 11,940 | 2,09,892 |
| SM-SVC-08 | Omnichannel Follow-up & Lead Nurturing Automation | 11 | 15,653 | 2,13,605 |
| SM-SVC-09 | AI Chat, Unified Inbox & Objection Automation | 12 | 10,955 | 2,08,907 |
| SM-SVC-10 | Meeting, Demo & Appointment Automation | 10 | 14,718 | 2,12,669 |
| SM-SVC-11 | Content Marketing Automation | 10 | 10,927 | 2,08,879 |
| SM-SVC-12 | Social Media Publishing & Listening Automation | 12 | 20,751 | 2,18,703 |
| SM-SVC-13 | SEO & Search Visibility Automation | 14 | 19,594 | 2,17,546 |
| SM-SVC-14 | Paid Digital Advertising Automation | 16 | 29,774 | 2,27,726 |
| SM-SVC-15 | Landing Page & Website Lead Intake Automation | 10 | 16,657 | 2,14,608 |
| SM-SVC-16 | Webinar, Event & Referral Acquisition Automation | 12 | 13,546 | 2,11,498 |
| SM-SVC-17 | Proposal & Quotation Automation | 10 | 16,562 | 2,14,514 |
| SM-SVC-18 | Negotiation, Contract & MoU Automation | 16 | 36,814 | 2,34,766 |
| SM-SVC-19 | Tender & Project Bid Automation | 15 | 33,575 | 2,31,527 |
| SM-SVC-20 | Sales Order & Fulfillment Automation | 11 | 20,369 | 2,18,321 |
| SM-SVC-21 | Payment, Invoice & Reconciliation Automation | 10 | 17,666 | 2,15,618 |
| SM-SVC-22 | Customer, Partner & Institutional Onboarding Automation | 16 | 34,344 | 2,32,296 |
| SM-SVC-23 | Customer Retention, Renewal & Feedback Automation | 11 | 13,396 | 2,11,347 |
| SM-SVC-24 | Revenue, Attribution & Sales Forecast Automation | 9 | 11,318 | 2,09,270 |
| SM-SVC-25 | Business Document & Knowledge Intelligence Automation | 13 | 15,577 | 2,13,529 |
| SM-SVC-26 | AI Voice & Intelligent Telephony Automation | 9 | 82,870 | 2,80,822 |
| SM-SVC-27 | Multimodal Creative & Localization Automation | 10 | 11,708 | 2,09,660 |
| SM-SVC-28 | Agentic Commerce & AI-to-AI Business Transaction Automation | 11 | 1,04,377 | 3,02,329 |
| SM-SVC-29 | Account-Based Marketing & Enterprise Buying Group Automation | 10 | 11,819 | 2,09,771 |
| SM-SVC-30 | Conversion Rate Optimization & Intelligent Experimentation Automation | 7 | 9,584 | 2,07,536 |
| SM-SVC-31 | Marketplace & E-commerce Channel Operations Automation | 8 | 17,592 | 2,15,544 |
| SM-SVC-32 | Partner, Distributor & Co-Selling Automation | 10 | 11,568 | 2,09,520 |
| SM-SVC-33 | Customer Service & Support Operations Automation | 11 | 15,503 | 2,13,455 |
| SM-SVC-34 | Product-Led Growth & Usage Intelligence Automation | 10 | 10,305 | 2,08,257 |
| SM-SVC-35 | Brand Reputation & Review Intelligence Automation | 12 | 34,775 | 2,32,727 |
| SM-SVC-36 | AI Sales Enablement & Coaching Automation | 9 | 12,564 | 2,10,516 |
| SM-SVC-37 | Pricing, Offer & Revenue Optimization Automation | 8 | 11,594 | 2,09,546 |
| SM-SVC-38 | SMS, RCS & Business Messaging Automation | 9 | 9,808 | 2,07,760 |
| SM-SVC-39 | Procurement & Supplier Management Automation | 11 | 37,259 | 2,35,211 |
| INV-SVC-01 | Global Funding & Investor Discovery Automation | 6 | 12,063 | 2,10,015 |
| INV-SVC-02 | Investor Intelligence & Qualification Automation | 9 | 12,768 | 2,10,720 |
| INV-SVC-03 | Investor Contact Intelligence Automation | 10 | 16,642 | 2,14,594 |
| INV-SVC-04 | Investor Email Outreach Automation | 10 | 15,919 | 2,13,871 |
| INV-SVC-05 | Investor WhatsApp Engagement Automation | 6 | 10,584 | 2,08,536 |
| INV-SVC-06 | Investor Follow-up & Engagement Sequence Automation | 8 | 11,813 | 2,09,765 |
| INV-SVC-07 | Investor Conversation & Objection Resolution Automation | 9 | 12,768 | 2,10,720 |
| INV-SVC-08 | Investor Meeting & Briefing Automation | 10 | 15,130 | 2,13,082 |
| INV-SVC-09 | Fundraising Pitch & Financial Scenario Automation | 9 | 14,133 | 2,12,085 |
| INV-SVC-10 | Due Diligence & Secure Data Room Automation | 8 | 11,748 | 2,09,700 |
| INV-SVC-11 | Investment Terms, Offers & Agreement Automation | 9 | 16,295 | 2,14,247 |
| INV-SVC-12 | Investment Receipt & Financial Reconciliation Automation | 13 | 21,055 | 2,19,007 |
| INV-SVC-13 | Legal Investment Closing & Statutory Task Automation | 6 | 10,018 | 2,07,970 |
| INV-SVC-14 | Investor Reporting & Capital Lifecycle Automation | 6 | 6,611 | 2,04,563 |
| INV-SVC-15 | Fundraising CRM, Pipeline & Analytics Automation | 7 | 7,278 | 2,05,230 |
| INV-SVC-16 | Private Website Enquiry & Integration Automation | 6 | 6,611 | 2,04,563 |
| INV-SVC-17 | Grant & Non-Dilutive Funding Application Automation | 11 | 9,320 | 2,07,272 |
| INV-SVC-18 | Debt Financing & Credit Readiness Automation | 6 | 8,314 | 2,06,266 |
| INV-SVC-19 | Continuous Fundraising Readiness & Financial Intelligence Automation | 6 | 8,314 | 2,06,266 |
| INV-SVC-20 | Cap Table & Ownership Intelligence Automation | 6 | 7,463 | 2,05,415 |
| INV-SVC-21 | ESG, Climate & Impact Funding Intelligence Automation | 6 | 6,896 | 2,04,848 |
| INV-SVC-22 | Cross-Border Funding Compliance Coordination Automation | 10 | 10,718 | 2,08,670 |
| INV-SVC-23 | Board & Shareholder Governance Automation | 8 | 9,490 | 2,07,441 |
| INV-SVC-24 | Investor Identity, Ownership & Risk Evidence Automation | 9 | 9,478 | 2,07,430 |
| (shared) | Shared platform and items not specific to one service | 6,381 | 1,24,70,973 |  |
| **Total** |  | **7,006** | **1,35,79,678** |  |

## 10. Build by epic, end to end

| Epic | Name | Items | End-to-end build ₹ |
|---|---|---|---|
| EP-01 | Platform foundation, identity reuse and tenancy | 572 | 3,47,107 |
| EP-02 | Product truth and knowledge | 108 | 1,61,716 |
| EP-03 | Consent, privacy, eligibility and compliance | 263 | 3,67,807 |
| EP-04 | AI gateway, cost control and AI quality | 442 | 10,86,016 |
| EP-05 | Market intelligence and discovery | 194 | 2,70,546 |
| EP-06 | Opportunity scoring, contacts and research review | 121 | 1,91,184 |
| EP-07 | CRM, lead capture and Customer 360 | 177 | 2,04,199 |
| EP-08 | Messaging: drafting, email, inbound, sequences, omnichannel | 279 | 3,27,230 |
| EP-09 | Meetings, webinars and demos | 82 | 82,550 |
| EP-10 | WhatsApp and website assistant | 44 | 48,760 |
| EP-11 | Content, SEO and social publishing | 144 | 1,41,457 |
| EP-12 | Campaigns, landing pages, ads and referrals | 193 | 2,48,087 |
| EP-13 | Proposal, quote, negotiation and contract | 174 | 3,07,923 |
| EP-14 | Bids, orders and fulfilment (vertical routes) | 217 | 4,17,847 |
| EP-15 | Payment, closure, revenue and attribution | 152 | 3,19,598 |
| EP-16 | Onboarding, retention, partners and expansion pilots | 206 | 3,41,449 |
| EP-17 | Dashboards, forecast and Command Centre | 295 | 5,78,600 |
| EP-18 | Workflow, autonomy and automation engine | 452 | 6,10,230 |
| EP-19 | Public website and external portal | 229 | 3,03,152 |
| EP-20 | SaaS client lifecycle and portability | 508 | 3,90,801 |
| EP-21 | Release readiness, QA and observability | 404 | 2,23,627 |
| EP-22 | Voice and intelligent telephony | 191 | 5,15,158 |
| EP-23 | SMS, RCS and business messaging | 19 | 51,560 |
| EP-24 | Agentic commerce and AI-to-AI transactions | 202 | 6,14,187 |
| EP-25 | Marketplace and e-commerce channel operations | 12 | 84,965 |
| EP-26 | Procurement and supplier management | 18 | 61,416 |
| EP-27 | Customer service and support operations | 7 | 966 |
| EP-28 | Multimodal creative production | 13 | 58,433 |
| EP-29 | Automation service catalogue, SKU entitlement and metering | 197 | 2,08,953 |
| EP-30 | Investment Automation I: platform, investor-mode website, discovery and engagement | 538 | 7,21,782 |
| EP-31 | Investment Automation II-a: diligence, offers, applications and receipts | 58 | 65,336 |
| EP-32 | Investment closing, investor lifecycle and engagement operations | 209 | 4,31,139 |
| EP-33 | Specialised funding, ownership, governance, verification and securities compliance | 161 | 1,41,009 |
| EP-34 | Global expansion, certification and multi-market operations | 8 | 2,55,220 |
| PRG | Cross-cutting programme (infrastructure, test programmes, compliance, docs, PM) | 117 | 33,99,666 |
| **Total** |  | **7,006** | **1,35,79,678** |

## 11. Tech stack, skills and coding languages

| Area | Technology |
|---|---|
| Frontend: Website and tenant portal | React 18, TypeScript, Vite, React Router, TanStack Query, Zod, design tokens, component library, ICU MessageFormat, CSS logical properties (RTL), responsive layouts, Storybook |
| Frontend: Admin Command Centre | React 18, TypeScript, Vite, data grids, charts, role-aware navigation, OIDC + PKCE via BFF |
| Backend: API and services | Python 3.12, Django 5, Django REST Framework, OpenAPI 3.1, BFF, Celery, Celery Beat, transactional outbox, Policy Decision Point, idempotency keys, signed webhooks |
| Data | PostgreSQL 15 (Supabase), Row-Level Security, pgvector, PL/pgSQL, SQL views and materialised views, migrations (schema.sql), PITR/WAL archiving |
| Cache, queues, files | Valkey, Amazon S3, Amazon SES |
| AI and LLM | Claude Sonnet (primary) and Haiku via provider-neutral model registry, model gateway, tool registry, prompt registry, RAG (chunking, embeddings, pgvector retrieval, reranking, citations), evaluation harness (111 suites), LLM-as-judge, HITL queues, guardrails |
| Voice and messaging | CPaaS voice and SMS/RCS, ASR, TTS, realtime voice, call recording, WhatsApp Business Cloud API, DLT templates |
| Payments and commerce | Licensed payment service provider APIs, mandates, signed agent identity, verifiable credentials, reconciliation |
| Identity and security | OIDC, OAuth 2.0, SAML 2.0, SCIM 2.0, JWT, RBAC/custom roles, AWS KMS, Secrets Manager, WAF, CodeQL, secret scanning, OWASP ZAP |
| Infrastructure and DevOps | Vercel, Supabase, AWS (ECS, EKS, S3, SES, CloudWatch, KMS), Docker, Helm, Terraform/OpenTofu, GitHub Actions, OpenTelemetry, Sentry, Grafana, PagerDuty, Statuspage |
| Testing | pytest, Playwright, Gherkin/behave, k6, axe-core, combinatorial (pairwise/3-way) generators, contract tests (OpenAPI), Chromatic, BrowserStack |
| Compliance | Evidence collectors, policy-as-code, Vanta/Drata, SOC 2, ISO 27001/27701/42001, DPDP, GDPR, EU AI Act, rule packs (YAML/JSON) |
| Documentation | Markdown, OpenAPI docs, developer portal, runbooks |
| Coding languages | TypeScript, JavaScript, Python, SQL, PL/pgSQL, HTML, CSS, HCL (Terraform), YAML, JSON, Bash, Gherkin, Markdown |
| Skills | Product ownership, business analysis, UX/UI design, accessibility, localisation, solution architecture, backend engineering, frontend engineering, API design, data modelling, RLS security, LLM/agent engineering, RAG, prompt engineering, AI evaluation, voice AI, payments engineering, integration engineering, DevOps/SRE, infrastructure as code, observability, application security, penetration-test management, QA automation, performance testing, DR engineering, GRC/compliance, technical writing, delivery management |

## 12. Assumptions

| Assumption | Value |
|---|---|
| FX (₹ per US$) | 90 |
| Builder day rate ₹ | 5,681.82 |
| GST rate | 18% |
| Build window (months) | 5 |
| Optimized builder-days (work content) | 2,047.52 |
| Claude API per agent person-day (US$) | 6.78 |
| Claude Max 20x seats | 3 |
| Estimate basis | Optimized (fastest-solo) case of the V12 cost model; one estimate only |
| Excluded | Post-production running costs, retainer, insurance, third-party legal/audit/certification, independent reviewer, contingency |
| Prices | Provider list prices, Dec 2026; INR excl. GST |

The full item register (6,972 items with builder-days, labour, Claude API and tool subscriptions per item, plus 24 per-type sheets) is in the Excel file of the same name.
