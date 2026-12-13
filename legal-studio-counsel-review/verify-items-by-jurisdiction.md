# Legal Studio — counsel review pack: items marked [VERIFY]

Generated 2026-12-13 from `src/lib/legal-studio` (471 tags in total).

## What this is

Legal Studio assembles documents from fixed clause text and per-country rule packs. Wherever that text states a point of law that the drafters could not confirm with certainty — a commencement date, a section number, a threshold, a rate, a filing rule — the statement carries a `[VERIFY]` tag, sometimes with a short note saying what needs checking (for example `[VERIFY commencement date]`). The tag is printed in the generated document so that nobody relies on the point until a qualified lawyer has confirmed it.

This pack lists every tag. Nothing here has been checked, corrected or resolved; each item is reproduced exactly as it stands in the source.

## How to review

For each item, read the context (the statement being made) and the note, then record one of three outcomes:

- **Confirm** — the statement is correct as written for the stated jurisdiction, as at the review date.
- **Correct** — the statement is wrong or out of date. Give the corrected wording and the authority for it.
- **Reject** — the statement should not be made at all (for example it cannot be stated generally, or the point is unsettled). Say why.

Record the outcome in `verify-items.csv` (columns `counsel_status`, `counsel_comment`, `reviewed_by`, `reviewed_on`) or in a marked-up copy of this document. **Every correction must be returned with its item id (VR-0001 …)**, so it can be applied to the right line of source. A lawyer should review only the jurisdictions in which they are qualified.

Notes on reading the pack:

- *Jurisdiction* is taken from the country pack, or from the country key or country test in the code around the statement. Where the country is only named in the sentence, it is marked "inferred". Where none could be determined the item is filed under **General / India** (India is the engine's base law); such a statement may still concern another country, so read the context.
- Text in double curly braces (`{{due_date}}`) and `${…}` is a placeholder filled in when the document is generated.
- Where a statement is only a few words long, the context shows the raw source line instead, prefixed `[source line]`; it may include fragments of code.
- Some statements sit in a shared helper used by several documents; all of those documents are listed.
- 19 of the 471 tags are not legal statements: they are code comments or template wording that merely refers to the tag. They are listed last, for completeness, and need no legal review.

## Summary

| | Count |
|---|---:|
| All `[VERIFY` tags found | 471 |
| Legal statements for review | 452 |
| Engine/template references (no review needed) | 19 |

### Legal statements per jurisdiction

| Jurisdiction | Items |
|---|---:|
| General / India | 128 |
| India (IN) | 92 |
| Qatar (QA) | 34 |
| United States (US) | 19 |
| China (CN) | 18 |
| Saudi Arabia (SA) | 18 |
| United Kingdom (GB) | 17 |
| France (FR) | 14 |
| Mexico (MX) | 11 |
| United Arab Emirates (AE) | 11 |
| South Korea (KR) | 10 |
| Brazil (BR) | 9 |
| Germany (DE) | 9 |
| Singapore (SG) | 9 |
| Australia (AU) | 8 |
| European Union (EU) | 7 |
| Türkiye (TR) | 7 |
| Canada (CA) | 6 |
| South Africa (ZA) | 6 |
| Ireland (IE) | 5 |
| Japan (JP) | 5 |
| Switzerland (CH) | 5 |
| Netherlands (NL) | 4 |
| **Total** | **452** |

### Legal statements per document category

Category codes are those used in the document definitions (`COUNTRY-PACK` = country rule pack, not a document).

| Category | Items |
|---|---:|
| EMP | 74 |
| PRV | 54 |
| COUNTRY-PACK | 42 |
| LIT | 39 |
| GOV | 36 |
| TAX | 26 |
| COM | 22 |
| INC | 20 |
| IP | 20 |
| CMP | 18 |
| COR | 16 |
| REG | 14 |
| TRD | 12 |
| CNS | 10 |
| AI | 9 |
| POL | 8 |
| REC | 8 |
| ACC | 5 |
| SEC | 5 |
| RE | 4 |
| (none) | 3 |
| RSK | 3 |
| TNS | 3 |
| VEN | 1 |
| **Total** | **452** |

## Items by jurisdiction

### General / India — 128 items

#### ACC-02 — Accessibility Audit Report & Remediation Roadmap (category ACC)

- **VR-0316** — note: `[VERIFY]`
  - Context: The disability-equality and accessibility law of ${theCountry(c)} that applies to the product must be confirmed by local counsel [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/acc-02-accessibility-audit-report.ts:230`

#### AI-01 — AI Governance Policy (category AI)

- **VR-0200** — note: `[VERIFY current application dates]`
  - Context: The prohibitions in Article 5 and the AI-literacy duty in Article 4 apply from 2 February 2025; the transparency duties in Article 50 and most obligations for high-risk AI systems apply from 2 August 2026, subject to any deferral adopted by the Union legislature [VERIFY current application dates].
  - Source: `src/lib/legal-studio/documents/w3/ai-01-ai-governance-policy.ts:32`
- **VR-0201** — note: `[VERIFY current amendment]`
  - Context: … and the Digital Personal Data Protection Rules, 2025 (personal data used to build or run AI), the Information Technology Act, 2000 and the Information Technology (Intermediary Guidelines and Digital Media Ethics Code) Rules, 2021, including their requirements on synthetically generated information [VERIFY current amendment], the Consumer Protection Act, 2019 (misleading claims), the Copyright Act, 1957, and the
  - Source: `src/lib/legal-studio/documents/w3/ai-01-ai-governance-policy.ts:40`

#### CMP-07 — Insider Trading Policy & Pre-clearance Form (category POL)

- **VR-0132** — note: `[VERIFY the current cool-off period and plan conditions under regulation 5]`
  - Context: The plan may be implemented only after the cool-off period, for the period and on the terms that regulation 5 sets [VERIFY the current cool-off period and plan conditions under regulation 5], and once approved it is irrevocable and must be implemented without deviation.
  - Source: `src/lib/legal-studio/documents/w2/cmp-07-insider-trading-policy.ts:99`

#### CMP-09 — Competitor Contact Pre-clearance Form (category CMP)

- **VR-0133** — note: `[VERIFY local cartel provisions]`
  - Context: [source line] return m[c.country.code] ?? \`the competition law of ${c.country.article ? 'the ' : ''}${c.country.name} [VERIFY local cartel provisions] \`;
  - Source: `src/lib/legal-studio/documents/w2/cmp-09-competitor-contact-preclearance.ts:36`

#### CMP-10 — Competition Compliance Policy (category POL)

- **VR-0136** — note: `[VERIFY the penalty provisions as amended in 2023 and the related regulations]`
  - Context: … to impose penalties of up to ten per cent of the average of the turnover or income of the enterprise for the last three preceding financial years, which the 2023 amendment extends to global turnover from all products and services, and to hold the officers in charge of the business personally liable [VERIFY the penalty provisions as amended in 2023 and the related regulations].
  - Source: `src/lib/legal-studio/documents/w2/cmp-10-competition-compliance-policy.ts:42`

#### CMP-14 — Compliance Risk Assessment (category CMP)

- **VR-0318** — note: `[VERIFY]`
  - Context: return \`${COMPETITION\_LAW.IN} and, for ${theCountry(c)}, ${local ?? \`the competition law of ${theCountry(c)} [VERIFY]
  - Source: `src/lib/legal-studio/documents/w4/cmp-14-compliance-risk-assessment.ts:51`

#### CMP-15 — Merger Control Filing Analysis (CCI / HSR / EUMR / CMA) (category CMP)

- **VR-0319** — note: `[VERIFY]`
  - Context: In India, communications with an advocate in the course of professional employment are protected by sections 132 to 134 of the Bharatiya Sakshya Adhiniyam, 2023; the protection of communications with in-house counsel is less certain [VERIFY], and in European Union competition proceedings communications with in-house lawyers are n
  - Source: `src/lib/legal-studio/documents/w4/cmp-15-merger-control-analysis.ts:55`
- **VR-0321** — note: `[VERIFY current fee]`
  - Context: The notice is filed on Form I (or Form II where the Regulations require it or the parties choose) through the Commission's electronic filing system, with the prescribed fee [VERIFY current fee].
  - Source: `src/lib/legal-studio/documents/w4/cmp-15-merger-control-analysis.ts:72`
- **VR-0325** — note: `[VERIFY]`
  - Context: The thresholds, and whether filing is mandatory and suspensory, must be confirmed by local counsel against the figures below [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/cmp-15-merger-control-analysis.ts:95`

#### CMP-16 — Dawn Raid Protocol (category CMP)

- **VR-0204** — note: `[VERIFY the main inspection powers in ${theCountry(c)}]`
  - Context: In ${theCountry(c)}, competition, tax, financial, data-protection and criminal authorities may have powers to inspect premises and seize documents, usually on a warrant or written authorisation. External counsel in ${theCountry(c)} will confirm the authority's powers on arrival [VERIFY the main inspection powers in ${theCountry(c)}].
  - Source: `src/lib/legal-studio/documents/w3/cmp-16-dawn-raid-protocol.ts:26`

#### CMP-22 — Fraud Risk Assessment (category CMP)

- **VR-0330** — note: `[VERIFY]`
  - Context: The fraud and false-accounting offences of ${theCountry(c)} apply to conduct there and are confirmed with local counsel [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/cmp-22-fraud-risk-assessment.ts:41`

#### CNS-03 — Subscription & Auto-renewal Compliance Checklist (category CNS)

- **VR-0340** — note: `[VERIFY local auto-renewal rules]`
  - Context: The local consumer-protection law on distance contracts and automatic renewal applies and is confirmed with local counsel before launch [VERIFY local auto-renewal rules].
  - Source: `src/lib/legal-studio/documents/w4/cns-03-subscription-auto-renewal-checklist.ts:63`

#### CNS-04 — DSA Compliance File (Intermediary / Hosting) (category CNS)

- **VR-0342** — note: `[VERIFY scope of the preserved duty]`
  - Context: … + (platform(c) ? ', nor do the additional obligations of online platforms in Section 3 of Chapter III, except the information duty on average monthly active recipients in the Union that Article 19(1) preserves [VERIFY scope of the preserved duty]
  - Source: `src/lib/legal-studio/documents/w4/cns-04-dsa-compliance-file.ts:49`

#### COM-06 — Data Processing Agreement (Processor / Service-Provider Terms) (category PRV)

- **VR-0058** — note: `[VERIFY current version and any registration requirement]`
  - Context: Where the destination is not covered by an adequacy decision of SDAIA, the parties shall rely on the standard contractual clauses issued by SDAIA [VERIFY current version and any registration requirement], which the parties shall execute on request, and the Customer shall carry out any risk as
  - Source: `src/lib/legal-studio/documents/com-06-dpa.ts:277`

#### COM-07 — AI Terms / AI Addendum (category AI)

- **VR-0059** — note: `[VERIFY current amendment and its application to enterprise SaaS]`
  - Context: … ology Act, 2000 and the Information Technology (Intermediary Guidelines and Digital Media Ethics Code) Rules, 2021, as amended, including any requirement to label or identify synthetically generated information and to make reasonable efforts to prevent the hosting or publication of unlawful content [VERIFY current amendment and its application to enterprise SaaS], and shall have regard to the advisories on artificial intelligence issued by the Ministr
  - Source: `src/lib/legal-studio/documents/com-07-ai-addendum.ts:195`

#### COM-09 — Reseller / Channel Partner Agreement (category COM)

- **VR-0137** — note: `[VERIFY]`
  - Context: … ? 'the United Arab Emirates' : 'the Kingdom of Saudi Arabia'}, and the Partner shall not apply for its registration [VERIFY].
  - Source: `src/lib/legal-studio/documents/w2/com-09-reseller-agreement.ts:122`

#### COM-24 — Parent Company Guarantee / Deed of Guarantee (category COM)

- **VR-0211** — note: `[VERIFY current limit]`
  - Context: (a) the Guarantee, together with its other financial commitments, is within the financial commitment limit that applies to it under those rules (currently four hundred per cent of its net worth as on the date of its last audited balance sheet) [VERIFY current limit];
  - Source: `src/lib/legal-studio/documents/w3/com-24-parent-company-guarantee.ts:120`
- **VR-0212** — note: `[VERIFY form and reporting period]`
  - Context: (b) the Guarantee is for a defined amount and period, as the Cap and the Expiry Date provide; and (c) it shall report the issue of this Guarantee, and any invocation of it, to its authorised dealer bank, {{ad\_bank}}, in the form and within the time those regulations prescribe [VERIFY form and reporting period].
  - Source: `src/lib/legal-studio/documents/w3/com-24-parent-company-guarantee.ts:120`

#### COM-26 — Joint Venture / Strategic Alliance Agreement (category COM)

- **VR-0214** — note: `[VERIFY tax treatment of the contractual alliance]`
  - Context: The parties do not intend to form an association of persons or partnership for tax purposes and shall each account for their own share of income; each shall cooperate to avoid that characterisation [VERIFY tax treatment of the contractual alliance].
  - Source: `src/lib/legal-studio/documents/w3/com-26-joint-venture-agreement.ts:119`

#### COM-32 — Escrow Agreement (Source Code / Funds) (category COM)

- **VR-0222** — note: `[VERIFY]`
  - Context: This licence is granted now, under section 30 of the Copyright Act, 1957, and takes effect on release.${us} The parties acknowledge that a moratorium under section 14 of the Insolvency and Bankruptcy Code, 2016 may affect a release that depends on the Depositor's insolvency [VERIFY].
  - Source: `src/lib/legal-studio/documents/w3/com-32-escrow-agreement.ts:83`

#### COR-01 — Shareholders’ Agreement (category COR)

- **VR-0225** — note: `[VERIFY form and time]`
  - Context: … t, which may be altered only by a resolution passed with the consent of all the members of the Company (as the Company is a private company, section 5(4)(a) of the Act), and the Company shall give notice of them to the Registrar in the form and within the time the rules under section 5(5) prescribe [VERIFY form and time].
  - Source: `src/lib/legal-studio/documents/w3/cor-01-shareholders-agreement.ts:198`

#### COR-03 — Share Purchase Agreement (category COR)

- **VR-0226** — note: `[VERIFY whether the thresholds of ${theCountry(c)} are met]`
  - Context: Where the merger control or foreign investment screening law of ${theCountry(c)} requires notification, Closing is conditional on the approval of the competent authority there, and the transaction shall not be implemented before it [VERIFY whether the thresholds of ${theCountry(c)} are met].
  - Source: `src/lib/legal-studio/documents/w3/cor-03-share-purchase-agreement.ts:84`

#### COR-05 — Loan / Inter-Corporate Deposit Agreement (category COR)

- **VR-0229** — note: `[VERIFY the reporting form and time]`
  - Context: … verseas direct investment in the Borrower and has control of it, that the Loan is within its financial commitment limits, that the interest is at arm's length, and that it shall make the Loan through its authorised dealer bank and report it in the form and within the time those directions prescribe [VERIFY the reporting form and time].
  - Source: `src/lib/legal-studio/documents/w3/cor-05-loan-agreement.ts:131`

#### COR-06 — Employee Stock Option Plan (ESOP) (category COR)

- **VR-0232** — note: `[VERIFY the exemption and the tax treatment in ${the}]`
  - Context: Grants to participants in ${the} shall comply with the securities, exchange-control and tax law of ${the}, relying on any exemption for employee share plans that it provides, and the local employer shall operate any payroll withholding and reporting required [VERIFY the exemption and the tax treatment in ${the}].
  - Source: `src/lib/legal-studio/documents/w3/cor-06-esop.ts:118`

#### COR-10 — Business Transfer Agreement (Slump Sale) (category COR)

- **VR-0233** — note: `[VERIFY the rule in ${theCountry(c)}]`
  - Context: const text = law[code] ?? \`the employment law of ${theCountry(c)} on the transfer of a business, which may transfer their employment automatically and require information or consultation [VERIFY the rule in ${theCountry(c)}]
  - Source: `src/lib/legal-studio/documents/w3/cor-10-business-transfer-agreement.ts:80`
- **VR-0234** — note: `[VERIFY the treatment and rate under the applicable state stamp law]`
  - Context: Where the stamp law of the state of {{execution\_state}} (or of any other state where this Agreement is received) treats this Agreement as a conveyance of the Undertaking, the duty shall be paid on it as a conveyance, on the value that law prescribes [VERIFY the treatment and rate under the applicable state stamp law].
  - Source: `src/lib/legal-studio/documents/w3/cor-10-business-transfer-agreement.ts:99`

#### COR-15 — Equity Issuance Log (category COR)

- **VR-0346** — note: `[VERIFY applicability date for the Company]`
  - Context: A private company other than a small company issues securities only in dematerialised form [VERIFY applicability date for the Company];
  - Source: `src/lib/legal-studio/documents/w4/cor-15-equity-issuance-log.ts:34`

#### EMP-01; EMP-02 — Offer Letter; Employment Agreement [shared helper emp-w2-countries.ts: lc] (category EMP)

- **VR-0071** — note: `[VERIFY]`
  - Context: Where the law requires wages to be paid in ${cur}, the amount stated in {{currency}} is paid in ${cur} at the conversion rate on the payment date [VERIFY].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:26`

#### EMP-02 — Employment Agreement (category EMP)

- **VR-0066** — note: `[VERIFY state-specific non-compete requirements before signature]`
  - Context: … yee would be likely to use or disclose Confidential Information. ${holding} This clause applies only to the extent permitted by the law of ${usJurisdiction(c)}, including any requirement as to minimum earnings, advance notice, garden-leave pay or other consideration, which the Company shall satisfy [VERIFY state-specific non-compete requirements before signature].
  - Source: `src/lib/legal-studio/documents/emp-02-employment-agreement.ts:543`

#### EMP-07 — Proprietary Information and Invention Assignment Agreement (category EMP)

- **VR-0069** — note: `[VERIFY enforceability of the assignment of future non-software works by an employee under articles L131-1 and L131-4]`
  - Context: … translation, distribution and commercial exploitation, by all means and on all media known at the date of this Agreement, worldwide and for the full legal term of protection, for the purposes of the Company's business (article L131-3), the remuneration for which is included in the Employee's salary [VERIFY enforceability of the assignment of future non-software works by an employee under articles L131-1 and L131-4].
  - Source: `src/lib/legal-studio/documents/emp-07-piia.ts:122`

#### EMP-10 — Termination / Show-Cause / Warning Letter (category EMP)

- **VR-0149** — note: `[VERIFY rate under the Industrial Relations Code, 2020]`
  - Context: During the suspension you will receive a subsistence allowance at not less than the rate required by the applicable standing orders and law [VERIFY rate under the Industrial Relations Code, 2020], or your full salary if Company policy provides.
  - Source: `src/lib/legal-studio/documents/w2/emp-10-termination-letter.ts:76`

#### EMP-11 — Prevention of Sexual Harassment (POSH) Policy & Acknowledgement (category POL)

- **VR-0150** — note: `[VERIFY the requirement of the district concerned]`
  - Context: Where a state government or District Officer requires the report to be filed online or in a prescribed format, it is filed accordingly [VERIFY the requirement of the district concerned].
  - Source: `src/lib/legal-studio/documents/w2/emp-11-posh-policy.ts:59`
- **VR-0151** — note: `[VERIFY the particulars required by the current rule]`
  - Context: … and their disposal in its annual report (section 22), and the board's report states that the Company has complied with the provisions relating to the constitution of the Internal Committee, with the further particulars of complaints that rule 8(5)(x) of the Companies (Accounts) Rules, 2014 requires [VERIFY the particulars required by the current rule].
  - Source: `src/lib/legal-studio/documents/w2/emp-11-posh-policy.ts:61`

#### EMP-13 — Works Council / Employee Representative Agreement (DE/FR/NL) (category EMP)

- **VR-0152** — note: `[VERIFY the procedure that applies to the establishment]`
  - Context: Where the parties intend any provision to take effect as a collective agreement, it must be concluded with the representative trade-union delegates or under the alternative procedures of the Labour Code, and the Company shall do so before relying on it [VERIFY the procedure that applies to the establishment].
  - Source: `src/lib/legal-studio/documents/w2/emp-13-works-council-agreement.ts:41`

#### EMP-16 — Pay Transparency / Gender Pay Gap Report (category EMP)

- **VR-0351** — note: `[VERIFY local pay-reporting obligations]`
  - Context: No statutory gender pay gap filing in ${theCountry(c)} has been identified for the Company; the authority, form, due date and channel of any local pay-transparency or pay-data report are confirmed with local counsel before filing [VERIFY local pay-reporting obligations].
  - Source: `src/lib/legal-studio/documents/w4/emp-16-pay-gap-report.ts:45`

#### EMP-23 — Full & Final Settlement Statement (category EMP)

- **VR-0244** — note: `[VERIFY the current ceiling]`
  - Context: [source line] const capped = raw \> GRATUITY\_CAP\_INR ? \`, limited to the ceiling of ${money(GRATUITY\_CAP\_INR, 'INR')} notified under the Code [VERIFY the current ceiling] \` : '';
  - Source: `src/lib/legal-studio/documents/w3/emp-23-full-final-settlement.ts:80`

#### EMP-28 — Standing Orders (India) / Works Rules (Japan) / Internal Rules (category EMP)

- **VR-0357** — note: `[VERIFY]`
  - Context: Any duty in {{country\_the}} to consult employee representatives on, or to file or register, internal work rules is confirmed with local counsel and complied with before the Rules take effect [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/emp-28-standing-orders-work-rules.ts:106`

#### GOV-01 — Board Resolution (Authorising Signatory / Transaction) (category GOV)

- **VR-0103** — note: `[VERIFY that the articles of association do not restrict this]`
  - Context: Having disclosed that interest, the interested director(s) took part in the discussion and vote, as permitted to a private company by Notification G.S.R. 464(E) dated 5 June 2015 issued under section 462 of the Act [VERIFY that the articles of association do not restrict this], and the interest is recorded in the minutes.
  - Source: `src/lib/legal-studio/documents/gov-01-board-resolution.ts:160`

#### GOV-10 — Statutory Registers (Members, Directors & KMP, Charges, Contracts with Related Parties) (category GOV)

- **VR-0358** — note: `[VERIFY the preservation period prescribed for each register]`
  - Context: This is version {{register\_version}} of this {{doc\_noun}}. The registers are preserved permanently, together with the source documents for each entry [VERIFY the preservation period prescribed for each register].
  - Source: `src/lib/legal-studio/documents/w4/gov-10-statutory-registers.ts:145`

#### GOV-11 — Corporate Governance Guidelines (category GOV)

- **VR-0251** — note: `[VERIFY that the Company qualifies]`
  - Context: … one person company, a small company, a dormant company or a private company that is a start-up within section 173(5) of the Act and the notifications made under it, so that at least one meeting is held in each half of a calendar year with a gap of not less than ninety days between the two meetings [VERIFY that the Company qualifies];
  - Source: `src/lib/legal-studio/documents/w3/gov-11-corporate-governance-guidelines.ts:105`

#### GOV-12 — New-Country Entity Formation Checklist (category GOV)

- **VR-0360** — note: `[VERIFY local incorporation formalities]`
  - Context: incorporation or registration with the companies registry of ${c.country.name} under: ${c.country.corporate.authority} [VERIFY local incorporation formalities]
  - Source: `src/lib/legal-studio/documents/w4/gov-12-entity-formation-checklist.ts:48`
- **VR-0362** — note: `[VERIFY the limit and computation]`
  - Context: (2) confirm the total financial commitment (equity, debt and guarantees, initially {{investment\_amount}}) is within the overall limit, by reference to the Company's net worth in its last audited balance sheet [VERIFY the limit and computation];
  - Source: `src/lib/legal-studio/documents/w4/gov-12-entity-formation-checklist.ts:68`
- **VR-0363** — note: `[VERIFY the reporting deadline]`
  - Context: (4) have the authorised dealer bank allot a unique identification number to the foreign entity and report the financial commitment in Form FC within the time the Regulations set [VERIFY the reporting deadline];
  - Source: `src/lib/legal-studio/documents/w4/gov-12-entity-formation-checklist.ts:70`

#### GOV-13 — Director Appointment Letter & Consent (India DIR-2) (category GOV)

- **VR-0252** — note: `[VERIFY current periodicity]`
  - Context: … y year; tell the Company Secretary of any change in your other directorships, which must stay within the limits in section 165 of the Act; and file your director KYC (Form DIR-3 KYC) within the period that rule 12A of the Companies (Appointment and Qualification of Directors) Rules, 2014 prescribes [VERIFY current periodicity].
  - Source: `src/lib/legal-studio/documents/w3/gov-13-director-appointment-letter.ts:62`

#### GOV-15 — Notice of General Meeting (AGM / EGM) & Explanatory Statement (category GOV)

- **VR-0255** — note: `[VERIFY that a circular permitting this is in force on the date of the meeting]`
  - Context: The meeting is held through VC in accordance with section 108 of the Act, the rules made under it and the general circulars of the Ministry of Corporate Affairs, beginning with General Circular No. 14/2020 dated 8 April 2020, that permit general meetings through VC [VERIFY that a circular permitting this is in force on the date of the meeting], and the deemed venue of the meeting is {{venue}}.
  - Source: `src/lib/legal-studio/documents/w3/gov-15-general-meeting-notice.ts:49`

#### GOV-17 — Annual Return & Financial Statement Filings Pack (MGT-7 / AOC-4) (category GOV)

- **VR-0364** — note: `[VERIFY the current DIR-3 KYC frequency]`
  - Context: Other annual items in the compliance calendar (Form DPT-3 by 30 June, Form MSME-1 half-yearly where dues to micro and small enterprises are outstanding, and Form DIR-3 KYC for each director [VERIFY the current DIR-3 KYC frequency]) are tracked separately.
  - Source: `src/lib/legal-studio/documents/w4/gov-17-annual-filings-pack.ts:99`

#### GOV-18 — Beneficial Ownership Declaration (BEN-1 / BEN-2; PSC; UBO) (category GOV)

- **VR-0365** — note: `[VERIFY]`
  - Context: A group entity incorporated in {{country\_the}} keeps and files any beneficial-ownership information that the law of {{country\_the}} requires; the threshold and register are confirmed with local counsel [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/gov-18-beneficial-ownership-declaration.ts:60`

#### GOV-20 — Related Party Transaction Approval Note (category GOV)

- **VR-0256** — note: `[VERIFY current scope]`
  - Context: As a private company, the Company may rely on the exemption from the second proviso (related-party members not voting) in notification G.S.R. 464(E) dated 5 June 2015 [VERIFY current scope], but the Board recommends that interested members abstain.
  - Source: `src/lib/legal-studio/documents/w3/gov-20-rpt-approval-note.ts:73`
- **VR-0257** — note: `[VERIFY that the articles of association do not restrict this]`
  - Context: Having disclosed that interest, they took part in the discussion and vote, relying on the exemption available to a private company in notification G.S.R. 464(E) dated 5 June 2015 [VERIFY that the articles of association do not restrict this], and the interest is recorded in the minutes.
  - Source: `src/lib/legal-studio/documents/w3/gov-20-rpt-approval-note.ts:80`

#### GOV-21 — Legal Matter / Board Legal Report (category GOV)

- **VR-0367** — note: `[VERIFY]`
  - Context: Privilege for this report under the law of ${c.country.name} is confirmed with local counsel before it is shared with anyone there [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/gov-21-board-legal-report.ts:27`

#### INC-02 — Breach Notification Matrix (category INC)

- **VR-0370** — note: `[VERIFY commencement of rule 7]`
  - Context: Principal; threshold: any personal data breach (no risk threshold); deadline: intimation without delay, and a detailed report to the Board within seventy-two hours of becoming aware (Digital Personal Data Protection Act, 2023, section 8(6), and Digital Personal Data Protection Rules, 2025, rule 7) [VERIFY commencement of rule 7];
  - Source: `src/lib/legal-studio/documents/w4/inc-02-breach-notification-matrix.ts:41`
- **VR-0371** — note: `[VERIFY]`
  - Context: … : \`form or channel: the regulator's prescribed form or portal; language: ${c.country.localLanguage ?? 'the official language'} unless the regulator accepts English [VERIFY]
  - Source: `src/lib/legal-studio/documents/w4/inc-02-breach-notification-matrix.ts:45`

#### INC-08 — Infrastructure Regulatory Map & NIS2 / CER Applicability Memo (category INC)

- **VR-0379** — note: `[VERIFY]`
  - Context: return \`${india} The extent of legal professional privilege in ${the}, including for in-house counsel, is confirmed with local counsel before this memo is relied on there [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/inc-08-nis2-cer-applicability-memo.ts:54`
- **VR-0382** — note: `[VERIFY transposition status in each Member State]`
  - Context: The national transposing law, competent authority and registration portal for each of the Member States in scope ({{member\_states}}) are confirmed before filing [VERIFY transposition status in each Member State].
  - Source: `src/lib/legal-studio/documents/w4/inc-08-nis2-cer-applicability-memo.ts:200`
- **VR-0387** — note: `[VERIFY]`
  - Context: Any national cyber-security, critical-infrastructure registration or incident-reporting law of ${the} that reaches the services in scope is confirmed with local counsel [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/inc-08-nis2-cer-applicability-memo.ts:222`

#### IP-06 — Software Bill of Materials (SBOM) & Third-party Notices (category IP)

- **VR-0259** — note: `[VERIFY]`
  - Context: [source line] x.version ? \`version ${x.version}\` : 'version not stated', x.licence ? \`licence: ${x.licence}\` : 'licence: not yet identified [VERIFY] ',
  - Source: `src/lib/legal-studio/documents/w3/ip-06-sbom-third-party-notices.ts:38`

#### IP-10 — Freedom-to-Operate (FTO) Memo (category IP)

- **VR-0388** — note: `[VERIFY]`
  - Context: The national infringement acts, the available exceptions, the forum and the procedure to challenge validity are confirmed with local patent counsel before launch in ${the} [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/ip-10-fto-memo.ts:69`

#### IP-11 — Trade Secret Register (category IP)

- **VR-0389** — note: `[VERIFY]`
  - Context: In ${the}, the conditions for protection of trade secrets, and the evidence of secrecy measures a court expects, are confirmed with local counsel [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/ip-11-trade-secret-register.ts:44`

#### LIT-01 — Legal Hold Notice & Custodian Acknowledgement (category LIT)

- **VR-0119** — note: `[VERIFY commencement and section references]`
  - Context: … or liability, and to establish, exercise and enforce its legal rights and claims, as permitted by the Information Technology Act, 2000 and the rules made under it and, as its provisions come into force, by the Digital Personal Data Protection Act, 2023 (including section 7(i) and section 17(1)(a)) [VERIFY commencement and section references].
  - Source: `src/lib/legal-studio/documents/lit-01-legal-hold.ts:81`

#### LIT-04 — Settlement Agreement (Commercial Dispute) (category LIT)

- **VR-0160** — note: `[VERIFY state court-fees law]`
  - Context: If the Proceedings have been referred for settlement under section 89 of that Code, the parties shall place this Agreement before the court through the mode to which they were referred, and the claimant may apply for any refund of court fees that the applicable court-fees law allows [VERIFY state court-fees law].
  - Source: `src/lib/legal-studio/documents/w2/lit-04-settlement-agreement.ts:55`
- **VR-0161** — note: `[VERIFY whether, and at what rate, tax is deductible on this payment on its facts]`
  - Context: … on a payment to a non-resident, at the rate reduced by the applicable Double Taxation Avoidance Agreement where the Counterparty provides a valid tax residency certificate, Form 10F and any other document the law requires before the payment date' : ''} [VERIFY whether, and at what rate, tax is deductible on this payment on its facts].
  - Source: `src/lib/legal-studio/documents/w2/lit-04-settlement-agreement.ts:80`
- **VR-0162** — note: `[VERIFY the indirect-tax treatment on the facts]`
  - Context: If any competent authority determines that goods and services tax or any other indirect tax is payable on it, ${payee(c)} shall issue a valid tax invoice and ${payer(c)} shall pay that tax in addition [VERIFY the indirect-tax treatment on the facts].
  - Source: `src/lib/legal-studio/documents/w2/lit-04-settlement-agreement.ts:172`

#### LIT-06 — Outside Counsel / Forensic Engagement Letter (privileged) (category LIT)

- **VR-0165** — note: `[VERIFY the position under the law of ${theCountry(c)}]`
  - Context: … essional secrecy and differs from common-law privilege: in proceedings before the European Commission, it does not extend to communications with in-house lawyers (Case C-550/07 P, Akzo Nobel Chemicals), and documents held by the client rather than by Counsel may have limited protection from seizure [VERIFY the position under the law of ${theCountry(c)}].
  - Source: `src/lib/legal-studio/documents/w2/lit-06-counsel-engagement-letter.ts:31`
- **VR-0166** — note: `[VERIFY the position under the law of ${theCountry(c)}]`
  - Context: In ${theCountry(c)}, the extent to which communications with Counsel and the work of experts engaged by Counsel are protected from disclosure depends on the law of ${theCountry(c)}, and Counsel will advise on it at the outset [VERIFY the position under the law of ${theCountry(c)}].
  - Source: `src/lib/legal-studio/documents/w2/lit-06-counsel-engagement-letter.ts:33`

#### LIT-08 — Common Interest / Joint Defence Agreement (category LIT)

- **VR-0169** — note: `[VERIFY the position under the law of ${theCountry(c)}]`
  - Context: In ${theCountry(c)}, the confidentiality of lawyer-client communications rests on the lawyer's duty of professional secrecy rather than on a common-law privilege, and a common-interest privilege as such may not be recognised [VERIFY the position under the law of ${theCountry(c)}];
  - Source: `src/lib/legal-studio/documents/w2/lit-08-common-interest-agreement.ts:35`
- **VR-0170** — note: `[VERIFY]`
  - Context: In ${theCountry(c)}, the recognition of privilege for material shared between parties with a common interest depends on the law of ${theCountry(c)} [VERIFY], and the parties rely in addition on the contractual obligations in this Agreement.
  - Source: `src/lib/legal-studio/documents/w2/lit-08-common-interest-agreement.ts:37`

#### LIT-16 — Cross-border Discovery Protocol (category LIT)

- **VR-0391** — note: `[VERIFY]`
  - Context: Whether ${the} has a blocking statute, a data-transfer restriction or secrecy law that affects the collection or production of evidence held there is confirmed with local counsel before any collection [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/lit-16-cross-border-discovery-protocol.ts:59`

#### LIT-18 — Vakalatnama / Power of Attorney for Litigation (category LIT)

- **VR-0279** — note: `[VERIFY the amounts for the Court concerned]`
  - Context: Welfare Fund stamp required by the Advocates' Welfare Fund Act, 2001 or the corresponding law of that State, before it is filed [VERIFY the amounts for the Court concerned].
  - Source: `src/lib/legal-studio/documents/w3/lit-18-vakalatnama.ts:72`

#### LIT-19 — Affidavit / Statutory Declaration / Undertaking (category LIT)

- **VR-0280** — note: `[VERIFY the amount]`
  - Context: As it is given to a person other than a court, it shall be executed on non-judicial stamp paper (or e-stamp) of the value, if any, that the Stamp Act of {{execution\_state}} requires [VERIFY the amount].
  - Source: `src/lib/legal-studio/documents/w3/lit-19-affidavit-declaration-undertaking.ts:92`
- **VR-0282** — note: `[VERIFY]`
  - Context: As it is made for filing in a court, it is not executed on stamp paper unless the rules of that court require it [VERIFY].
  - Source: `src/lib/legal-studio/documents/w3/lit-19-affidavit-declaration-undertaking.ts:98`
- **VR-0283** — note: `[VERIFY the amount]`
  - Context: As it is not made for filing in a court, it shall be executed on non-judicial stamp paper (or e-stamp) of the value the Stamp Act of {{execution\_state}} requires [VERIFY the amount].
  - Source: `src/lib/legal-studio/documents/w3/lit-19-affidavit-declaration-undertaking.ts:98`
- **VR-0284** — note: `[VERIFY]`
  - Context: The deponent shall confirm with the receiving court or authority, before signing, whether it requires a particular form or witness [VERIFY].
  - Source: `src/lib/legal-studio/documents/w3/lit-19-affidavit-declaration-undertaking.ts:100`

#### LIT-21 — Mediation / Pre-institution Mediation Application (category LIT)

- **VR-0285** — note: `[VERIFY current form and fee of the Authority]`
  - Context: Where the Authority requires its own application form (Form 1 under the Rules), this ${D} is submitted as the statement annexed to that form, and its contents are to be read into it [VERIFY current form and fee of the Authority].
  - Source: `src/lib/legal-studio/documents/w3/lit-21-mediation-application.ts:66`
- **VR-0286** — note: `[VERIFY that the relevant provisions of the Mediation Act are in force on the date of this ${D}]`
  - Context: The Applicant requests pre-litigation mediation of the dispute described below under section 5 of the Mediation Act, 2023 (the "Mediation Act"), before {{authority\_name}} as the mediation service provider [VERIFY that the relevant provisions of the Mediation Act are in force on the date of this ${D}].
  - Source: `src/lib/legal-studio/documents/w3/lit-21-mediation-application.ts:69`
- **VR-0287** — note: `[VERIFY ratification status at the date of settlement]`
  - Context: India has signed, but not ratified, the United Nations Convention on International Settlement Agreements Resulting from Mediation (the Singapore Convention on Mediation) [VERIFY ratification status at the date of settlement].
  - Source: `src/lib/legal-studio/documents/w3/lit-21-mediation-application.ts:120`

#### PRV-02 — Employee & Candidate Privacy Notice (category PRV)

- **VR-0173** — note: `[VERIFY date from which the high-risk obligations apply, as amended]`
  - Context: … d to make or assist decisions about you (article 26(11)); and, where a decision based on its output produces legal effects or similarly significantly affects you, you may ask us for a clear and meaningful explanation of the role of the AI system in the decision and of its main elements (article 86) [VERIFY date from which the high-risk obligations apply, as amended].
  - Source: `src/lib/legal-studio/documents/w2/prv-02-employee-privacy-notice.ts:74`

#### PRV-04 — Intra-Group Data Transfer Agreement (IGDTA) (category PRV)

- **VR-0176** — note: `[VERIFY current thresholds and exemptions]`
  - Context: … nsent where required (article 39); and (c) confirmed that the transfer does not exceed the volume thresholds, and does not involve important data or critical information infrastructure, that would require a different mechanism under the Provisions on Promoting and Regulating Cross-Border Data Flows [VERIFY current thresholds and exemptions].
  - Source: `src/lib/legal-studio/documents/w2/prv-04-intra-group-transfer-agreement.ts:66`

#### PRV-09 — Data Subject / Data Principal Request Response Letter (category PRV)

- **VR-0178** — note: `[VERIFY the response period and its commencement]`
  - Context: Under ${p.law}, our response is due by ${due}${p.verify ? ' [VERIFY the response period and its commencement]
  - Source: `src/lib/legal-studio/documents/w2/prv-09-data-subject-request-response.ts:112`

#### PRV-10 — Personal Data Breach Notification – Regulator (category INC)

- **VR-0179** — note: `[VERIFY that rule 7 is in force on the date of this notification and the channel the Board prescribes]`
  - Context: … nal Data Protection Rules, 2025, which require a Data Fiduciary to intimate a personal data breach to the Board without delay and to give the Board, within seventy-two (72) hours of becoming aware of it (or any longer period the Board allows on request), the detailed information that rule describes [VERIFY that rule 7 is in force on the date of this notification and the channel the Board prescribes].
  - Source: `src/lib/legal-studio/documents/w2/prv-10-breach-notification-regulator.ts:60`

#### PRV-13 — Record of Processing Activities (RoPA) (category PRV)

- **VR-0392** — note: `[VERIFY]`
  - Context: Whether ${c.country.privacy.law} requires a record of processing activities, and in what form, is confirmed with local counsel [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/prv-13-ropa.ts:58`

#### PRV-14 — Data Protection Impact Assessment (DPIA) (category PRV)

- **VR-0393** — note: `[VERIFY the rule and its commencement]`
  - Context: … so a Data Protection Impact Assessment is mandatory (Digital Personal Data Protection Act, 2023, s. 10(2)(c)(i)); the Digital Personal Data Protection Rules, 2025 require it, with an audit, at least once every twelve months, and the significant observations are reported to the Data Protection Board [VERIFY the rule and its commencement].
  - Source: `src/lib/legal-studio/documents/w4/prv-14-dpia.ts:25`
- **VR-0394** — note: `[VERIFY]`
  - Context: Whether ${c.country.privacy.law} requires an impact assessment for this processing, and whether ${c.country.privacy.regulator} must be consulted, is confirmed with local counsel [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/prv-14-dpia.ts:39`

#### PRV-15 — Legitimate Interests Assessment (LIA) (category PRV)

- **VR-0397** — note: `[VERIFY]`
  - Context: Whether ${c.country.privacy.law} recognises legitimate interests as a lawful basis, and on what conditions, is confirmed by local counsel before reliance [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/prv-15-legitimate-interests-assessment.ts:74`

#### PRV-18 — DPO / Supervisory Authority Registration Filing (category PRV)

- **VR-0412** — note: `[VERIFY]`
  - Context: Whether ${c.country.privacy.law} requires a registration of the controller, or a notification of its Data Protection Officer, to ${c.country.privacy.regulator}, and in which form, is confirmed by local counsel before filing [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/prv-18-dpo-registration-filing.ts:128`
- **VR-0413** — note: `[VERIFY]`
  - Context: Whether ${c.country.privacy.law} requires a registration of the controller, or a notification of its Data Protection Officer, to ${c.country.privacy.regulator}, and in which form, is confirmed by local counsel before filing [VERIFY].\`, channel: 'the channel the authority prescribes [VERIFY]
  - Source: `src/lib/legal-studio/documents/w4/prv-18-dpo-registration-filing.ts:129`
- **VR-0414** — note: `[VERIFY]`
  - Context: [source line] channel: 'the channel the authority prescribes [VERIFY]', due: 'the period the law prescribes [VERIFY] ',
  - Source: `src/lib/legal-studio/documents/w4/prv-18-dpo-registration-filing.ts:130`
- **VR-0415** — note: `[VERIFY]`
  - Context: [source line] due: 'the period the law prescribes [VERIFY]', fee: 'Any fee is confirmed with the authority [VERIFY] .',
  - Source: `src/lib/legal-studio/documents/w4/prv-18-dpo-registration-filing.ts:131`
- **VR-0416** — note: `[VERIFY current amount]`
  - Context: … : tier === 'tier2' ? 'Tier 2 (small and medium organisations)' : 'Tier 3 (large organisations)'} is ${fees[tier] ?? ''} a year [VERIFY current amount]${c.
  - Source: `src/lib/legal-studio/documents/w4/prv-18-dpo-registration-filing.ts:139`

#### PRV-25 — China Cross-border Filings Pack (Standard Contract / Security Assessment / Certification) (category PRV)

- **VR-0421** — note: `[VERIFY]`
  - Context: The transfer does not begin until the CAC has issued a written approval. Channel: the CAC online data export declaration system [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/prv-25-china-cross-border-filings.ts:86`
- **VR-0422** — note: `[VERIFY]`
  - Context: An approval is valid for three years from its issue; an extension is applied for within the period before expiry that the 2024 Provisions set [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/prv-25-china-cross-border-filings.ts:86`
- **VR-0423** — note: `[VERIFY title and commencement]`
  - Context: … y, or the overseas recipient, obtains personal information protection certification from a professional institution accredited for that purpose under the measures for the certification of outbound transfers of personal information issued by the CAC and the State Administration for Market Regulation [VERIFY title and commencement].
  - Source: `src/lib/legal-studio/documents/w4/prv-25-china-cross-border-filings.ts:87`

#### PRV-27 — Children’s Data & Education Use Policy (category PRV)

- **VR-0294** — note: `[VERIFY the age for ${theCountry(c)}]`
  - Context: … under article 8 of the GDPR' : ''}, which the Privacy Office records for each country before the education services are offered there [VERIFY the age for ${theCountry(c)}]
  - Source: `src/lib/legal-studio/documents/w3/prv-27-childrens-data-policy.ts:44`

#### RE-02 — Co-working / Serviced Office Agreement (category RE)

- **VR-0297** — note: `[VERIFY whether a serviced-office agreement is treated as a leave and licence]`
  - Context: … eave and licence of premises in Maharashtra is chargeable to stamp duty under article 36A of Schedule I to the Maharashtra Stamp Act and must be registered under section 55 of the Maharashtra Rent Control Act, 1999; the parties shall stamp and register this Agreement accordingly if it is so treated [VERIFY whether a serviced-office agreement is treated as a leave and licence].
  - Source: `src/lib/legal-studio/documents/w3/re-02-coworking-serviced-office-agreement.ts:140`

#### RE-03 — Facility Management / Housekeeping Services Agreement (category RE)

- **VR-0298** — note: `[VERIFY the registration and licensing thresholds under the OSH Code and the rules of the state in which the Site is located]`
  - Context: Where the contract-labour provisions of the OSH Code apply to Vouli IQ's establishment, Vouli IQ, as principal employer, shall hold any registration those provisions require, and the Contractor shall give Vouli IQ the particulars and documents it needs to obtain and maintain it [VERIFY the registration and licensing thresholds under the OSH Code and the rules of the state in which the Site is located].
  - Source: `src/lib/legal-studio/documents/w3/re-03-facility-management-agreement.ts:54`

#### REC-01 — Records Retention Schedule (category REC)

- **VR-0429** — note: `[VERIFY]`
  - Context: return \`${c.country.name}: the minimum periods for corporate, tax, employment and other records in ${theCountry(c)} are confirmed by local counsel and entered for each record class before the schedule is applied there [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/rec-01-records-retention-schedule.ts:54`

#### REC-02 — Records Management Policy (category REC)

- **VR-0300** — note: `[VERIFY local retention periods]`
  - Context: In ${theCountry(c)}, Records are kept for at least the periods the corporate, tax, employment and sector law of ${theCountry(c)} requires, as recorded in the country annex to the Retention Schedule [VERIFY local retention periods].
  - Source: `src/lib/legal-studio/documents/w3/rec-02-records-management-policy.ts:64`
- **VR-0303** — note: `[VERIFY the retention period under the Rules]`
  - Context: … and its retention is not required by law, as section 8(7) of the Digital Personal Data Protection Act, 2023 requires, and in accordance with the Digital Personal Data Protection Rules, 2025, including any minimum period for which the Rules require personal data, traffic data and logs to be retained [VERIFY the retention period under the Rules].
  - Source: `src/lib/legal-studio/documents/w3/rec-02-records-management-policy.ts:76`

#### REG-04 — Content & Acceptable Use Policy (Trust & Safety) (category TNS)

- **VR-0184** — note: `[VERIFY current timelines under the IT Rules as amended]`
  - Context: … ours, and a complaint by or on behalf of an individual about Content that exposes their private area, shows them in full or partial nudity or a sexual act, or is an impersonation including an artificially morphed image, is acted on within twenty-four (24) hours by removing or disabling access to it [VERIFY current timelines under the IT Rules as amended].
  - Source: `src/lib/legal-studio/documents/w2/reg-04-content-acceptable-use-policy.ts:138`

#### REG-08 — Lobbying Registration & Disclosure (US LDA / EU Transparency Register) (category REG)

- **VR-0430** — note: `[VERIFY the annual-update window set by the Secretariat]`
  - Context: The registration is updated at least once a year, with cost data for the last closed financial year, and without delay whenever the registered information changes [VERIFY the annual-update window set by the Secretariat].
  - Source: `src/lib/legal-studio/documents/w4/reg-08-lobbying-registration-disclosure.ts:61`
- **VR-0431** — note: `[VERIFY the current filing portal and credentials]`
  - Context: ? 'electronically, through the lobbying disclosure filing system of the Senate and the House [VERIFY the current filing portal and credentials]
  - Source: `src/lib/legal-studio/documents/w4/reg-08-lobbying-registration-disclosure.ts:84`

#### REG-10 — Sector Obligations Register & Regulated Deal Sector Checklist (category REG)

- **VR-0435** — note: `[VERIFY the version in force]`
  - Context: confirm which RBI direction applies to the customer, including the Master Direction on Outsourcing of Information Technology Services (2023) [VERIFY the version in force]
  - Source: `src/lib/legal-studio/documents/w4/reg-10-sector-obligations-register.ts:56`
- **VR-0437** — note: `[VERIFY the regulations in force]`
  - Context: confirm whether the services are an outsourced activity under the IRDAI regulations on outsourcing by insurers, and which activities may not be outsourced [VERIFY the regulations in force]
  - Source: `src/lib/legal-studio/documents/w4/reg-10-sector-obligations-register.ts:73`
- **VR-0438** — note: `[VERIFY the current version]`
  - Context: confirm compliance with the IRDAI Information and Cyber Security Guidelines, including data location and incident reporting [VERIFY the current version]
  - Source: `src/lib/legal-studio/documents/w4/reg-10-sector-obligations-register.ts:75`

#### REG-11 — HIPAA Security Risk Analysis (category REG)

- **VR-0439** — note: `[VERIFY whether a final rule has been adopted and its compliance date]`
  - Context: The Department of Health and Human Services published proposed amendments to the Security Rule in January 2025 that would make further measures mandatory [VERIFY whether a final rule has been adopted and its compliance date].
  - Source: `src/lib/legal-studio/documents/w4/reg-11-hipaa-security-risk-analysis.ts:77`

#### REG-12 — Public-Sector Compliance Pack (FedRAMP / G-Cloud / MeitY / NCA) (category REG)

- **VR-0441** — note: `[VERIFY the grounds for the framework iteration]`
  - Context: the supplier declaration on the mandatory and discretionary exclusion grounds of the Procurement Act 2023 [VERIFY the grounds for the framework iteration]
  - Source: `src/lib/legal-studio/documents/w4/reg-12-public-sector-compliance-pack.ts:37`
- **VR-0443** — note: `[VERIFY current CST registration class]`
  - Context: The NCA Essential Cybersecurity Controls (ECC) and Cloud Cybersecurity Controls (CCC), with the compliance level required for the buyer's data classification, and registration of the cloud service with the Communications, Space and Technology Commission [VERIFY current CST registration class].
  - Source: `src/lib/legal-studio/documents/w4/reg-12-public-sector-compliance-pack.ts:57`

#### RSK-03 — Internal Audit Charter (category RSK)

- **VR-0185** — note: `[VERIFY Order paragraph reference]`
  - Context: To the extent that the Companies (Auditor's Report) Order, 2020 and section 143(3)(i) apply to the Company, the internal auditor shall support the statutory auditor's reporting under them on whether the Company has an internal audit system commensurate with the size and nature of its business [VERIFY Order paragraph reference] and on internal financial controls with reference to financial statements.
  - Source: `src/lib/legal-studio/documents/w2/rsk-03-internal-audit-charter.ts:29`

#### RSK-15 — Business Continuity / Disaster Recovery Plan (Legal Annex) (category RSK)

- **VR-0444** — note: `[VERIFY the current consolidated Reserve Bank direction that carries these requirements]`
  - Context: … ders maintain and periodically test business continuity and disaster recovery arrangements, notify them of incidents and material changes, and allow the regulated entity and the Reserve Bank to audit and inspect; Vouli IQ gives these commitments in its regulated-entity outsourcing addendum (SEC-03) [VERIFY the current consolidated Reserve Bank direction that carries these requirements].
  - Source: `src/lib/legal-studio/documents/w4/rsk-15-bcp-dr-legal-annex.ts:47`
- **VR-0445** — note: `[VERIFY commencement date of the security rule]`
  - Context: … , for personal data it processes or that is processed on its behalf (Digital Personal Data Protection Act, 2023, section 8(5)), and the Digital Personal Data Protection Rules, 2025 require measures for the continued processing of personal data in the event of a compromise, including through backups [VERIFY commencement date of the security rule].
  - Source: `src/lib/legal-studio/documents/w4/rsk-15-bcp-dr-legal-annex.ts:77`

#### SEC-03 — India Regulated Entity Outsourcing Addendum (RBI / SEBI / IRDAI) (category SEC)

- **VR-0188** — note: `[VERIFY the current PFRDA instruments]`
  - Context: case 'pfrda': return 'the outsourcing, information-security and cyber-security requirements that PFRDA has issued for the Regulated Entity's category of intermediary [VERIFY the current PFRDA instruments]
  - Source: `src/lib/legal-studio/documents/w2/sec-03-regulated-entity-outsourcing-addendum.ts:30`
- **VR-0189** — note: `[VERIFY the current consolidated RBI direction for the Regulated Entity\'s category]`
  - Context: … nology Services) Directions, 2023 (Master Direction dated 10 April 2023), any RBI directions on managing risks in outsourcing of financial services, and the RBI directions on information technology governance, risk, controls and assurance practices, in each case as amended, consolidated or replaced [VERIFY the current consolidated RBI direction for the Regulated Entity's category]
  - Source: `src/lib/legal-studio/documents/w2/sec-03-regulated-entity-outsourcing-addendum.ts:31`

#### SEC-04 — Public Sector / Government Customer Addendum (category SEC)

- **VR-0190** — note: `[VERIFY the applicable procurement law]`
  - Context: The Government Customer has procured the services ${channel(c)} under ${procurementLaw(c)}${PROCUREMENT\_LAW[c.country.code] ? '' : ' [VERIFY the applicable procurement law]
  - Source: `src/lib/legal-studio/documents/w2/sec-04-public-sector-addendum.ts:149`

#### TAX-04 — Transfer Pricing Policy (category TAX)

- **VR-0447** — note: `[VERIFY the local statute and documentation thresholds]`
  - Context: Transactions of the Group entity in {{country\_the}} are also priced and documented under the transfer-pricing rules of {{country\_the}}, as confirmed by local advisers [VERIFY the local statute and documentation thresholds].
  - Source: `src/lib/legal-studio/documents/w4/tax-04-transfer-pricing-policy.ts:52`

#### TAX-05 — Master File / Local File (incl. India Form 3CEB, 3CEAA) (category TAX)

- **VR-0452** — note: `[VERIFY due dates for tax years governed by the 2025 Act]`
  - Context: It is due one month before the due date for the return of income, which for a company required to furnish the report is 30 November ${y + 1}, so by 31 October ${y + 1} [VERIFY due dates for tax years governed by the 2025 Act].
  - Source: `src/lib/legal-studio/documents/w4/tax-05-master-local-file.ts:45`

#### TAX-06 — Country-by-Country Report & Notification (3CEAC / 3CEAD) (category TAX)

- **VR-0458** — note: `[VERIFY local notification rule and deadline]`
  - Context: The Group entity in {{country\_the}} makes any country-by-country notification or filing that the law of {{country\_the}} requires, by the local deadline [VERIFY local notification rule and deadline].
  - Source: `src/lib/legal-studio/documents/w4/tax-06-cbcr-notification.ts:69`

#### TAX-11 — Cost-sharing / Cost Contribution Arrangement (category TAX)

- **VR-0307** — note: `[VERIFY measurement basis accepted in each Participant's country]`
  - Context: … nd facilities may be measured at cost, including an appropriate share of indirect costs, where the parties agree, after review by their transfer-pricing advisers, that the difference between cost and value is not significant or where the law of each Participant's country permits measurement at cost [VERIFY measurement basis accepted in each Participant's country].
  - Source: `src/lib/legal-studio/documents/w3/tax-11-cost-contribution-arrangement.ts:46`
- **VR-0309** — note: `[VERIFY the time limits for recording and for the annual documentation]`
  - Context: Reg. § 1.482-7, and shall maintain the documentation that section requires, including a written agreement recorded contemporaneously with the formation of the arrangement [VERIFY the time limits for recording and for the annual documentation].
  - Source: `src/lib/legal-studio/documents/w3/tax-11-cost-contribution-arrangement.ts:63`

#### TNS-02 — Safety Risk Assessment (category TNS)

- **VR-0460** — note: `[VERIFY local online-safety duties]`
  - Context: Other countries: the feature is checked against the online-safety and intermediary-liability law of {{country\_the}} before it is launched there, as confirmed by local counsel [VERIFY local online-safety duties].
  - Source: `src/lib/legal-studio/documents/w4/tns-02-safety-risk-assessment.ts:35`

#### TNS-04 — Law Enforcement Request Procedure (category TNS)

- **VR-0311** — note: `[VERIFY the current officer-rank requirement]`
  - Context: The authority and rank of the officer issuing a rule 3(1)(d) notification must meet the requirements of the IT Rules as amended [VERIFY the current officer-rank requirement].
  - Source: `src/lib/legal-studio/documents/w3/tns-04-law-enforcement-request-procedure.ts:57`

#### TRD-01 — Export Classification Record (ECCN / SCOMET) (category TRD)

- **VR-0461** — note: `[VERIFY reporting requirement for the paragraph relied on]`
  - Context: The software is controlled under ECCN 5D002 and is exported under License Exception ENC, {{enc\_paragraph}} (15 C.F.R. § 740.17), after any classification request or self-classification report that paragraph requires has been made [VERIFY reporting requirement for the paragraph relied on].
  - Source: `src/lib/legal-studio/documents/w4/trd-01-export-classification-record.ts:56`
- **VR-0462** — note: `[VERIFY whether an annual self-classification report is required for this item]`
  - Context: The software is classified ECCN 5D992.c as mass-market encryption software, released from encryption-item controls under § 740.17(b)(1) once self-classified; it remains subject to the EAR's embargoes, end-use and end-user controls [VERIFY whether an annual self-classification report is required for this item].
  - Source: `src/lib/legal-studio/documents/w4/trd-01-export-classification-record.ts:58`
- **VR-0464** — note: `[VERIFY the entry number relied on]`
  - Context: Category 8 of the List, which follows the Wassenaar Arrangement dual-use list, includes information-security items and carries a cryptography note for mass-market items [VERIFY the entry number relied on].
  - Source: `src/lib/legal-studio/documents/w4/trd-01-export-classification-record.ts:70`

#### TRD-02 — Sanctions Screening Procedure (category TRD)

- **VR-0313** — note: `[VERIFY current status of the BIS affiliates rule]`
  - Context: Where BIS restrictions on Entity List and Military End-User List parties extend to entities that they own fifty (50) per cent or more, the compliance team applies that rule to items subject to the Export Administration Regulations [VERIFY current status of the BIS affiliates rule].
  - Source: `src/lib/legal-studio/documents/w3/trd-02-sanctions-screening-procedure.ts:100`

#### TRD-03 — Export Licence Register (category TRD)

- **VR-0465** — note: `[VERIFY the period]`
  - Context: The United States Export Administration Regulations require export records to be kept for five years (15 C.F.R. § 762.6), and Regulation (EU) 2021/821 requires exporters to keep records of their exports of dual-use items for the period set by its Article 27 [VERIFY the period].
  - Source: `src/lib/legal-studio/documents/w4/trd-03-export-licence-register.ts:82`

#### TRD-05 — Voluntary Self-Disclosure (OFAC / BIS / OTSI) (category TRD)

- **VR-0467** — note: `[VERIFY current address]`
  - Context: It is submitted to OFAC's Enforcement Division by e-mail to the address OFAC publishes for voluntary self-disclosures [VERIFY current address], together with a report sufficiently detailed to give a complete understanding of the app
  - Source: `src/lib/legal-studio/documents/w4/trd-05-voluntary-self-disclosure.ts:26`
- **VR-0468** — note: `[VERIFY citation]`
  - Context: This disclosure is made to OTSI, which enforces trade sanctions under regulations made under the Sanctions and Anti-Money Laundering Act 2018 and the civil-enforcement regulations of 2024 [VERIFY citation], through its published reporting route on GOV.
  - Source: `src/lib/legal-studio/documents/w4/trd-05-voluntary-self-disclosure.ts:28`
- **VR-0470** — note: `[VERIFY current address and whether the abbreviated narrative track for minor violations applies]`
  - Context: It is submitted to the Director of the Office of Export Enforcement through the e-mail intake BIS publishes for voluntary self-disclosures [VERIFY current address and whether the abbreviated narrative track for minor violations applies].
  - Source: `src/lib/legal-studio/documents/w4/trd-05-voluntary-self-disclosure.ts:35`

### Australia (AU) — 8 items

#### Country pack: Australia — field socialSecurity

- **VR-0007** — note: `[VERIFY commencement]`
  - Context: Superannuation guarantee contributions of 12% of ordinary time earnings, paid with wages from 1 July 2026 (Payday Super) [VERIFY commencement];
  - Source: `src/lib/legal-studio/countries-w2a.ts:44`

#### Country pack: Australia — field nonCompete

- **VR-0006** — note: `[VERIFY enactment]`
  - Context: Enforceable only if reasonable to protect a legitimate interest; in New South Wales a court may read down an unreasonable restraint (Restraints of Trade Act 1976 (NSW)). Non-competes for employees earning below the high-income threshold are to be banned from 1 January 2027 [VERIFY enactment].
  - Source: `src/lib/legal-studio/countries-w2a.ts:41`

#### Country pack: Australia — field wetInkFor

- **VR-0005** — note: `[VERIFY state rules]`
  - Context: Wills (Succession Act 2006 (NSW))', 'Powers of attorney by individuals where state law requires physical signing or witnessing [VERIFY state rules]
  - Source: `src/lib/legal-studio/countries-w2a.ts:25`

#### CMP-15 — Merger Control Filing Analysis (CCI / HSR / EUMR / CMA) (category CMP)

- **VR-0324** — note: `[VERIFY thresholds]`
  - Context: In Australia, from 1 January 2026 acquisitions that meet the turnover and transaction-value thresholds must be notified to, and approved by, the Australian Competition and Consumer Commission before completion, under the Treasury Laws Amendment (Mergers and Acquisitions Reform) Act 2024 [VERIFY thresholds].
  - Source: `src/lib/legal-studio/documents/w4/cmp-15-merger-control-analysis.ts:94`

#### EMP-02 — Employment Agreement [shared helper emp-w2-countries.ts: W2\_SOCIAL] (category EMP)

- **VR-0078** — note: `[VERIFY Payday Super commencement]`
  - Context: … the Employee of not less than twelve per cent (12%) of ordinary time earnings to a complying fund chosen by the Employee (or the Employee's stapled fund or, failing both, the Company's default fund) under the Superannuation Guarantee (Administration) Act 1992, paid by the dates that Act requires [VERIFY Payday Super commencement], and shall maintain workers\
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:198`

#### EMP-02 — Employment Agreement [shared helper emp-w2-countries.ts: w2Pay] (category EMP)

- **VR-0076** — note: `[VERIFY set-off under any applicable award]`
  - Context: The salary shall not be less than the minimum entitlements under any modern award or enterprise agreement that applies to the Employee, and is paid in satisfaction of those entitlements (including overtime, penalty rates and allowances) only to the extent the award or agreement permits [VERIFY set-off under any applicable award].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:182`

#### EMP-02; EMP-20 — Employment Agreement; Non-Compete / Non-Solicit Agreement [shared helper emp-w2-countries.ts: NONCOMPETE] (category EMP)

- **VR-0095** — note: `[VERIFY]`
  - Context: It does not apply to the extent that any law prohibiting non-compete clauses for employees earning below the high-income threshold applies when the restraint would take effect [VERIFY].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:375`

#### PRV-01 — Privacy Notice (Website / Customer) (category PRV)

- **VR-0171** — note: `[VERIFY commencement of APP 1.7 to 1.9 on 10 December 2026]`
  - Context: Where we use a computer program to make, or to do a thing substantially and directly related to making, a decision that could reasonably be expected to significantly affect your rights or interests, we describe it under "Automated Decision-Making and Profiling" [VERIFY commencement of APP 1.7 to 1.9 on 10 December 2026].
  - Source: `src/lib/legal-studio/documents/w2/prv-01-privacy-notice.ts:100`

### Brazil (BR) — 9 items

#### Country pack: Brazil — field tax

- **VR-0021** — note: `[VERIFY rates for the service type]`
  - Context: Payments to non-residents for services and royalties are generally subject to IRRF withholding (15%, or 25% for low-tax jurisdictions), CIDE (10% on technical services and royalties), PIS/COFINS-Import and ISS, subject to the India–Brazil DTAA; the CBS/IBS consumption-tax reform phases in from 2026 [VERIFY rates for the service type].
  - Source: `src/lib/legal-studio/countries-w2a.ts:298`

#### COM-03 — Master Subscription Agreement (SaaS MSA) (category COM)

- **VR-0050** — note: `[VERIFY]`
  - Context: The Customer shall bear and pay the taxes and contributions levied in Brazil on the importation of the Services (which may include ISS, PIS/COFINS-Importação, CIDE and IOF) [VERIFY], in addition to the Fees and without reducing the amount received by Vouli IQ, save as pr
  - Source: `src/lib/legal-studio/documents/com-03-msa.ts:23`

#### COM-28 — Commercial Agency Agreement (category COM)

- **VR-0220** — note: `[VERIFY]`
  - Context: Law No. 4,886 of 1965 on commercial representatives, including its termination indemnity and the registration of the Agent with the regional council of commercial representatives [VERIFY]
  - Source: `src/lib/legal-studio/documents/w3/com-28-commercial-agency-agreement.ts:80`

#### EMP-02; EMP-20 — Employment Agreement; Non-Compete / Non-Solicit Agreement [shared helper emp-w2-countries.ts: NONCOMPETE] (category EMP)

- **VR-0097** — note: `[VERIFY current Labour Court case law]`
  - Context: … ${core(x)}${compText(c)} Brazilian courts enforce a post-employment non-compete only if it is limited in time, territory and activity and compensated during the restriction, and this covenant is agreed on that basis [VERIFY current Labour Court case law].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:380`

#### EMP-03 — Fixed-Term Employment Contract

- **VR-0142** — note: `[VERIFY]`
  - Context: If the Company terminates this contract before the Fixed Term End Date without cause, it shall pay the Employee the compensation provided by article 479 of the Consolidation of Labour Laws (CLT), unless the parties have agreed a reciprocal right of early termination under article 481 [VERIFY].
  - Source: `src/lib/legal-studio/documents/w2/emp-03-fixed-term-contract.ts:128`

#### GOV-04 — Power of Attorney (Corporate) (category GOV)

- **VR-0106** — note: `[VERIFY with the receiving authority]`
  - Context: A Brazilian notary or the Board of Trade (Junta Comercial) may require the powers to be granted by public instrument [VERIFY with the receiving authority].
  - Source: `src/lib/legal-studio/documents/gov-04-power-of-attorney.ts:53`

#### IP-02 — Trademark / Brand Licence (category IP)

- **VR-0159** — note: `[VERIFY current INPI and tax-deductibility rules]`
  - Context: Recordal is required for this Agreement to have effect against third parties and for royalties to be remitted abroad and deducted for tax purposes [VERIFY current INPI and tax-deductibility rules].
  - Source: `src/lib/legal-studio/documents/w2/ip-02-trademark-licence.ts:25`

#### IP-17 — Patent / Technology Licence Agreement (category IP)

- **VR-0269** — note: `[VERIFY current INPI and tax-deductibility rules]`
  - Context: Recordal is required for this Agreement to have effect against third parties and for royalties to be remitted abroad and deducted for tax purposes [VERIFY current INPI and tax-deductibility rules].
  - Source: `src/lib/legal-studio/documents/w3/ip-17-patent-technology-licence.ts:89`

#### PRV-04 — Intra-Group Data Transfer Agreement (IGDTA) (category PRV)

- **VR-0175** — note: `[VERIFY that the annexed clauses are the current ANPD text and that the adoption deadline and any publication obligation have been met]` — jurisdiction inferred from the sentence
  - Context: … n Authority (ANPD) by Resolution CD/ANPD No. 19/2024 apply between the Data Exporter and the Data Importer, adopted in full and without amendment as a separate annex to this Agreement, completed with the information in Schedules 1, 2 and 4, and governed by the law of Brazil as those clauses require [VERIFY that the annexed clauses are the current ANPD text and that the adoption deadline and any publication obligation have been met].
  - Source: `src/lib/legal-studio/documents/w2/prv-04-intra-group-transfer-agreement.ts:57`

### Canada (CA) — 6 items

#### Country pack: Canada — field writtenParticulars

- **VR-0008** — note: `[VERIFY 2025 amendments]`
  - Context: Ontario: give a copy of the written employment contract and the information required by the ESA, s. 2.1 (employer name, pay, pay period, hours and location of work) before or soon after the first day [VERIFY 2025 amendments], with the current ESA information sheet.
  - Source: `src/lib/legal-studio/countries-w2a.ts:86`

#### EMP-02 — Employment Agreement [shared helper emp-w2-countries.ts: TERMINATION] (category EMP)

- **VR-0086** — note: `[VERIFY]`
  - Context: During the first three (3) months of employment the Company may terminate the employment without notice or pay in lieu, to the extent the Employment Standards Act, 2000 (Ontario) permits [VERIFY].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:265`

#### EMP-02 — Employment Agreement [shared helper emp-w2-countries.ts: W2\_PARTICULARS] (category EMP)

- **VR-0091** — note: `[VERIFY]`
  - Context: This Agreement and the Company's written policies give the Employee the information about the employment that the Employment Standards Act, 2000 (Ontario) requires an employer to provide to a new employee, together with the current employment standards poster (section 2) [VERIFY].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:302`

#### EMP-02 — Employment Agreement [shared helper emp-w2-countries.ts: W2\_PROBATION\_NOTE] (category EMP)

- **VR-0072** — note: `[VERIFY]`
  - Context: During the first three (3) months of employment no notice of termination is required under the Employment Standards Act, 2000 (Ontario) (Ontario Regulation 288/01, section 2) [VERIFY];
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:153`

#### EMP-02; EMP-26 — Employment Agreement; Leave Policy (Statutory & Company) [shared helper emp-w2-countries.ts: W2\_SICKNESS] (category EMP)

- **VR-0083** — note: `[VERIFY]`
  - Context: The Company shall not require a certificate from a qualified health practitioner for that statutory leave where the Act prohibits it [VERIFY].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:243`

#### LIT-02 — Legal Notice / Demand Letter (category LIT)

- **VR-0126** — note: `[VERIFY the current scope of the rule]`
  - Context: There is no general mandatory pre-action procedure, but Vouli IQ invites the Noticee to resolve the matter within the period stated and is willing to consider mediation. Proceedings in Ontario may be subject to mandatory mediation under rule 24.1 of the Rules of Civil Procedure [VERIFY the current scope of the rule].
  - Source: `src/lib/legal-studio/documents/lit-02-legal-notice.ts:157`

### China (CN) — 18 items

#### Country pack: China — field sanctionsNote

- **VR-0034** — note: `[VERIFY]`
  - Context: Complying with foreign sanctions against PRC parties may create liability in China under the Anti-Foreign Sanctions Law (2021) and its 2025 implementing regulations [VERIFY], and the Unreliable Entity List applies.
  - Source: `src/lib/legal-studio/countries-w2b.ts:235`

#### Country pack: China — field breachClock

- **VR-0033** — note: `[VERIFY]`
  - Context: … uthorities and affected individuals of a personal information incident (Personal Information Protection Law art. 57); report a relatively major or more serious cybersecurity incident to the authorities within 1 hour (CAC National Cybersecurity Incident Reporting Measures, effective 1 November 2025) [VERIFY]
  - Source: `src/lib/legal-studio/countries-w2b.ts:218`

#### Country pack: China — field wetInkFor

- **VR-0032** — note: `[VERIFY by authority]`
  - Context: Documents on the suspension of public utility services such as water, heating, gas and power supply (art. 3)', 'Filings for which an authority requires a physically chopped or notarised original [VERIFY by authority]
  - Source: `src/lib/legal-studio/countries-w2b.ts:211`

#### COM-06 — Data Processing Agreement (Processor / Service-Provider Terms) (category PRV)

- **VR-0055** — note: `[VERIFY the current thresholds]`
  - Context: … na (CAC), obtaining personal information protection certification, or concluding the standard contract under the Measures on the Standard Contract for the Outbound Transfer of Personal Information and filing it with the provincial office of the CAC within ten (10) working days of its effective date [VERIFY the current thresholds].
  - Source: `src/lib/legal-studio/documents/com-06-dpa.ts:38`

#### COR-06 — Employee Stock Option Plan (ESOP) (category COR)

- **VR-0231** — note: `[VERIFY the registration route for an unlisted overseas company]`
  - Context: … to participants in China are subject to the foreign-exchange registration and remittance requirements of the State Administration of Foreign Exchange for employee participation in equity incentive plans of overseas companies, and to individual income tax on exercise collected by the local employer [VERIFY the registration route for an unlisted overseas company].
  - Source: `src/lib/legal-studio/documents/w3/cor-06-esop.ts:117`

#### EMP-02; EMP-20 — Employment Agreement; Non-Compete / Non-Solicit Agreement [shared helper emp-w2-countries.ts: NONCOMPETE] (category EMP)

- **VR-0098** — note: `[VERIFY article numbers]`
  - Context: … additional compensation (Interpretation (I) of the Supreme People's Court on Labour Disputes, articles 38 and 39) [VERIFY article numbers].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:384`

#### EMP-28 — Standing Orders (India) / Works Rules (Japan) / Internal Rules (category EMP)

- **VR-0356** — note: `[VERIFY local rules]`
  - Context: … employees and settled through equal consultation with ${rep}, and are made public or notified to the employees (Labour Contract Law, article 4); without that procedure they may not bind the employees. Any filing with the local labour administration required in the place of the Establishment is made [VERIFY local rules].
  - Source: `src/lib/legal-studio/documents/w4/emp-28-standing-orders-work-rules.ts:104`

#### GOV-02 — Circular / Written Resolution (category GOV)

- **VR-0154** — note: `[VERIFY that the Convention applies between India and China and is accepted by the receiving authority]`
  - Context: CN') return \`notarised in India and apostilled by the Ministry of External Affairs of the Government of India under ${HAGUE}, to which India and China are parties [VERIFY that the Convention applies between India and China and is accepted by the receiving authority]${translate}
  - Source: `src/lib/legal-studio/documents/w2/gov-02-circular-resolution.ts:69`

#### GOV-04 — Power of Attorney (Corporate) (category GOV)

- **VR-0108** — note: `[VERIFY with the receiving authority]`
  - Context: A court, the market regulation authority or another authority in the People's Republic of China may require the translation to be notarised or the Attorney's authority to be confirmed in a prescribed form [VERIFY with the receiving authority].
  - Source: `src/lib/legal-studio/documents/gov-04-power-of-attorney.ts:55`

#### IP-01 — IP Assignment Deed (category IP)

- **VR-0157** — note: `[VERIFY the current export catalogue for the technology concerned]`
  - Context: … inese entity or individual, the assignment of a patent, patent application or technology to Vouli IQ is a technology export that requires prior registration or a licence under the Regulations on the Administration of Technology Import and Export, and the Assignor shall obtain it before the recordal [VERIFY the current export catalogue for the technology concerned].
  - Source: `src/lib/legal-studio/documents/w2/ip-01-ip-assignment-deed.ts:78`

#### IP-09 — Intellectual Property Policy (category IP)

- **VR-0260** — note: `[VERIFY]`
  - Context: … ntitled to a reward and reasonable remuneration (Patent Law, arts. 6 and 15); copyright in works created to complete the Employee's tasks is held as the Copyright Law of the People's Republic of China provides for works created in the course of employment, and as the Employee's contract provides [VERIFY].
  - Source: `src/lib/legal-studio/documents/w3/ip-09-intellectual-property-policy.ts:29`

#### IP-13 — Invention Disclosure & Inventor Remuneration Form (category IP)

- **VR-0262** — note: `[VERIFY current minimum amounts]`
  - Context: … e Company shall reward the Inventor once a patent is granted and pay reasonable remuneration based on the extent of its exploitation, in the amounts or on the basis set by the Company's rules or by agreement, failing which the minimum amounts in the Implementing Regulations of the Patent Law apply [VERIFY current minimum amounts].
  - Source: `src/lib/legal-studio/documents/w3/ip-13-invention-disclosure-form.ts:65`

#### IP-14 — Trademark Coexistence / Consent Agreement (category IP)

- **VR-0265** — note: `[VERIFY current practice]`
  - Context: In China, the China National Intellectual Property Administration is not bound by a letter of consent but may take it into account in examination and review [VERIFY current practice].
  - Source: `src/lib/legal-studio/documents/w3/ip-14-trademark-coexistence-agreement.ts:34`

#### IP-17 — Patent / Technology Licence Agreement (category IP)

- **VR-0270** — note: `[VERIFY current registration and export-control requirements]`
  - Context: … le this Agreement for record with the China National Intellectual Property Administration within three (3) months of the Effective Date, and shall complete any registration of a technology import or export contract required under the Regulations on the Administration of Technology Import and Export [VERIFY current registration and export-control requirements].
  - Source: `src/lib/legal-studio/documents/w3/ip-17-patent-technology-licence.ts:90`

#### LIT-02 — Legal Notice / Demand Letter (category LIT)

- **VR-0123** — note: `[VERIFY]`
  - Context: … interest or damages for late payment calculated by reference to the Loan Prime Rate, as permitted by the law of the People's Republic of China [VERIFY]
  - Source: `src/lib/legal-studio/documents/lit-02-legal-notice.ts:126`

#### PRV-18 — DPO / Supervisory Authority Registration Filing (category PRV)

- **VR-0402** — note: `[VERIFY]`
  - Context: [source line] uties (article 52 of the PIPL); an overseas handler within article 3(2) must set up a dedicated entity or appoint a representative in the People's Republic of China and report its name and contact details (article 53).', channel: 'the reporting channel designated by the competent cyberspace administration [VERIFY] ',
  - Source: `src/lib/legal-studio/documents/w4/prv-18-dpo-registration-filing.ts:75`
- **VR-0403** — note: `[VERIFY]`
  - Context: [source line] channel: 'the reporting channel designated by the competent cyberspace administration [VERIFY]', due: 'once the designation or appointment is made, and on any change [VERIFY] ',
  - Source: `src/lib/legal-studio/documents/w4/prv-18-dpo-registration-filing.ts:76`

#### PRV-25 — China Cross-border Filings Pack (Standard Contract / Security Assessment / Certification) (category PRV)

- **VR-0420** — note: `[VERIFY]` — jurisdiction inferred from the sentence
  - Context: [source line] ith {{provincial\_cac}} within ten (10) working days after it takes effect, that is by ${longIso(due)} counting Monday to Friday (public holidays in the People's Republic of China extend the period and are checked against the official calendar). Channel: the CAC online data export declaration system [VERIFY] . A new filing, or a supplementary filing, is made if the pu
  - Source: `src/lib/legal-studio/documents/w4/prv-25-china-cross-border-filings.ts:84`

### European Union (EU) — 7 items

#### CMP-15 — Merger Control Filing Analysis (CCI / HSR / EUMR / CMA) (category CMP)

- **VR-0323** — note: `[VERIFY current national thresholds]` — jurisdiction inferred from the sentence
  - Context: Phase I lasts twenty-five (25) working days. Where the EU thresholds are not met, national rules apply. ${EU\_NATIONAL[code] ?? ''} [VERIFY current national thresholds]
  - Source: `src/lib/legal-studio/documents/w4/cmp-15-merger-control-analysis.ts:93`

#### CNS-03 — Subscription & Auto-renewal Compliance Checklist (category CNS)

- **VR-0339** — note: `[VERIFY national renewal rules]` — jurisdiction inferred from the sentence
  - Context: Directive 2011/83/EU on consumer rights and Directive 2005/29/EC on unfair commercial practices apply as transposed, together with any national rule on tacit renewal [VERIFY national renewal rules].
  - Source: `src/lib/legal-studio/documents/w4/cns-03-subscription-auto-renewal-checklist.ts:61`

#### EMP-16 — Pay Transparency / Gender Pay Gap Report (category EMP)

- **VR-0350** — note: `[VERIFY national transposition]` — jurisdiction inferred from the sentence
  - Context: Authority, form, due date and channel: to be set by the law transposing Directive (EU) 2023/970 in ${theCountry(c)}, which Member States must adopt by 7 June 2026 [VERIFY national transposition].
  - Source: `src/lib/legal-studio/documents/w4/emp-16-pay-gap-report.ts:43`

#### INC-08 — Infrastructure Regulatory Map & NIS2 / CER Applicability Memo (category INC)

- **VR-0383** — note: `[VERIFY national transposition and competent authority]` — jurisdiction inferred from the sentence
  - Context: NIS2 applies in ${the} through its national transposing law; the classification above is applied under that law, and any national designation, registration form and reporting channel it sets are confirmed with local counsel [VERIFY national transposition and competent authority].
  - Source: `src/lib/legal-studio/documents/w4/inc-08-nis2-cer-applicability-memo.ts:216`

#### IP-17 — Patent / Technology Licence Agreement (category IP)

- **VR-0271** — note: `[VERIFY the regulation in force after 30 April 2026 and its thresholds]` — jurisdiction inferred from the sentence
  - Context: … end this Agreement to benefit from the European Union block exemption for technology transfer agreements in force from time to time, read with the Commission's Guidelines on technology transfer agreements, and confirm that their combined market shares do not exceed the thresholds of that exemption [VERIFY the regulation in force after 30 April 2026 and its thresholds].
  - Source: `src/lib/legal-studio/documents/w3/ip-17-patent-technology-licence.ts:129`

#### SEC-01 — DORA Financial Services Addendum (EU) (category SEC)

- **VR-0186** — note: `[VERIFY]` — jurisdiction inferred from the sentence
  - Context: This clause gives effect to the regulatory technical standards on subcontracting ICT services supporting critical or important functions adopted under article 30(5) of DORA (Commission Delegated Regulation (EU) 2025/532) [VERIFY], and the parties shall amend it as needed to keep it compliant with them.
  - Source: `src/lib/legal-studio/documents/w2/sec-01-dora-addendum.ts:150`

#### TAX-06 — Country-by-Country Report & Notification (3CEAC / 3CEAD) (category TAX)

- **VR-0457** — note: `[VERIFY local notification deadline]` — jurisdiction inferred from the sentence
  - Context: … e Group entity in {{country\_the}} makes the notification and, where required, the local filing under the national law implementing Council Directive (EU) 2016/881, and the group considers the public country-by-country disclosure required by Directive (EU) 2021/2101 as implemented in {{country\_the}} [VERIFY local notification deadline].
  - Source: `src/lib/legal-studio/documents/w4/tax-06-cbcr-notification.ts:68`

### France (FR) — 14 items

#### ACC-01 — Accessibility Policy (category ACC)

- **VR-0197** — note: `[VERIFY applicability to the Group\'s services]`
  - Context: In France, the European Accessibility Act is transposed into Law No. 2005-102 of 11 February 2005, as amended, and conformance is measured using the general accessibility improvement framework (RGAA) where it applies [VERIFY applicability to the Group's services].
  - Source: `src/lib/legal-studio/documents/w3/acc-01-accessibility-policy.ts:205`

#### CMP-01 — Code of Conduct & Annual Certification (category POL)

- **VR-0130** — note: `[VERIFY]`
  - Context: … is ${defined} that may lead to a disciplinary sanction takes effect as an annex to the internal rules (règlement intérieur), after consultation of the social and economic committee (CSE) and filing with the labour inspectorate and the employment tribunal registry, as the French Labour Code requires [VERIFY].
  - Source: `src/lib/legal-studio/documents/w2/cmp-01-code-of-conduct.ts:50`

#### COM-24 — Parent Company Guarantee / Deed of Guarantee (category COM)

- **VR-0209** — note: `[VERIFY article numbers following the 2021 reform of security interests]` — jurisdiction inferred from the sentence
  - Context: As this Guarantee is governed by French law, the Guarantor waives the benefits of discussion and of division under the French Civil Code [VERIFY article numbers following the 2021 reform of security interests].
  - Source: `src/lib/legal-studio/documents/w3/com-24-parent-company-guarantee.ts:87`

#### EMP-03 — Fixed-Term Employment Contract

- **VR-0141** — note: `[VERIFY]`
  - Context: A contract ending on completion of a project is used only where the Labour Code permits a contract without a precise end date (article L1242-7) or a contract for a defined object under a collective agreement (article L1242-2) [VERIFY].
  - Source: `src/lib/legal-studio/documents/w2/emp-03-fixed-term-contract.ts:70`

#### EMP-09 — Relieving & Experience Letter (category EMP)

- **VR-0148** — note: `[VERIFY the further particulars required by article D1234-6 of the Labour Code]`
  - Context: This letter is issued as the employment certificate (certificat de travail) required by article L1234-19 of the French Labour Code. It states the dates of entry and exit and the position held [VERIFY the further particulars required by article D1234-6 of the Labour Code].
  - Source: `src/lib/legal-studio/documents/w2/emp-09-relieving-letter.ts:47`

#### EMP-13 — Works Council / Employee Representative Agreement (DE/FR/NL) (category EMP)

- **VR-0153** — note: `[VERIFY which court for the dispute in question]`
  - Context: Any dispute about this {{doc\_noun}} shall first be discussed at a meeting of the Council. Failing agreement, the competent French court shall have jurisdiction [VERIFY which court for the dispute in question].
  - Source: `src/lib/legal-studio/documents/w2/emp-13-works-council-agreement.ts:81`

#### EMP-28 — Standing Orders (India) / Works Rules (Japan) / Internal Rules (category EMP)

- **VR-0355** — note: `[VERIFY]`
  - Context: With fewer than fifty employees, a règlement intérieur is not mandatory (article L.1311-2 of the Code du travail); if adopted, the same consultation, filing and posting formalities apply [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/emp-28-standing-orders-work-rules.ts:102`

#### GOV-04 — Power of Attorney (Corporate) (category GOV)

- **VR-0117** — note: `[VERIFY with the French notary]`
  - Context: Where the act to be done by the Attorney must be in notarial form in France (acte authentique), this Power of Attorney shall be in the form the French notary requires, which may include execution before a notary, and a French translation by a sworn translator (traducteur assermenté) may be required [VERIFY with the French notary].
  - Source: `src/lib/legal-studio/documents/gov-04-power-of-attorney.ts:77`

#### LIT-13 — Privilege Protocol (category LIT)

- **VR-0274** — note: `[VERIFY the status of any reform introducing protection for in-house legal advice]`
  - Context: Professional secrecy (secret professionnel) protects communications with an avocat; in-house lawyers (juristes d'entreprise) are not avocats and their advice is not protected [VERIFY the status of any reform introducing protection for in-house legal advice].
  - Source: `src/lib/legal-studio/documents/w3/lit-13-privilege-protocol.ts:29`

#### LIT-15 — ESI Protocol (Stipulated) (category LIT)

- **VR-0278** — note: `[VERIFY the current notification procedure]`
  - Context: … shall not be requested, sought or communicated for use as evidence in foreign proceedings except under international treaties or French law, as Law No. 68-678 of 26 July 1968 (the French blocking statute) requires, and the producing party may notify the competent authority designated under that law [VERIFY the current notification procedure].
  - Source: `src/lib/legal-studio/documents/w3/lit-15-esi-protocol.ts:100`

#### PRV-24 — Government Access Request Policy (category PRV)

- **VR-0293** — note: `[VERIFY current reporting procedure]`
  - Context: … ing statute) restricts the communication of economic, commercial, industrial, financial or technical information to foreign public authorities for use as evidence in foreign proceedings, other than under international conventions, and requires such requests to be reported to the competent authority [VERIFY current reporting procedure].
  - Source: `src/lib/legal-studio/documents/w3/prv-24-government-access-policy.ts:32`

#### RE-03 — Facility Management / Housekeeping Services Agreement (category RE)

- **VR-0299** — note: `[VERIFY the contract-value threshold and the documents required]`
  - Context: … every six (6) months until the end of the Services, the Contractor shall give Vouli IQ the documents required by the vigilance obligation in the French Labour Code (in particular a certificate of registration and of payment of social-security contributions issued by URSSAF less than six months old) [VERIFY the contract-value threshold and the documents required].
  - Source: `src/lib/legal-studio/documents/w3/re-03-facility-management-agreement.ts:74`

#### REG-02 — Accessibility Statement (category ACC)

- **VR-0183** — note: `[VERIFY applicability to the Service]`
  - Context: In France, Vouli IQ also complies with article 47 of Law No. 2005-102 of 11 February 2005, as amended to transpose the European Accessibility Act, to the extent it applies to the Service, and measures conformance using the general accessibility improvement framework (RGAA) [VERIFY applicability to the Service].
  - Source: `src/lib/legal-studio/documents/w2/reg-02-accessibility-statement.ts:30`

#### REG-08 — Lobbying Registration & Disclosure (US LDA / EU Transparency Register) (category REG)

- **VR-0433** — note: `[VERIFY the declaration deadline]`
  - Context: In France, interest representatives also register with the Haute Autorité pour la transparence de la vie publique and file an annual declaration of activities and expenses (Law No. 2016-1691, "Sapin II") [VERIFY the declaration deadline].
  - Source: `src/lib/legal-studio/documents/w4/reg-08-lobbying-registration-disclosure.ts:138`

### Germany (DE) — 9 items

#### Country pack: Germany — field writtenParticulars

- **VR-0041** — note: `[VERIFY]`
  - Context: Provide essential terms in writing under the NachwG. Text form is allowed from 2025 for most terms, unless the employee requests written form [VERIFY].
  - Source: `src/lib/legal-studio/countries.ts:170`

#### Country pack: Germany — field esign.note.wetInkFor

- **VR-0040** — note: `[VERIFY electronic form]`
  - Context: Termination of employment and termination agreements (BGB s. 623 – written form, electronic form excluded)', 'Post-contractual non-compete covenants (HGB s. 74 – written form) [VERIFY electronic form]
  - Source: `src/lib/legal-studio/countries.ts:164`

#### COM-03 — Master Subscription Agreement (SaaS MSA) (category COM)

- **VR-0051** — note: `[VERIFY: whether a fixed cap on liability for breach of Cardinal Obligations will be upheld under section 307 of the German Civil Code if it is below the typical foreseeable damage]`
  - Context: Subject to the first paragraph, the parties agree that such typical and foreseeable damage shall not exceed, in aggregate for all claims, ${general}, and, for ${dataClaims}, ${superCap} (which amount includes and is not in addition to the general amount) [VERIFY: whether a fixed cap on liability for breach of Cardinal Obligations will be upheld under section 307 of the German Civil Code if it is below the typical foreseeable damage].
  - Source: `src/lib/legal-studio/documents/com-03-msa.ts:434`

#### COM-05 — Service Level Agreement (SLA) Schedule (category COM)

- **VR-0052** — note: `[VERIFY: exclusion of rent reduction in standard business terms for SaaS treated as a lease]`
  - Context: The Customer's right to reduce the Fees under section 536 of the German Civil Code is limited to the service credits, without prejudice to its right to reclaim, under the law of unjust enrichment, Fees paid in excess of the value of the Services actually received [VERIFY: exclusion of rent reduction in standard business terms for SaaS treated as a lease].
  - Source: `src/lib/legal-studio/documents/com-05-sla.ts:202`

#### EMP-19 — Secondment / Assignment Letter (Cross-border) (category EMP)

- **VR-0237** — note: `[VERIFY that the conditions of the group exemption are met]`
  - Context: In Germany, the Secondment is an occasional intra-group posting: the Employee was not hired or employed for the purpose of being lent, so that the Temporary Agency Work Act (Arbeitnehmerüberlassungsgesetz) does not apply by virtue of its section 1(3) no. 2 [VERIFY that the conditions of the group exemption are met].
  - Source: `src/lib/legal-studio/documents/w3/emp-19-secondment-agreement.ts:70`

#### GOV-04 — Power of Attorney (Corporate) (category GOV)

- **VR-0116** — note: `[VERIFY with the German notary]`
  - Context: … ections 2(2) and 15 of the GmbH Act, or a transaction concerning real estate), the signature on this Power of Attorney shall be notarially certified, or this Power of Attorney shall be notarially recorded, as the German notary requires, and a German translation by a sworn translator may be required [VERIFY with the German notary].
  - Source: `src/lib/legal-studio/documents/gov-04-power-of-attorney.ts:76`

#### RE-01 — Leave & Licence / Office Lease Agreement (category RE)

- **VR-0296** — note: `[VERIFY whether text form now suffices for commercial leases]`
  - Context: A lease of premises for a term of more than one (1) year must comply with the form requirements of sections 550 and 578 of the German Civil Code (BGB), failing which it is deemed to be concluded for an indefinite term [VERIFY whether text form now suffices for commercial leases].
  - Source: `src/lib/legal-studio/documents/w3/re-01-leave-licence-lease.ts:169`

#### REC-01 — Records Retention Schedule (category REC)

- **VR-0428** — note: `[VERIFY]`
  - Context: Germany: books, annual financial statements and inventories for ten years, accounting vouchers for eight years and business letters for six years (Commercial Code, section 257, and Fiscal Code, section 147) [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/rec-01-records-retention-schedule.ts:43`

#### REG-08 — Lobbying Registration & Disclosure (US LDA / EU Transparency Register) (category REG)

- **VR-0432** — note: `[VERIFY current update and cost-disclosure deadlines]`
  - Context: In Germany, representation of interests towards the Bundestag and the Federal Government also requires entry in the Lobbying Register kept by the Bundestag under the Lobbying Register Act (Lobbyregistergesetz) [VERIFY current update and cost-disclosure deadlines].
  - Source: `src/lib/legal-studio/documents/w4/reg-08-lobbying-registration-disclosure.ts:137`

### India (IN) — 92 items

#### Country pack: India — field tax

- **VR-0037** — note: `[VERIFY section references for the 2025 Act]`
  - Context: Payments to non-residents are subject to withholding under the Income-tax Act, 2025, subject to the applicable Double Taxation Avoidance Agreement on receipt of a Tax Residency Certificate and Form 10F [VERIFY section references for the 2025 Act].
  - Source: `src/lib/legal-studio/countries.ts:62`

#### Country pack: India — field breachClock

- **VR-0036** — note: `[VERIFY commencement date]`
  - Context: … intimate each affected Data Principal and the Data Protection Board without delay, with a detailed report to the Board within 72 hours (DPDP Rules, 2025, r. 7) [VERIFY commencement date];
  - Source: `src/lib/legal-studio/countries.ts:37`

#### AI-08 — AI Interaction Disclosure & Transparency Notice (category AI)

- **VR-0202** — note: `[VERIFY current labelling requirements]` — jurisdiction inferred from the sentence
  - Context: In India, Vouli IQ labels synthetically generated information in the manner required by the Information Technology (Intermediary Guidelines and Digital Media Ethics Code) Rules, 2021, as amended [VERIFY current labelling requirements].
  - Source: `src/lib/legal-studio/documents/w3/ai-08-ai-transparency-notice.ts:59`

#### CMP-15 — Merger Control Filing Analysis (CCI / HSR / EUMR / CMA) (category CMP)

- **VR-0320** — note: `[VERIFY]` — jurisdiction inferred from the sentence
  - Context: The target's India assets are ₹{{target\_india\_assets\_cr}} crore and its India turnover is ₹{{target\_india\_turnover\_cr}} crore, so the exemption is ${t.deMinimis ? 'available' : 'not available'}; it does not take a transaction outside the deal-value test [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/cmp-15-merger-control-analysis.ts:65`
- **VR-0326** — note: `[VERIFY]` — jurisdiction inferred from the sentence
  - Context: Combinations Regulations 2024: broadly, 10% or more of the target's global users, gross merchandise value or turnover is in India (with an India turnover floor for non-digital businesses) [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/cmp-15-merger-control-analysis.ts:148`

#### CMP-16 — Dawn Raid Protocol (category CMP)

- **VR-0205** — note: `[VERIFY current position on in-house counsel]` — jurisdiction inferred from the sentence
  - Context: In India, professional communications with an advocate are protected by section 132 of the Bharatiya Sakshya Adhiniyam, 2023; whether communications with in-house lawyers are protected is uncertain, so sensitive advice should be sought from external counsel [VERIFY current position on in-house counsel].
  - Source: `src/lib/legal-studio/documents/w3/cmp-16-dawn-raid-protocol.ts:64`

#### CMP-20 — Country Compliance Pack (Market Entry Baseline) (category CMP)

- **VR-0327** — note: `[VERIFY]` — jurisdiction inferred from the sentence
  - Context: Opening a branch or office abroad is subject to the Foreign Exchange Management Act, 1999 and the directions of the Reserve Bank of India on overseas offices, through an authorised dealer bank [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/cmp-20-country-compliance-pack.ts:40`
- **VR-0328** — note: `[VERIFY current period]` — jurisdiction inferred from the sentence
  - Context: Selling from India to customers in the country requires no foreign-exchange approval; export receipts must be realised and repatriated within the period set by the Foreign Exchange Management (Export of Goods and Services) Regulations [VERIFY current period].
  - Source: `src/lib/legal-studio/documents/w4/cmp-20-country-compliance-pack.ts:43`

#### CMP-27 — Investigation Protocol (category CMP)

- **VR-0206** — note: `[VERIFY current position on in-house counsel]` — jurisdiction inferred from the sentence
  - Context: In India, professional communications with an advocate are protected by section 132 of the Bharatiya Sakshya Adhiniyam, 2023; whether communications with in-house lawyers are protected is uncertain, so the direction of external counsel should be used for high-severity matters [VERIFY current position on in-house counsel].
  - Source: `src/lib/legal-studio/documents/w3/cmp-27-investigation-protocol.ts:34`

#### CNS-03 — Subscription & Auto-renewal Compliance Checklist (category CNS)

- **VR-0341** — note: `[VERIFY current limit]` — jurisdiction inferred from the sentence
  - Context: Recurring card and UPI payments must be set up as an e-mandate under the Reserve Bank of India framework for processing e-mandates on recurring transactions, with additional factor authentication at registration and for any debit above the limit set by the Reserve Bank of India [VERIFY current limit].
  - Source: `src/lib/legal-studio/documents/w4/cns-03-subscription-auto-renewal-checklist.ts:101`

#### COM-24 — Parent Company Guarantee / Deed of Guarantee (category COM)

- **VR-0210** — note: `[VERIFY the current proviso and exemption conditions]` — jurisdiction inferred from the sentence
  - Context: This Guarantee is given in connection with a loan to a wholly owned subsidiary of the Guarantor and is accordingly exempt from the special-resolution requirement of section 186(3) of the Companies Act, 2013 [VERIFY the current proviso and exemption conditions];
  - Source: `src/lib/legal-studio/documents/w3/com-24-parent-company-guarantee.ts:104`
- **VR-0213** — note: `[VERIFY the current regulation and any reporting requirement]` — jurisdiction inferred from the sentence
  - Context: The Guarantor confirms that this Guarantee may be given and honoured under the Foreign Exchange Management Act, 1999 and the regulations made under it on guarantees given by persons resident in India in favour of persons resident outside India [VERIFY the current regulation and any reporting requirement], and that any payment under it shall be remitted through an authorised dealer bank in acc
  - Source: `src/lib/legal-studio/documents/w3/com-24-parent-company-guarantee.ts:125`

#### COM-26 — Joint Venture / Strategic Alliance Agreement (category COM)

- **VR-0215** — note: `[VERIFY rule reference]` — jurisdiction inferred from the sentence
  - Context: … its investment) is an entity of, or a citizen of, a country that shares a land border with India, its investment requires the prior approval of the Government of India under Press Note 3 (2020 Series) as given effect in rule 6(a) of the Foreign Exchange Management (Non-debt Instruments) Rules, 2019 [VERIFY rule reference]
  - Source: `src/lib/legal-studio/documents/w3/com-26-joint-venture-agreement.ts:192`
- **VR-0216** — note: `[VERIFY]` — jurisdiction inferred from the sentence
  - Context: The JV Company shall not make any investment in India that would breach the restrictions in those rules on structures with more than two layers of subsidiaries [VERIFY].
  - Source: `src/lib/legal-studio/documents/w3/com-26-joint-venture-agreement.ts:199`

#### COM-32 — Escrow Agreement (Source Code / Funds) (category COM)

- **VR-0223** — note: `[VERIFY]` — jurisdiction inferred from the sentence
  - Context: … the Depositor or the Beneficiary is resident outside India, the Escrow Account shall be maintained with an authorised dealer (Category-I) bank and every deposit and release shall comply with the Foreign Exchange Management Act, 1999 and the directions of the Reserve Bank of India on escrow accounts [VERIFY], and any tax required to be withheld on a release shall be withheld and certified.
  - Source: `src/lib/legal-studio/documents/w3/com-32-escrow-agreement.ts:95`

#### COR-01 — Shareholders’ Agreement (category COR)

- **VR-0224** — note: `[VERIFY section references for the 2025 Act]` — jurisdiction inferred from the sentence
  - Context: return \`the Income-tax Act, 2025 (in the provision corresponding to ${section1961} of the Income-tax Act, 1961) [VERIFY section references for the 2025 Act]
  - Source: `src/lib/legal-studio/documents/w3/cor-01-shareholders-agreement.ts:31`

#### COR-03 — Share Purchase Agreement (category COR)

- **VR-0227** — note: `[VERIFY the current limits]` — jurisdiction inferred from the sentence
  - Context: … tion Commission of India under section 6(2) of the Competition Act, 2002, whether because the asset, turnover and deal-value thresholds in section 5 are not met or because an exemption applies (including the exemption for targets with assets or turnover in India below the notified de minimis limits [VERIFY the current limits]).
  - Source: `src/lib/legal-studio/documents/w3/cor-03-share-purchase-agreement.ts:89`

#### COR-05 — Loan / Inter-Corporate Deposit Agreement (category COR)

- **VR-0228** — note: `[VERIFY the current parameters]` — jurisdiction inferred from the sentence
  - Context: … harges in foreign currency or Indian rupees (other than withholding tax), shall not exceed the ceiling, and the Loan shall meet the minimum average maturity and other parameters, that the external commercial borrowings framework of the Reserve Bank of India sets for the Loan at the date of drawdown [VERIFY the current parameters].
  - Source: `src/lib/legal-studio/documents/w3/cor-05-loan-agreement.ts:64`

#### COR-10 — Business Transfer Agreement (Slump Sale) (category COR)

- **VR-0235** — note: `[VERIFY the route for the acquisition of an Indian business by a person resident outside India]` — jurisdiction inferred from the sentence
  - Context: … eree is a person resident outside India, it shall acquire the Undertaking through an Indian company in which it has invested in compliance with ${NDI}, and that company shall adhere to this Agreement as transferee before Closing; the Consideration shall be received in India through banking channels [VERIFY the route for the acquisition of an Indian business by a person resident outside India].
  - Source: `src/lib/legal-studio/documents/w3/cor-10-business-transfer-agreement.ts:105`

#### COR-14 — Risk Factor Backup File (category COR)

- **VR-0343** — note: `[VERIFY schedule reference for the filing type]` — jurisdiction inferred from the sentence
  - Context: … ers to civil liability to investors (section 35); a private placement offer letter is subject to section 42, and an offer document for a public issue must contain the risk factors required by the Securities and Exchange Board of India (Issue of Capital and Disclosure Requirements) Regulations, 2018 [VERIFY schedule reference for the filing type].
  - Source: `src/lib/legal-studio/documents/w4/cor-14-risk-factor-backup-file.ts:23`

#### EMP-03 — Fixed-Term Employment Contract

- **VR-0143** — note: `[VERIFY]` — jurisdiction inferred from the sentence
  - Context: … a fixed-term employee, the Employee is entitled under section 53 of the Code on Social Security, 2020 to gratuity on a pro rata basis for the period of service, without the five (5) year minimum that applies to permanent employees, once the Employee has completed one (1) year of continuous service [VERIFY].
  - Source: `src/lib/legal-studio/documents/w2/emp-03-fixed-term-contract.ts:183`

#### EMP-04 — Independent Contractor Agreement (category EMP)

- **VR-0068** — note: `[VERIFY the provision of the Income-tax Act, 2025 corresponding to sections 194C and 194J of the Income-tax Act, 1961]` — jurisdiction inferred from the sentence
  - Context: The Company shall deduct tax at source from each payment at the rate applicable to {{tds\_category}} under the Income-tax Act, 2025 [VERIFY the provision of the Income-tax Act, 2025 corresponding to sections 194C and 194J of the Income-tax Act, 1961], and shall furnish the Contractor with the prescribed certificate of tax deducted.
  - Source: `src/lib/legal-studio/documents/emp-04-contractor-agreement.ts:64`

#### EMP-08 — Separation & Release (Settlement) Agreement (category EMP)

- **VR-0145** — note: `[VERIFY]`
  - Context: Wages and dues payable on separation shall be paid within two (2) working days of the Separation Date as required by section 17(2) of the Code on Wages, 2019, and gratuity within the time prescribed by the Code on Social Security, 2020 [VERIFY].
  - Source: `src/lib/legal-studio/documents/w2/emp-08-separation-release.ts:39`
- **VR-0146** — note: `[VERIFY]`
  - Context: The Company shall apply any exemption that the Income-tax Act, 2025 provides for compensation on retrenchment or voluntary retirement, leave encashment or gratuity, to the extent the Employee is eligible [VERIFY], and shall deduct tax at source on the balance.
  - Source: `src/lib/legal-studio/documents/w2/emp-08-separation-release.ts:55`

#### EMP-19 — Secondment / Assignment Letter (Cross-border) (category EMP)

- **VR-0239** — note: `[VERIFY transfer-pricing position]` — jurisdiction inferred from the sentence
  - Context: … '}; the parties confirm, on the basis of their transfer-pricing documentation, that this is consistent with the transfer-pricing law of India and the host country [VERIFY transfer-pricing position]
  - Source: `src/lib/legal-studio/documents/w3/emp-19-secondment-agreement.ts:157`

#### EMP-21 — ESOP Grant Letter (category EMP)

- **VR-0241** — note: `[VERIFY the current reporting form and time limit]` — jurisdiction inferred from the sentence
  - Context: As you are resident outside India, Shares are issued to you in compliance with the Foreign Exchange Management Act, 1999 and the Foreign Exchange Management (Non-debt Instruments) Rules, 2019, and the Company files the reporting with the Reserve Bank of India that they require [VERIFY the current reporting form and time limit].
  - Source: `src/lib/legal-studio/documents/w3/emp-21-esop-grant-letter.ts:93`
- **VR-0242** — note: `[VERIFY the section and conditions under the 2025 Act]` — jurisdiction inferred from the sentence
  - Context: … ligible start-up, the payment or deduction of tax on the perquisite may be deferred until the earliest of the end of forty-eight (48) months from the end of the relevant assessment year, the sale of the Shares, and the end of your employment, where the conditions of the Income-tax Act, 2025 are met [VERIFY the section and conditions under the 2025 Act].
  - Source: `src/lib/legal-studio/documents/w3/emp-21-esop-grant-letter.ts:110`

#### EMP-27 — Equal Opportunity, Anti-Harassment & Grievance Policy (Global) (category EMP)

- **VR-0250** — note: `[VERIFY the period of the Committee proceedings]`
  - Context: … worker may also raise a dispute about an individual grievance before the Grievance Redressal Committee constituted under section 4 of the Industrial Relations Code, 2020, within one (1) year of the cause of action, and the Committee completes its proceedings within the time that section prescribes [VERIFY the period of the Committee proceedings].
  - Source: `src/lib/legal-studio/documents/w3/emp-27-equal-opportunity-grievance-policy.ts:79`

#### EMP-28 — Standing Orders (India) / Works Rules (Japan) / Internal Rules (category EMP)

- **VR-0352** — note: `[VERIFY section]`
  - Context: A worker may be suspended pending an inquiry into misconduct and is then paid subsistence allowance at the rates the Code prescribes (at least half of wages for the first ninety days and three-quarters thereafter where the inquiry is prolonged for reasons not attributable to the worker) [VERIFY section].
  - Source: `src/lib/legal-studio/documents/w4/emp-28-standing-orders-work-rules.ts:73`
- **VR-0353** — note: `[VERIFY sections 29 to 33 of the Code and the State rules for {{establishment_state}}]`
  - Context: … representatives, hears objections and certifies them; where the Company adopts the model standing orders notified by the appropriate Government, they are deemed certified to that extent [VERIFY sections 29 to 33 of the Code and the State rules for {{establishment\_state}}].
  - Source: `src/lib/legal-studio/documents/w4/emp-28-standing-orders-work-rules.ts:92`
- **VR-0354** — note: `[VERIFY]`
  - Context: The appropriate Government may have exempted establishments in the information technology sector in {{establishment\_state}} from Chapter IV; any exemption relied on is recorded on this file [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/emp-28-standing-orders-work-rules.ts:92`

#### GOV-02 — Circular / Written Resolution (category GOV)

- **VR-0155** — note: `[VERIFY the requirement of ${the}]` — jurisdiction inferred from the sentence
  - Context: return \`notarised in India and apostilled by the Ministry of External Affairs of the Government of India under ${HAGUE} where ${the} is a party to it, or otherwise attested by that Ministry and legalised by the embassy or a consulate of ${the} in India [VERIFY the requirement of ${the}]${translate}
  - Source: `src/lib/legal-studio/documents/w2/gov-02-circular-resolution.ts:70`

#### GOV-12 — New-Country Entity Formation Checklist (category GOV)

- **VR-0361** — note: `[VERIFY the current direction and any reporting]` — jurisdiction inferred from the sentence
  - Context: Opening it, and remitting funds to meet its expenses, is done through the Company's authorised dealer bank under the Foreign Exchange Management Act, 1999 and the directions of the Reserve Bank of India for overseas offices of Indian entities [VERIFY the current direction and any reporting].
  - Source: `src/lib/legal-studio/documents/w4/gov-12-entity-formation-checklist.ts:64`

#### GOV-13 — Director Appointment Letter & Consent (India DIR-2) (category GOV)

- **VR-0253** — note: `[VERIFY current Ministry of Corporate Affairs requirement]` — jurisdiction inferred from the sentence
  - Context: … ddress documents supporting your Director Identification Number and your forms must, where the Ministry of Corporate Affairs requires it, be notarised and apostilled in ${theCountry(c)} (or, if ${theCountry(c)} is not a party to the Hague Apostille Convention, legalised by the Indian mission there) [VERIFY current Ministry of Corporate Affairs requirement].
  - Source: `src/lib/legal-studio/documents/w3/gov-13-director-appointment-letter.ts:100`

#### GOV-14 — Director Resignation Letter & Filing (India DIR-11 / DIR-12) (category GOV)

- **VR-0254** — note: `[VERIFY current rule text]` — jurisdiction inferred from the sentence
  - Context: … ned signature, and, if the Director is a foreign national without a digital signature certificate issued in India, any Form DIR-11 may be signed by another director of the Company who is resident in India, as rule 16 of the Companies (Appointment and Qualification of Directors) Rules, 2014 provides [VERIFY current rule text].
  - Source: `src/lib/legal-studio/documents/w3/gov-14-director-resignation-letter.ts:70`

#### GOV-21 — Legal Matter / Board Legal Report (category GOV)

- **VR-0366** — note: `[VERIFY]` — jurisdiction inferred from the sentence
  - Context: In India, communications with an advocate for the purpose of legal advice are protected under sections 132 to 134 of the Bharatiya Sakshya Adhiniyam, 2023; whether advice given by in-house counsel in employment is protected in the same way is not settled [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/gov-21-board-legal-report.ts:21`

#### INC-01 — Incident Response Plan – Legal Annex (category INC)

- **VR-0368** — note: `[VERIFY commencement of rule 7]` — jurisdiction inferred from the sentence
  - Context: … ach, intimate each affected Data Principal and the Data Protection Board of India without delay, and give the Board a detailed report within seventy-two hours of becoming aware of it (Digital Personal Data Protection Act, 2023, section 8(6), and Digital Personal Data Protection Rules, 2025, rule 7) [VERIFY commencement of rule 7]
  - Source: `src/lib/legal-studio/documents/w4/inc-01-ir-legal-annex.ts:36`
- **VR-0369** — note: `[VERIFY]` — jurisdiction inferred from the sentence
  - Context: Privilege may not protect material in every jurisdiction, and in India its reach for in-house counsel is not settled [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/inc-01-ir-legal-annex.ts:93`

#### INC-03 — Incident Notifiability Decision Memo (category INC)

- **VR-0374** — note: `[VERIFY commencement of rule 7]` — jurisdiction inferred from the sentence
  - Context: … e threshold: every personal data breach must be intimated to the Data Protection Board of India and to each affected Data Principal (section 8(6)), without delay and with a detailed report to the Board within seventy-two hours of becoming aware (Digital Personal Data Protection Rules, 2025, rule 7) [VERIFY commencement of rule 7].
  - Source: `src/lib/legal-studio/documents/w4/inc-03-notifiability-decision-memo.ts:47`

#### INC-04 — Cyber Incident Materiality Assessment (SEC Item 1.05) (category INC)

- **VR-0376** — note: `[VERIFY]` — jurisdiction inferred from the sentence
  - Context: If the Company's securities are listed in India, the disclosure obligations of the Securities and Exchange Board of India (Listing Obligations and Disclosure Requirements) Regulations, 2015 are assessed in parallel [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/inc-04-cyber-materiality-assessment.ts:63`

#### INC-06 — Ransomware Response Protocol (category INC)

- **VR-0378** — note: `[VERIFY for the payment route proposed]` — jurisdiction inferred from the sentence
  - Context: … ences of raising or providing funds for a terrorist act or organisation), the Prevention of Money-laundering Act, 2002, the Foreign Exchange Management Act, 1999 (a lawful remittance channel is required for any payment from India), the Bharatiya Nyaya Sanhita, 2023 and the applicable sanctions laws [VERIFY for the payment route proposed];
  - Source: `src/lib/legal-studio/documents/w4/inc-06-ransomware-protocol.ts:31`

#### IP-01 — IP Assignment Deed (category IP)

- **VR-0156** — note: `[VERIFY current form number]` — jurisdiction inferred from the sentence
  - Context: if (yes(c, 'has\_designs')) india.push('apply to the Controller to register Vouli IQ's title to any Indian registered design under the Designs Act, 2000 [VERIFY current form number]
  - Source: `src/lib/legal-studio/documents/w2/ip-01-ip-assignment-deed.ts:73`
- **VR-0158** — note: `[VERIFY the article and rate under the stamp law of the state of execution]` — jurisdiction inferred from the sentence
  - Context: … owledge that this Deed is an instrument chargeable with stamp duty in India under the Indian Stamp Act, 1899 or the stamp law of the state of {{execution\_state}}, and that the duty payable depends on whether that law charges it as a conveyance, an assignment or an agreement and on the Consideration [VERIFY the article and rate under the stamp law of the state of execution].
  - Source: `src/lib/legal-studio/documents/w2/ip-01-ip-assignment-deed.ts:191`

#### IP-15 — Copyright / Content Licence Agreement (Inbound) (category IP)

- **VR-0266** — note: `[VERIFY section and form references under the 2025 Act]` — jurisdiction inferred from the sentence
  - Context: … eement between India and the Licensor's country of residence where the Licensor provides, before payment, a tax residency certificate, Form 10F (or its successor) and any other document the law requires, and shall provide the certificate of tax withheld so that the Licensor can claim credit for it [VERIFY section and form references under the 2025 Act].
  - Source: `src/lib/legal-studio/documents/w3/ip-15-content-licence-inbound.ts:64`

#### IP-16 — Domain Name Transfer Agreement (category IP)

- **VR-0267** — note: `[VERIFY whether withholding applies to the purchase of a domain name from a non-resident]` — jurisdiction inferred from the sentence
  - Context: … ent to a non-resident, applying the reduced rate under the Double Taxation Avoidance Agreement between India and the Seller's country of residence where the Seller provides a tax residency certificate and Form 10F (or its successor) before payment, and shall provide the certificate of tax withheld [VERIFY whether withholding applies to the purchase of a domain name from a non-resident].
  - Source: `src/lib/legal-studio/documents/w3/ip-16-domain-name-transfer.ts:32`

#### IP-17 — Patent / Technology Licence Agreement (category IP)

- **VR-0268** — note: `[VERIFY section and form references under the 2025 Act]` — jurisdiction inferred from the sentence
  - Context: … hnical services paid to the Licensor as the Income-tax Act, 2025 requires, shall furnish the information about the remittance the Indian tax and foreign-exchange rules require (including through a chartered accountant's certificate where required), and shall remit through an authorised dealer bank [VERIFY section and form references under the 2025 Act].
  - Source: `src/lib/legal-studio/documents/w3/ip-17-patent-technology-licence.ts:64`

#### LIT-04 — Settlement Agreement (Commercial Dispute) (category LIT)

- **VR-0163** — note: `[VERIFY the article and rate under the stamp law of the state of execution]` — jurisdiction inferred from the sentence
  - Context: This Agreement is an instrument chargeable with stamp duty in India, as an agreement or, to the extent it transfers or settles any property or right, at the rate applicable to that instrument, under the Indian Stamp Act, 1899 or the stamp law of the state of {{execution\_state}} [VERIFY the article and rate under the stamp law of the state of execution].
  - Source: `src/lib/legal-studio/documents/w2/lit-04-settlement-agreement.ts:222`

#### LIT-06 — Outside Counsel / Forensic Engagement Letter (privileged) (category LIT)

- **VR-0164** — note: `[VERIFY section numbers]` — jurisdiction inferred from the sentence
  - Context: … ations between Vouli IQ and Counsel made in the course of and for the purpose of Counsel's professional engagement, and documents prepared for that purpose, are protected from disclosure by the provisions of the Bharatiya Sakshya Adhiniyam, 2023 on professional communications (sections 132 to 134) [VERIFY section numbers].
  - Source: `src/lib/legal-studio/documents/w2/lit-06-counsel-engagement-letter.ts:23`

#### LIT-08 — Common Interest / Joint Defence Agreement (category LIT)

- **VR-0167** — note: `[VERIFY]` — jurisdiction inferred from the sentence
  - Context: In India, the protection of professional communications under the Bharatiya Sakshya Adhiniyam, 2023 is not expressly extended to communications shared between parties with a common interest, and the extent to which Indian courts will recognise common-interest privilege is not settled [VERIFY].
  - Source: `src/lib/legal-studio/documents/w2/lit-08-common-interest-agreement.ts:28`

#### LIT-13 — Privilege Protocol (category LIT)

- **VR-0273** — note: `[VERIFY current case law]` — jurisdiction inferred from the sentence
  - Context: A lawyer employed full-time by a company is not permitted to practise as an advocate while so employed (Bar Council of India Rules, Part VI, Chapter II, rule 49), and the extent to which communications with in-house counsel are protected under sections 132 and 134 is not settled [VERIFY current case law].
  - Source: `src/lib/legal-studio/documents/w3/lit-13-privilege-protocol.ts:24`
- **VR-0277** — note: `[VERIFY]` — jurisdiction inferred from the sentence
  - Context: … st counsel in giving legal advice or in connection with actual or anticipated litigation, reports only to counsel, and keeps its work confidential.${us} In India, protection for communications made through an advocate's agents depends on their acting for the advocate, and the same structure is used [VERIFY].
  - Source: `src/lib/legal-studio/documents/w3/lit-13-privilege-protocol.ts:53`

#### LIT-16 — Cross-border Discovery Protocol (category LIT)

- **VR-0390** — note: `[VERIFY current declarations]` — jurisdiction inferred from the sentence
  - Context: … y declare that it will not execute Letters of Request for pre-trial discovery of documents as known in common-law countries, and many States have made that declaration, some in qualified form; the declarations of India and of each State in which evidence is held are checked before a request is made [VERIFY current declarations].
  - Source: `src/lib/legal-studio/documents/w4/lit-16-cross-border-discovery-protocol.ts:26`

#### PRV-01 — Privacy Notice (Website / Customer) (category PRV)

- **VR-0172** — note: `[VERIFY response period under the DPDP Rules, 2025]` — jurisdiction inferred from the sentence
  - Context: We will acknowledge your grievance promptly and respond within the period prescribed under the DPDP Act and the rules made under it [VERIFY response period under the DPDP Rules, 2025].
  - Source: `src/lib/legal-studio/documents/w2/prv-01-privacy-notice.ts:242`

#### PRV-03 — Consent Notice & Consent Form (DPDP-compliant) (category PRV)

- **VR-0174** — note: `[VERIFY commencement of section 5 and rule 3 on the date of use]` — jurisdiction inferred from the sentence
  - Context: We give this notice in the form required by section 5 of the DPDP Act and rule 3 of the Digital Personal Data Protection Rules, 2025 (the "DPDP Rules") [VERIFY commencement of section 5 and rule 3 on the date of use].
  - Source: `src/lib/legal-studio/documents/w2/prv-03-consent-notice-form.ts:81`

#### PRV-10 — Personal Data Breach Notification – Regulator (category INC)

- **VR-0180** — note: `[VERIFY commencement of rule 7 of the Digital Personal Data Protection Rules, 2025]` — jurisdiction inferred from the sentence
  - Context: Data Protection Board of India, where personal data processed in India or in connection with offering goods or services to Data Principals in India is affected: intimation without delay, and a detailed report ${by(c, 72, 'within seventy-two (72) hours')} [VERIFY commencement of rule 7 of the Digital Personal Data Protection Rules, 2025]
  - Source: `src/lib/legal-studio/documents/w2/prv-10-breach-notification-regulator.ts:79`

#### PRV-11 — Personal Data Breach Notification – Individuals / Customers (category INC)

- **VR-0181** — note: `[VERIFY commencement of section 8(6) and rule 7 on the date of this notice]`
  - Context: This notice is the intimation that Vouli IQ gives to each affected Data Principal under ${DPDP} [VERIFY commencement of section 8(6) and rule 7 on the date of this notice].
  - Source: `src/lib/legal-studio/documents/w2/prv-11-breach-notice-individuals.ts:58`
- **VR-0182** — note: `[VERIFY commencement of section 8(6) and rule 7 on the date of this notice]`
  - Context: Where the Digital Personal Data Protection Act, 2023 of India also applies to the processing, this notice is also the intimation required by ${DPDP} [VERIFY commencement of section 8(6) and rule 7 on the date of this notice].
  - Source: `src/lib/legal-studio/documents/w2/prv-11-breach-notice-individuals.ts:60`

#### PRV-12 — Global Privacy Policy (Internal) (category PRV)

- **VR-0288** — note: `[VERIFY commencement and period]`
  - Context: India: the Company responds to a request or grievance of a Data Principal within the period published with its grievance redressal mechanism and in any case within the period the DPDP Rules, 2025 prescribe, which is ninety (90) days for grievances [VERIFY commencement and period].
  - Source: `src/lib/legal-studio/documents/w3/prv-12-global-privacy-policy.ts:42`
- **VR-0291** — note: `[VERIFY periodicity and algorithmic due-diligence requirements]` — jurisdiction inferred from the sentence
  - Context: (b) has appointed an independent data auditor to evaluate its compliance; and (c) carries out a data protection impact assessment and a periodic audit, at the intervals and in the manner the DPDP Rules, 2025 prescribe [VERIFY periodicity and algorithmic due-diligence requirements].
  - Source: `src/lib/legal-studio/documents/w3/prv-12-global-privacy-policy.ts:89`
- **VR-0292** — note: `[VERIFY commencement]` — jurisdiction inferred from the sentence
  - Context: Logs and records that the law requires to be kept, including the logs of processing that the DPDP Rules, 2025 require to be retained for at least one (1) year [VERIFY commencement] and the logs required by the CERT-In Directions of 28 April 2022 (one hundred and eighty
  - Source: `src/lib/legal-studio/documents/w3/prv-12-global-privacy-policy.ts:128`

#### PRV-18 — DPO / Supervisory Authority Registration Filing (category PRV)

- **VR-0398** — note: `[VERIFY commencement]`
  - Context: … from the date the relevant provisions of the DPDP Act and Rules come into force [VERIFY commencement], and on the day of any change
  - Source: `src/lib/legal-studio/documents/w4/prv-18-dpo-registration-filing.ts:52`

#### PRV-22 — Data Transfer Map (category PRV)

- **VR-0419** — note: `[VERIFY]` — jurisdiction inferred from the sentence
  - Context: India: the DPDP Act permits transfers of personal data outside India except to a country or territory that the Central Government restricts by notification (section 16(1)); no such notification had been issued at the date of this {{doc\_noun}} [VERIFY], and transfers remain subject to any conditions the DPDP Rules, 2025 or a sectoral regula
  - Source: `src/lib/legal-studio/documents/w4/prv-22-data-transfer-map.ts:55`

#### PRV-27 — Children’s Data & Education Use Policy (category PRV)

- **VR-0295** — note: `[VERIFY the scope of the exemption]` — jurisdiction inferred from the sentence
  - Context: Where the DPDP Rules, 2025 exempt processing by or on behalf of an educational institution for educational activities or for the safety of children from parts of section 9, the Group relies on that exemption only to the extent it applies [VERIFY the scope of the exemption].
  - Source: `src/lib/legal-studio/documents/w3/prv-27-childrens-data-policy.ts:65`

#### PRV-28 — Consent Manager / Consent Record Template (category PRV)

- **VR-0425** — note: `[VERIFY commencement]` — jurisdiction inferred from the sentence
  - Context: Consent Managers keep their own records of consents for the period the DPDP Rules, 2025 prescribe; the obligations on Consent Managers apply from the date those Rules bring them into force [VERIFY commencement].
  - Source: `src/lib/legal-studio/documents/w4/prv-28-consent-record.ts:71`

#### REC-01 — Records Retention Schedule (category REC)

- **VR-0426** — note: `[VERIFY period under the Income-tax Act, 2025]` — jurisdiction inferred from the sentence
  - Context: income-tax books and documents: the period prescribed under the income-tax law in force for the year concerned [VERIFY period under the Income-tax Act, 2025]
  - Source: `src/lib/legal-studio/documents/w4/rec-01-records-retention-schedule.ts:34`
- **VR-0427** — note: `[VERIFY]` — jurisdiction inferred from the sentence
  - Context: personal data: erased once the specified purpose is no longer being served and retention is not required by law (DPDP Act, 2023, section 8(7)), subject to any minimum retention of personal data and logs that the DPDP Rules, 2025 prescribe [VERIFY]
  - Source: `src/lib/legal-studio/documents/w4/rec-01-records-retention-schedule.ts:36`

#### REC-02 — Records Management Policy (category REC)

- **VR-0301** — note: `[VERIFY period under the 2025 Act]` — jurisdiction inferred from the sentence
  - Context: … nt to goods and services tax, kept for seventy-two (72) months from the due date of the annual return for the year to which they relate (Central Goods and Services Tax Act, 2017, section 36); records relevant to income tax, kept for the period the Income-tax Act, 2025 and the rules under it require [VERIFY period under the 2025 Act];
  - Source: `src/lib/legal-studio/documents/w3/rec-02-records-management-policy.ts:70`
- **VR-0302** — note: `[VERIFY periods under the state rules]` — jurisdiction inferred from the sentence
  - Context: … [VERIFY period under the 2025 Act]; information and communication technology system logs, kept for a rolling period of one hundred and eighty (180) days within India (CERT-In Directions of 28 April 2022); and employment records, kept for the periods the labour codes and the rules under them require [VERIFY periods under the state rules].
  - Source: `src/lib/legal-studio/documents/w3/rec-02-records-management-policy.ts:70`

#### REG-10 — Sector Obligations Register & Regulated Deal Sector Checklist (category REG)

- **VR-0436** — note: `[VERIFY the current SEBI circulars]` — jurisdiction inferred from the sentence
  - Context: confirm the customer's category under the SEBI Cybersecurity and Cyber Resilience Framework (2024) and the outsourcing requirements that apply to it [VERIFY the current SEBI circulars]
  - Source: `src/lib/legal-studio/documents/w4/reg-10-sector-obligations-register.ts:65`

#### SEC-03 — India Regulated Entity Outsourcing Addendum (RBI / SEBI / IRDAI) (category SEC)

- **VR-0187** — note: `[VERIFY the current IRDAI instruments]` — jurisdiction inferred from the sentence
  - Context: case 'irdai': return 'the IRDAI regulations on outsourcing of activities by Indian insurers, the IRDAI Information and Cyber Security Guidelines, 2023 and the IRDAI regulations on the maintenance of insurance records, in each case as amended, consolidated or replaced [VERIFY the current IRDAI instruments]
  - Source: `src/lib/legal-studio/documents/w2/sec-03-regulated-entity-outsourcing-addendum.ts:29`

#### TAX-01 — Intercompany Services Agreement (category TAX)

- **VR-0191** — note: `[VERIFY section references for the 2025 Act]` — jurisdiction inferred from the sentence
  - Context: export const INDIA\_TP\_LAW = 'the transfer-pricing provisions of the Income-tax Act, 2025 (corresponding to sections 92 to 92F of the Income-tax Act, 1961) [VERIFY section references for the 2025 Act]
  - Source: `src/lib/legal-studio/documents/w2/tax-01-intercompany-services-agreement.ts:34`
- **VR-0192** — note: `[VERIFY form number]` — jurisdiction inferred from the sentence
  - Context: … y shall keep the information and documents that the transfer-pricing law of its jurisdiction requires for the Services and the Fee, including in India the documentation required by the Income-tax Act and the accountant's report in Form 3CEB (or the corresponding form under the Income-tax Act, 2025 [VERIFY form number]) for each tax year, and any master-file and country-by-country reporting obligations of t
  - Source: `src/lib/legal-studio/documents/w2/tax-01-intercompany-services-agreement.ts:134`

#### TAX-03 — Tax Residency & No-PE Declaration (DTAA pack) (category TAX)

- **VR-0193** — note: `[VERIFY section reference]` — jurisdiction inferred from the sentence
  - Context: A Tax Residency Certificate is a necessary, but not sufficient, condition for claiming relief under the DTAA (section 90(4) of the Income-tax Act, 1961, and the corresponding provision of the Income-tax Act, 2025 [VERIFY section reference]).
  - Source: `src/lib/legal-studio/documents/w2/tax-03-tax-residency-no-pe-declaration.ts:133`
- **VR-0194** — note: `[VERIFY form number]` — jurisdiction inferred from the sentence
  - Context: To the extent the Tax Residency Certificate does not contain them, the Payee confirms the following particulars, which it shall also furnish in Form 10F (or the corresponding form under the Income-tax Act, 2025 [VERIFY form number]): (a) its status: ${c.
  - Source: `src/lib/legal-studio/documents/w2/tax-03-tax-residency-no-pe-declaration.ts:135`
- **VR-0195** — note: `[VERIFY the provision of the Income-tax Act, 2025 and the rules]` — jurisdiction inferred from the sentence
  - Context: … ion and its Tax Residency Certificate contain its name, e-mail address, contact number, address in its country of residence, Tax Residency Certificate and tax identification number, which are the particulars that the Income-tax Act and the rules under it accept in lieu of a permanent account number [VERIFY the provision of the Income-tax Act, 2025 and the rules].
  - Source: `src/lib/legal-studio/documents/w2/tax-03-tax-residency-no-pe-declaration.ts:139`

#### TAX-04 — Transfer Pricing Policy (category TAX)

- **VR-0446** — note: `[VERIFY section references for the 2025 Act]` — jurisdiction inferred from the sentence
  - Context: Chapter X of the Income-tax Act, 1961 (sections 92 to 92F) for tax years up to 2025-26, and the corresponding transfer-pricing provisions of the Income-tax Act, 2025 from tax year 2026-27 [VERIFY section references for the 2025 Act]
  - Source: `src/lib/legal-studio/documents/w4/tax-04-transfer-pricing-policy.ts:23`
- **VR-0448** — note: `[VERIFY rule reference]` — jurisdiction inferred from the sentence
  - Context: The most appropriate method is selected for each transaction under rule 10C of the Income-tax Rules, 1962 (or the corresponding rule under the Income-tax Act, 2025 [VERIFY rule reference]) and Chapter II of the OECD Guidelines.
  - Source: `src/lib/legal-studio/documents/w4/tax-04-transfer-pricing-policy.ts:89`
- **VR-0449** — note: `[VERIFY the range rule under the 2025 Act]` — jurisdiction inferred from the sentence
  - Context: Where six or more comparables are used, the arm's length range in India is the 35th to 65th percentile of their results, and a result outside the range is adjusted to the median [VERIFY the range rule under the 2025 Act].
  - Source: `src/lib/legal-studio/documents/w4/tax-04-transfer-pricing-policy.ts:89`
- **VR-0450** — note: `[VERIFY the provision and thresholds under the 2025 Act]` — jurisdiction inferred from the sentence
  - Context: Where a primary adjustment is made or agreed in India, the {{tp\_owner}} considers the secondary adjustment rules, under which excess money left with an associated enterprise must be repatriated within the prescribed time or be treated as an advance bearing interest [VERIFY the provision and thresholds under the 2025 Act].
  - Source: `src/lib/legal-studio/documents/w4/tax-04-transfer-pricing-policy.ts:100`

#### TAX-05 — Master File / Local File (incl. India Form 3CEB, 3CEAA) (category TAX)

- **VR-0451** — note: `[VERIFY form number]` — jurisdiction inferred from the sentence
  - Context: return year \>= 2026 ? \`the form corresponding to Form ${form} under the rules made under the Income-tax Act, 2025 [VERIFY form number]
  - Source: `src/lib/legal-studio/documents/w4/tax-05-master-local-file.ts:28`
- **VR-0453** — note: `[VERIFY]` — jurisdiction inferred from the sentence
  - Context: Because the group has more than one constituent entity resident in India, the group designates one of them to furnish the master file, and intimates the designation in ${itForm(y, '3CEAB')} at least thirty days before the due date [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/tax-05-master-local-file.ts:49`
- **VR-0454** — note: `[VERIFY section references for the 2025 Act]` — jurisdiction inferred from the sentence
  - Context: … e portal and signed with the digital signature certificate or electronic verification code of the authorised signatory; this {{doc\_noun}} is the supporting record and the source of their content. Failure to keep or furnish the documentation or the reports attracts penalties under the Income-tax Act [VERIFY section references for the 2025 Act].
  - Source: `src/lib/legal-studio/documents/w4/tax-05-master-local-file.ts:51`

#### TAX-06 — Country-by-Country Report & Notification (3CEAC / 3CEAD) (category TAX)

- **VR-0455** — note: `[VERIFY section references for the 2025 Act]` — jurisdiction inferred from the sentence
  - Context: It furnishes the report itself in India only if the parent's country does not require it, has no qualifying agreement with India for its exchange, or has systemically failed to exchange it, as the Income-tax Act provides; the {{tp\_owner}} confirms which applies before the notification is filed [VERIFY section references for the 2025 Act].
  - Source: `src/lib/legal-studio/documents/w4/tax-06-cbcr-notification.ts:45`
- **VR-0456** — note: `[VERIFY form number under the 2025 Act]` — jurisdiction inferred from the sentence
  - Context: Where the group has more than one constituent entity resident in India, the entity designated to file intimates the designation in the form the rules prescribe [VERIFY form number under the 2025 Act].
  - Source: `src/lib/legal-studio/documents/w4/tax-06-cbcr-notification.ts:47`
- **VR-0459** — note: `[VERIFY section references for the 2025 Act]` — jurisdiction inferred from the sentence
  - Context: Failure to notify or to furnish the report, or furnishing inaccurate particulars, attracts the penalties the Income-tax Act provides [VERIFY section references for the 2025 Act].
  - Source: `src/lib/legal-studio/documents/w4/tax-06-cbcr-notification.ts:76`

#### TAX-07 — Permanent Establishment Risk Guidelines (category TAX)

- **VR-0304** — note: `[VERIFY current thresholds and provision references under the 2025 Act]` — jurisdiction inferred from the sentence
  - Context: That rule applies to foreign Group companies (and to foreign customers and suppliers) dealing with India; the thresholds are those prescribed under the Income-tax Act, 2025 and the rules under it [VERIFY current thresholds and provision references under the 2025 Act].
  - Source: `src/lib/legal-studio/documents/w3/tax-07-pe-risk-guidelines.ts:97`

#### TAX-10 — Form 10F / Withholding Tax Self-declaration Pack (Payee) (category TAX)

- **VR-0305** — note: `[VERIFY the provision of the Income-tax Act, 2025 and the rules]` — jurisdiction inferred from the sentence
  - Context: … in place of an Indian permanent account number, the particulars set out in the clause headed "Form 10F Particulars", which the Income-tax Act and the rules under it accept from a non-resident without one [VERIFY the provision of the Income-tax Act, 2025 and the rules]
  - Source: `src/lib/legal-studio/documents/w3/tax-10-form-10f-wht-pack.ts:47`
- **VR-0306** — note: `[VERIFY form number]` — jurisdiction inferred from the sentence
  - Context: The Payee confirms the following particulars, which it has furnished or will furnish in Form 10F (or the corresponding form under the Income-tax Act, 2025 [VERIFY form number]) to the extent they are not contained in its Tax Residency Certificate:
  - Source: `src/lib/legal-studio/documents/w3/tax-10-form-10f-wht-pack.ts:61`

#### TAX-11 — Cost-sharing / Cost Contribution Arrangement (category TAX)

- **VR-0308** — note: `[VERIFY the goods and services tax treatment of balancing payments in India]` — jurisdiction inferred from the sentence
  - Context: The indirect-tax treatment of Contributions and balancing payments in each Participant's country is reviewed by the parties' tax advisers before the first payment [VERIFY the goods and services tax treatment of balancing payments in India].
  - Source: `src/lib/legal-studio/documents/w3/tax-11-cost-contribution-arrangement.ts:52`
- **VR-0310** — note: `[VERIFY section reference]` — jurisdiction inferred from the sentence
  - Context: … purposes it is an arrangement for the allocation of, or contribution to, costs incurred in connection with a benefit, service or facility provided for the benefit of associated enterprises, within section 92(2) of the Income-tax Act, 1961 and the corresponding provision of the Income-tax Act, 2025 [VERIFY section reference], so that the Contributions allocated to Vouli IQ are determined having regard to the arm
  - Source: `src/lib/legal-studio/documents/w3/tax-11-cost-contribution-arrangement.ts:81`

#### TRD-02 — Sanctions Screening Procedure (category TRD)

- **VR-0312** — note: `[VERIFY the reporting route for an entity that is not a regulated reporting entity]` — jurisdiction inferred from the sentence
  - Context: … me the applicable regime requires, including, where a US person is involved, a report to OFAC of blocked property or a rejected transaction within ten (10) business days (31 C.F.R. §§ 501.603 and 501.604), and in India to the authorities designated under the order made under section 51A of the UAPA [VERIFY the reporting route for an entity that is not a regulated reporting entity];
  - Source: `src/lib/legal-studio/documents/w3/trd-02-sanctions-screening-procedure.ts:89`

#### VEN-03 — Minimum Contractual Clauses Schedule (Vendor Flow-down) (category VEN)

- **VR-0314** — note: `[VERIFY the current RBI instrument]` — jurisdiction inferred from the sentence
  - Context: … ort IT services that Vouli IQ provides to a Customer regulated by the Reserve Bank of India (the "RBI"), the Vendor acknowledges that the Customer is subject to the RBI's directions on the outsourcing of information technology services (issued on 10 April 2023, as amended, consolidated or replaced) [VERIFY the current RBI instrument], and the Vendor shall: (a) grant the RBI, the Customer and persons authorised by either o
  - Source: `src/lib/legal-studio/documents/w3/ven-03-minimum-contract-clauses.ts:151`

### Ireland (IE) — 5 items

#### Country pack: Ireland — field socialSecurity

- **VR-0039** — note: `[VERIFY]`
  - Context: Employer PRSI contributions, and pension auto-enrolment from 2026 [VERIFY]
  - Source: `src/lib/legal-studio/countries.ts:148`

#### EMP-08 — Separation & Release (Settlement) Agreement (category EMP)

- **VR-0147** — note: `[VERIFY]`
  - Context: Nothing in this Agreement prevents a disclosure about sexual harassment or discrimination that the Employment Equality (Amendment) (Non-Disclosure Agreements) Act 2024 protects, and no obligation in it that restricts such a disclosure applies unless that Act's conditions are met [VERIFY].
  - Source: `src/lib/legal-studio/documents/w2/emp-08-separation-release.ts:227`

#### EMP-16 — Pay Transparency / Gender Pay Gap Report (category EMP)

- **VR-0348** — note: `[VERIFY current deadline]`
  - Context: … the gender pay gap report under the Employment Equality Act 1998 (Section 20A) (Gender Pay Gap Information) Regulations 2022', due: 'within six months of the snapshot date chosen in June [VERIFY current deadline]
  - Source: `src/lib/legal-studio/documents/w4/emp-16-pay-gap-report.ts:22`
- **VR-0349** — note: `[VERIFY portal status]`
  - Context: … within six months of the snapshot date chosen in June [VERIFY current deadline]', channel: 'publication on the employer's website and the national gender pay gap reporting portal [VERIFY portal status]
  - Source: `src/lib/legal-studio/documents/w4/emp-16-pay-gap-report.ts:22`

#### EMP-26 — Leave Policy (Statutory & Company) (category EMP)

- **VR-0245** — note: `[VERIFY current number of days]`
  - Context: (b) Sickness: statutory sick leave under the Sick Leave Act 2022 (currently five (5) days a year, paid at the statutory rate) [VERIFY current number of days], in addition to the company sick pay in this Policy;
  - Source: `src/lib/legal-studio/documents/w3/emp-26-leave-policy.ts:68`

### Japan (JP) — 5 items

#### COM-06 — Data Processing Agreement (Processor / Service-Provider Terms) (category PRV)

- **VR-0053** — note: `[VERIFY]`
  - Context: … to those that a business operator handling personal information must take under the APPI, as required by article 28(1) of the APPI, and shall provide the Customer with the information it needs to take the necessary measures and to respond to requests from principals under article 28(3) of the APPI [VERIFY].
  - Source: `src/lib/legal-studio/documents/com-06-dpa.ts:32`

#### GOV-04 — Power of Attorney (Corporate) (category GOV)

- **VR-0104** — note: `[VERIFY with the receiving authority]`
  - Context: A Japanese translation shall accompany it where a court, the Legal Affairs Bureau or another authority in Japan so requires, and a registration or filing in Japan may require the Attorney's authority to be evidenced in the form that authority prescribes [VERIFY with the receiving authority].
  - Source: `src/lib/legal-studio/documents/gov-04-power-of-attorney.ts:51`

#### GOV-12 — New-Country Entity Formation Checklist (category GOV)

- **VR-0359** — note: `[VERIFY the sector classification]`
  - Context: … aisha or godo kaisha) by registration with the Legal Affairs Bureau, with notarised articles for a kabushiki kaisha', 'the foreign direct investment notification under the Foreign Exchange and Foreign Trade Act (prior notification for designated business sectors, otherwise a post-investment report) [VERIFY the sector classification]
  - Source: `src/lib/legal-studio/documents/w4/gov-12-entity-formation-checklist.ts:25`

#### IP-14 — Trademark Coexistence / Consent Agreement (category IP)

- **VR-0264** — note: `[VERIFY the current consent rules under the Trademark Act]`
  - Context: In Japan, the Japan Patent Office may register a mark similar to an earlier registered mark where the earlier proprietor consents and there is no likelihood of confusion [VERIFY the current consent rules under the Trademark Act].
  - Source: `src/lib/legal-studio/documents/w3/ip-14-trademark-coexistence-agreement.ts:33`

#### LIT-02 — Legal Notice / Demand Letter (category LIT)

- **VR-0122** — note: `[VERIFY]`
  - Context: … default interest at the statutory rate under article 404 of the Civil Code (currently three per cent (3%) per annum, subject to periodic revision) [VERIFY]
  - Source: `src/lib/legal-studio/documents/lit-02-legal-notice.ts:120`

### Mexico (MX) — 11 items

#### Country pack: Mexico — field limitation

- **VR-0027** — note: `[VERIFY by claim type]`
  - Context: Commercial Code art. 1047: 10 years for commercial claims without a shorter special period; shorter periods apply to some claims (arts. 1043 to 1045) [VERIFY by claim type].
  - Source: `src/lib/legal-studio/countries-w2b.ts:54`

#### Country pack: Mexico — field workingTime

- **VR-0026** — note: `[VERIFY timetable]`
  - Context: … 8 hours a day / 48 hours a week (day shift), 7 hours at night; overtime paid at double for the first 9 hours a week and triple beyond (Federal Labour Law arts. 61, 66 to 68). A constitutional reform phasing the week down to 40 hours is under way [VERIFY timetable].
  - Source: `src/lib/legal-studio/countries-w2b.ts:44`

#### Country pack: Mexico — field breachClock

- **VR-0025** — note: `[VERIFY article]`
  - Context: … inform affected data subjects without delay of a breach that significantly affects their property or moral rights, so that they can take steps to protect them (Federal Law on the Protection of Personal Data Held by Private Parties, 2025) [VERIFY article]
  - Source: `src/lib/legal-studio/countries-w2b.ts:34`

#### Country pack: Mexico — field regulator

- **VR-0024** — note: `[VERIFY]`
  - Context: … the Secretariat of Anti-Corruption and Good Governance [VERIFY]
  - Source: `src/lib/legal-studio/countries-w2b.ts:33`

#### Country pack: Mexico — field wetInkFor

- **VR-0023** — note: `[VERIFY electronic form]`
  - Context: Instruments that must be granted before a notary public (public deed), such as real estate transfers, company incorporation and by-law amendments', 'Notarial powers of attorney', 'Negotiable instruments (títulos de crédito) [VERIFY electronic form]
  - Source: `src/lib/legal-studio/countries-w2b.ts:27`

#### CMP-10 — Competition Compliance Policy (category POL)

- **VR-0135** — note: `[VERIFY the current law and authority following the 2025 reform]`
  - Context: Law No. 12,529/2011 of Brazil', MX: 'the Mexican Federal Economic Competition Law [VERIFY the current law and authority following the 2025 reform]
  - Source: `src/lib/legal-studio/documents/w2/cmp-10-competition-compliance-policy.ts:31`

#### COM-06 — Data Processing Agreement (Processor / Service-Provider Terms) (category PRV)

- **VR-0056** — note: `[VERIFY the corresponding articles]`
  - Context: … hall not process it for any other purpose, shall implement the security measures described in Annex 2, shall keep it confidential, shall delete it when this DPA ends (unless the law requires its retention) and shall not transfer it except as instructed by the Customer or as permitted by the LFPDPPP [VERIFY the corresponding articles].
  - Source: `src/lib/legal-studio/documents/com-06-dpa.ts:51`

#### EMP-02 — Employment Agreement [shared helper emp-w2-countries.ts: W2\_HOURS] (category EMP)

- **VR-0082** — note: `[VERIFY the phased reduction of the maximum working week under the constitutional reform in progress]`
  - Context: The maximum working day is eight (8) hours for day work, seven (7) hours for night work and seven and one-half (7.5) hours for mixed work (Federal Labour Law, article 61) [VERIFY the phased reduction of the maximum working week under the constitutional reform in progress], with at least one (1) day of rest on full pay for every six (6) days of work (article 69
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:220`

#### EMP-04 — Independent Contractor Agreement [shared helper emp-w2-countries.ts: W2\_CONTRACTOR\_STATUS] (category EMP)

- **VR-0099** — note: `[VERIFY]`
  - Context: … ices are specialised services or works within the meaning of article 15 of that Law, the Contractor shall hold and maintain registration in the Registry of Specialised Service Providers (REPSE) and the Services shall not form part of the Company's corporate purpose or predominant economic activity [VERIFY].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:471`

#### EMP-07 — Proprietary Information and Invention Assignment Agreement [shared helper emp-w2-countries.ts: W2\_PIIA\_ASSIGN] (category EMP)

- **VR-0101** — note: `[VERIFY]`
  - Context: Rights in works created in the course of employment are governed by articles 83 and 84 of the Federal Copyright Law [VERIFY].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:498`

#### GOV-04 — Power of Attorney (Corporate) (category GOV)

- **VR-0107** — note: `[VERIFY with the Mexican notary]`
  - Context: Powers for lawsuits and collections, acts of administration or acts of ownership shall be read in accordance with article 2554 of the Federal Civil Code and the corresponding provision of the civil code of the state concerned [VERIFY with the Mexican notary].
  - Source: `src/lib/legal-studio/documents/gov-04-power-of-attorney.ts:54`

### Netherlands (NL) — 4 items

#### ACC-01 — Accessibility Policy (category ACC)

- **VR-0198** — note: `[VERIFY]`
  - Context: In the Netherlands, the European Accessibility Act is transposed by the Accessibility Act (Implementatiewet toegankelijkheidsvoorschriften) [VERIFY], and the Equal Treatment on the Grounds of Disability or Chronic Illness Act prohibits di
  - Source: `src/lib/legal-studio/documents/w3/acc-01-accessibility-policy.ts:206`

#### EMP-06 — Employer-of-Record (EOR) Services Agreement (category EMP)

- **VR-0144** — note: `[VERIFY]`
  - Context: In the Netherlands, the EOR shall be registered in the commercial register as a provider of workers in accordance with the Placement of Personnel by Intermediaries Act (Waadi), hold any certification or admission the law requires for hiring out workers [VERIFY], and apply to Assigned Workers the terms the Waadi and any applicable collective labour a
  - Source: `src/lib/legal-studio/documents/w2/emp-06-eor-services-agreement.ts:31`

#### GOV-04 — Power of Attorney (Corporate) (category GOV)

- **VR-0118** — note: `[VERIFY with the Dutch notary]`
  - Context: Where the act to be done by the Attorney requires a notarial deed in the Netherlands (for example a transfer of shares in a BV or of real estate), this Power of Attorney shall be in the form the Dutch civil-law notary requires, and a Dutch translation may be required [VERIFY with the Dutch notary].
  - Source: `src/lib/legal-studio/documents/gov-04-power-of-attorney.ts:78`

#### IP-13 — Invention Disclosure & Inventor Remuneration Form (category IP)

- **VR-0263** — note: `[VERIFY]`
  - Context: … trooiwet 1995), an invention made by an employee whose role is to make inventions of that kind belongs to the employer, and the Inventor is entitled to fair remuneration where the Inventor's salary does not reasonably compensate for the loss of the patent, having regard to its financial importance [VERIFY].
  - Source: `src/lib/legal-studio/documents/w3/ip-13-invention-disclosure-form.ts:70`

### Qatar (QA) — 34 items

#### Country pack: Qatar — field tax

- **VR-0020** — note: `[VERIFY]`
  - Context: A power of attorney executed abroad is legalised (attestation by the Ministry of External Affairs of India, then the Qatari Embassy, then the Qatar Ministry of Foreign Affairs) [VERIFY Apostille Convention status] and translated into Arabic.', }, tax: 'Qatar does not currently levy VAT [VERIFY].
  - Source: `src/lib/legal-studio/countries-w2a.ts:250`

#### Country pack: Qatar — field poaFormalities

- **VR-0019** — note: `[VERIFY Apostille Convention status]`
  - Context: A power of attorney executed abroad is legalised (attestation by the Ministry of External Affairs of India, then the Qatari Embassy, then the Qatar Ministry of Foreign Affairs) [VERIFY Apostille Convention status] and translated into Arabic.
  - Source: `src/lib/legal-studio/countries-w2a.ts:248`

#### Country pack: Qatar — field limitation

- **VR-0018** — note: `[VERIFY by claim type]`
  - Context: Civil Code (Law No. 22 of 2004): generally 15 years; shorter periods apply to commercial obligations under the Commercial Law (Law No. 27 of 2006) [VERIFY by claim type].
  - Source: `src/lib/legal-studio/countries-w2a.ts:244`

#### Country pack: Qatar — field preAction

- **VR-0017** — note: `[VERIFY]`
  - Context: There is no general mandatory pre-action step; a formal notice to the debtor is customary [VERIFY].
  - Source: `src/lib/legal-studio/countries-w2a.ts:243`

#### Country pack: Qatar — field antiBribery

- **VR-0016** — note: `[VERIFY article range]`
  - Context: … the Qatar Penal Code (Law No. 11 of 2004, articles 140 to 161) [VERIFY article range]
  - Source: `src/lib/legal-studio/countries-w2a.ts:240`

#### Country pack: Qatar — field probation

- **VR-0015** — note: `[VERIFY]`
  - Context: … maximum 6 months (Labour Law, art. 39); during probation, the employer gives at least 3 days’ notice [VERIFY]
  - Source: `src/lib/legal-studio/countries-w2a.ts:232`

#### Country pack: Qatar — field noticeMinimum

- **VR-0014** — note: `[VERIFY]`
  - Context: … 1 month for up to 2 years of service and 2 months for more than 2 years (Labour Law, art. 49, as amended in 2020) [VERIFY]
  - Source: `src/lib/legal-studio/countries-w2a.ts:231`

#### Country pack: Qatar — field breachClock

- **VR-0013** — note: `[VERIFY Law No. 13 of 2016, art. 14 and guidelines]`
  - Context: … notify the competent authority and affected individuals of a breach that may cause serious damage within 72 hours of becoming aware of it [VERIFY Law No. 13 of 2016, art. 14 and guidelines]
  - Source: `src/lib/legal-studio/countries-w2a.ts:224`

#### Country pack: Qatar — field regulator

- **VR-0012** — note: `[VERIFY]`
  - Context: … the National Cyber Security Agency of Qatar (National Data Privacy Office) [VERIFY]
  - Source: `src/lib/legal-studio/countries-w2a.ts:223`

#### Country pack: Qatar — field stamp

- **VR-0011** — note: `[VERIFY]`
  - Context: Documents requiring notarisation [VERIFY Law No. 16 of 2010 exclusions]'], }, stamp: 'No stamp duty on commercial contracts [VERIFY].
  - Source: `src/lib/legal-studio/countries-w2a.ts:219`

#### Country pack: Qatar — field wetInkFor

- **VR-0010** — note: `[VERIFY Law No. 16 of 2010 exclusions]`
  - Context: Personal status matters', 'Real-estate dispositions and registration', 'Negotiable instruments', 'Documents requiring notarisation [VERIFY Law No. 16 of 2010 exclusions]
  - Source: `src/lib/legal-studio/countries-w2a.ts:217`

#### CMP-10 — Competition Compliance Policy (category POL)

- **VR-0134** — note: `[VERIFY]`
  - Context: Qatar Law No. 19 of 2006 on the Protection of Competition and the Prevention of Monopolistic Practices [VERIFY]
  - Source: `src/lib/legal-studio/documents/w2/cmp-10-competition-compliance-policy.ts:29`

#### COM-03 — Master Subscription Agreement (SaaS MSA) (category COM)

- **VR-0049** — note: `[VERIFY]`
  - Context: The Customer shall account for any Korean value added tax due on the Services under the Value-Added Tax Act (including by proxy payment where it applies), and shall otherwise pay any VAT properly chargeable in addition to the Fees.', QA: 'Qatar does not currently levy value added tax [VERIFY].
  - Source: `src/lib/legal-studio/documents/com-03-msa.ts:22`

#### COM-06 — Data Processing Agreement (Processor / Service-Provider Terms) (category PRV)

- **VR-0057** — note: `[VERIFY the notification period]`
  - Context: … utions and the administrative, technical and financial measures required to protect it as described in Annex 2, and shall notify the Customer without delay of any breach of those measures, so that the Customer can notify the competent authority and the individuals concerned where the PDPPL requires [VERIFY the notification period].
  - Source: `src/lib/legal-studio/documents/com-06-dpa.ts:54`

#### COM-27 — Distribution Agreement (category COM)

- **VR-0218** — note: `[VERIFY current law]`
  - Context: Law No. 8 of 2002 regulating the business of commercial agents of the State of Qatar [VERIFY current law]
  - Source: `src/lib/legal-studio/documents/w3/com-27-distribution-agreement.ts:42`

#### EMP-02 — Employment Agreement [shared helper emp-w2-countries.ts: TERMINATION] (category EMP)

- **VR-0087** — note: `[VERIFY]`
  - Context: … t)}, either party may terminate the employment by giving the other ${t.nWp} written notice, and in any event not less than the notice required by article 49 of the Labour Law No. 14 of 2004, as amended (one (1) month for up to two (2) years of service and two (2) months for more than two (2) years) [VERIFY].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:268`
- **VR-0088** — note: `[VERIFY]`
  - Context: A party who terminates without the required notice shall pay the other compensation equal to the Employee's wage for the notice period or its unexpired part (article 50) [VERIFY].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:268`
- **VR-0089** — note: `[VERIFY]`
  - Context: The employment ends on the Fixed Term End Date unless renewed by agreement, and a party who terminates it earlier other than as the Labour Law permits is liable for the compensation the law provides [VERIFY].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:268`

#### EMP-02 — Employment Agreement [shared helper emp-w2-countries.ts: W2\_EMP\_LAW] (category EMP)

- **VR-0094** — note: `[VERIFY current procedure]`
  - Context: … spute arising out of or in connection with the employment shall first be submitted to the Ministry of Labour for amicable settlement and, failing settlement, to the Labour Dispute Settlement Committee established under Law No. 13 of 2017, whose decisions may be challenged before the competent court [VERIFY current procedure].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:353`

#### EMP-02 — Employment Agreement [shared helper emp-w2-countries.ts: W2\_FIXED\_TERM\_NOTE] (category EMP)

- **VR-0075** — note: `[VERIFY]`
  - Context: The term shall not exceed five (5) years and may be renewed by agreement (Labour Law No. 14 of 2004, article 40) [VERIFY].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:169`

#### EMP-02 — Employment Agreement [shared helper emp-w2-countries.ts: W2\_HOURS] (category EMP)

- **VR-0081** — note: `[VERIFY night premium]`
  - Context: Overtime shall not exceed two (2) hours a day and is paid at the basic wage plus at least twenty-five per cent (25%), and at a higher premium for work between 9.00 p.m. and 6.00 a.m. (article 74) [VERIFY night premium].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:218`

#### EMP-02 — Employment Agreement [shared helper emp-w2-countries.ts: W2\_PROBATION\_NOTE] (category EMP)

- **VR-0073** — note: `[VERIFY]`
  - Context: Termination during probation is subject to the notice that article requires, as amended by Law No. 18 of 2020 [VERIFY].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:156`

#### EMP-02 — Employment Agreement [shared helper emp-w2-countries.ts: W2\_REGISTRATION] (category EMP)

- **VR-0092** — note: `[VERIFY]`
  - Context: The parties shall sign the employment contract in Arabic in the form approved by the Ministry of Labour (with a translation where needed), which the Company shall have attested by the Ministry (Labour Law No. 14 of 2004, article 38) [VERIFY].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:314`

#### EMP-02 — Employment Agreement [shared helper emp-w2-countries.ts: W2\_SOCIAL] (category EMP)

- **VR-0079** — note: `[VERIFY]`
  - Context: If the Employee is a Qatari national, the Company shall register the Employee with, and contribute to, the General Retirement and Social Insurance Authority. The Company shall provide health insurance as required by Law No. 22 of 2021 regulating healthcare services [VERIFY].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:202`

#### EMP-02 — Employment Agreement [shared helper emp-w2-countries.ts: W2\_SUMMARY] (category EMP)

- **VR-0090** — note: `[VERIFY article numbers and the effect on the end-of-service gratuity]`
  - Context: The Company may dismiss the Employee without notice only in the cases set out in article 61 of the Labour Law No. 14 of 2004, after giving the Employee an opportunity to respond, and the Employee may leave without notice in the cases set out in article 51 of that Law [VERIFY article numbers and the effect on the end-of-service gratuity].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:286`

#### EMP-02 — Employment Agreement [shared helper emp-w2-countries.ts: w2Pay] (category EMP)

- **VR-0077** — note: `[VERIFY]`
  - Context: The wage is paid monthly by bank transfer through the Wage Protection System, no later than the seventh (7th) day after it falls due [VERIFY].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:186`

#### EMP-02; EMP-20 — Employment Agreement; Non-Compete / Non-Solicit Agreement [shared helper emp-w2-countries.ts: NONCOMPETE] (category EMP)

- **VR-0096** — note: `[VERIFY]`
  - Context: This covenant is limited in time, place and type of work to what is necessary to protect the Company's legitimate business interests (Labour Law No. 14 of 2004, article 44) [VERIFY].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:379`

#### EMP-02; EMP-26 — Employment Agreement; Leave Policy (Statutory & Company) [shared helper emp-w2-countries.ts: W2\_SICKNESS] (category EMP)

- **VR-0084** — note: `[VERIFY]`
  - Context: … vice, on production of a medical certificate issued by a physician approved by the Company, the Employee is entitled to sick leave of up to two (2) weeks on full pay, the next four (4) weeks on half pay, and a further period of up to six (6) weeks without pay (Labour Law No. 14 of 2004, article 82) [VERIFY].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:246`

#### EMP-07 — Proprietary Information and Invention Assignment Agreement [shared helper emp-w2-countries.ts: W2\_PIIA\_ASSIGN] (category EMP)

- **VR-0100** — note: `[VERIFY]`
  - Context: This clause applies without prejudice to the Company's rights under Qatari law in works and inventions made by the Employee in the course of employment (Law No. 7 of 2002 on the Protection of Copyright and Neighbouring Rights and Law No. 30 of 2006 on Patents) [VERIFY].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:496`

#### GOV-01 — Board Resolution (Authorising Signatory / Transaction) (category GOV)

- **VR-0102** — note: `[VERIFY]`
  - Context: … dia, legalised by the Embassy (or a Consulate) of the State of Qatar in India and attested by the Ministry of Foreign Affairs of the State of Qatar (the State of Qatar not being a party to the Hague Convention of 5 October 1961 Abolishing the Requirement of Legalisation for Foreign Public Documents [VERIFY]), and translated into Arabic by a certified translator for submission to any authority in
  - Source: `src/lib/legal-studio/documents/gov-01-board-resolution.ts:61`

#### GOV-04 — Power of Attorney (Corporate) (category GOV)

- **VR-0113** — note: `[VERIFY]`
  - Context: [source line] abroad = \`The State of Qatar is not a party to ${HAGUE} [VERIFY] . For use in the State of Qatar, this Power of Attorney shal
  - Source: `src/lib/legal-studio/documents/gov-04-power-of-attorney.ts:72`
- **VR-0114** — note: `[VERIFY with the receiving authority]`
  - Context: Some authorities require a power of attorney to be re-executed before, or authenticated by, the Ministry of Justice of the State of Qatar, and the Qatar Financial Centre may apply its own requirements [VERIFY with the receiving authority].
  - Source: `src/lib/legal-studio/documents/gov-04-power-of-attorney.ts:72`

#### LIT-02 — Legal Notice / Demand Letter (category LIT)

- **VR-0121** — note: `[VERIFY]`
  - Context: … interest or compensation for delay at the rate permitted by the law of the State of Qatar for commercial obligations [VERIFY]
  - Source: `src/lib/legal-studio/documents/lit-02-legal-notice.ts:116`
- **VR-0127** — note: `[VERIFY whether the forum requires service through a notary public or the court]`
  - Context: This notice is a formal notice (i'dhar) to the Noticee before Vouli IQ claims performance, compensation or rescission under the Civil Code (Law No. 22 of 2004) [VERIFY whether the forum requires service through a notary public or the court].
  - Source: `src/lib/legal-studio/documents/lit-02-legal-notice.ts:159`

### Saudi Arabia (SA) — 18 items

#### Country pack: Saudi Arabia — field tax

- **VR-0046** — note: `[VERIFY DTAA India–KSA relief]`
  - Context: Payments to non-residents are subject to withholding tax under the Income Tax Law (5% for technical services, 15% for royalties) [VERIFY DTAA India–KSA relief].
  - Source: `src/lib/legal-studio/countries.ts:296`

#### Country pack: Saudi Arabia — field litigation.preAction

- **VR-0045** — note: `[VERIFY]`
  - Context: Commercial Courts Law: for certain claims, a written notice to the defendant at least 15 days before filing [VERIFY].
  - Source: `src/lib/legal-studio/countries.ts:294`

#### Country pack: Saudi Arabia — field noticeMinimum

- **VR-0044** — note: `[VERIFY 2025 amendment]`
  - Context: … indefinite contracts: 60 days for termination by the employer and 30 days by the employee [VERIFY 2025 amendment]
  - Source: `src/lib/legal-studio/countries.ts:283`

#### COM-27 — Distribution Agreement (category COM)

- **VR-0217** — note: `[VERIFY current law and registration rules]`
  - Context: … the Commercial Agencies Law of the Kingdom of Saudi Arabia and its implementing regulations [VERIFY current law and registration rules]
  - Source: `src/lib/legal-studio/documents/w3/com-27-distribution-agreement.ts:41`

#### EMP-01 — Offer Letter (category EMP)

- **VR-0062** — note: `[VERIFY]`
  - Context: Where the law requires wages to be paid in Saudi riyals, the amount stated in {{currency}} will be paid in Saudi riyals at the conversion rate on the payment date [VERIFY].
  - Source: `src/lib/legal-studio/documents/emp-01-offer-letter.ts:36`

#### EMP-02 — Employment Agreement (category EMP)

- **VR-0064** — note: `[VERIFY]`
  - Context: Where the law requires wages to be paid in Saudi riyals, the amount stated in {{currency}} is paid in Saudi riyals at the conversion rate on the payment date [VERIFY].
  - Source: `src/lib/legal-studio/documents/emp-02-employment-agreement.ts:353`
- **VR-0065** — note: `[VERIFY notice periods under the 2025 Labor Law amendments]`
  - Context: … the Start Date'}, either party may terminate the employment for a valid reason by written notice stating the reason, of not less than ${countWords(Math.max(days, 60))} days if given by the Company and ${countWords(Math.max(days, 30))} days if given by the Employee [VERIFY notice periods under the 2025 Labor Law amendments].
  - Source: `src/lib/legal-studio/documents/emp-02-employment-agreement.ts:464`

#### EMP-26 — Leave Policy (Statutory & Company) (category EMP)

- **VR-0246** — note: `[VERIFY after the 2025 amendments]`
  - Context: (c) Family leave: maternity leave on full pay of the period the Labor Law provides, currently twelve (12) weeks [VERIFY after the 2025 amendments];
  - Source: `src/lib/legal-studio/documents/w3/emp-26-leave-policy.ts:90`

#### EMP-27 — Equal Opportunity, Anti-Harassment & Grievance Policy (Global) (category EMP)

- **VR-0248** — note: `[VERIFY citations of the current regulations]`
  - Context: Kingdom of Saudi Arabia, the Company complies with the Labor Law and its implementing regulations, including the prohibition of discrimination in wages between workers for work of equal value and the protections for women and persons with disabilities in employment, and with the anti-harassment law [VERIFY citations of the current regulations].
  - Source: `src/lib/legal-studio/documents/w3/emp-27-equal-opportunity-grievance-policy.ts:40`

#### GOV-04 — Power of Attorney (Corporate) (category GOV)

- **VR-0115** — note: `[VERIFY with the receiving authority]`
  - Context: An authority may require the powers to be re-issued as a local power of attorney through the Ministry of Justice (Najiz) [VERIFY with the receiving authority].
  - Source: `src/lib/legal-studio/documents/gov-04-power-of-attorney.ts:75`

#### LIT-02 — Legal Notice / Demand Letter (category LIT)

- **VR-0129** — note: `[VERIFY the minimum notice period and the claims to which it applies]` — jurisdiction inferred from the sentence
  - Context: This notice is written notice to the Noticee before Vouli IQ files a claim before the competent court in the Kingdom of Saudi Arabia, given in accordance with the Commercial Courts Law and its Implementing Regulations [VERIFY the minimum notice period and the claims to which it applies].
  - Source: `src/lib/legal-studio/documents/lit-02-legal-notice.ts:339`

#### PRV-15 — Legitimate Interests Assessment (LIA) (category PRV)

- **VR-0396** — note: `[VERIFY]`
  - Context: In Saudi Arabia, the Personal Data Protection Law as amended permits processing for the legitimate interest of the controller, except for sensitive data, subject to the conditions of its Implementing Regulations [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/prv-15-legitimate-interests-assessment.ts:67`

#### PRV-18 — DPO / Supervisory Authority Registration Filing (category PRV)

- **VR-0408** — note: `[VERIFY]`
  - Context: A controller within the Personal Data Protection Law registers on the national data governance platform of the Saudi Data & AI Authority where the Implementing Regulations require it, and appoints and records a personal data protection officer where they require one [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/prv-18-dpo-registration-filing.ts:110`
- **VR-0409** — note: `[VERIFY]`
  - Context: [source line] ters on the national data governance platform of the Saudi Data & AI Authority where the Implementing Regulations require it, and appoints and records a personal data protection officer where they require one [VERIFY].', channel: 'the national data governance platform of SDAIA [VERIFY] ',
  - Source: `src/lib/legal-studio/documents/w4/prv-18-dpo-registration-filing.ts:111`
- **VR-0410** — note: `[VERIFY]`
  - Context: … the national data governance platform of SDAIA [VERIFY]', due: 'before processing begins, and on any change [VERIFY]
  - Source: `src/lib/legal-studio/documents/w4/prv-18-dpo-registration-filing.ts:112`
- **VR-0411** — note: `[VERIFY]`
  - Context: … before processing begins, and on any change [VERIFY]', fee: 'No fee is known to be payable [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/prv-18-dpo-registration-filing.ts:113`

#### PRV-26 — Data Localisation Register (category PRV)

- **VR-0424** — note: `[VERIFY]` — jurisdiction inferred from the sentence
  - Context: Saudi Arabia – the Personal Data Protection Law and its Transfer Regulations restrict transfers outside the Kingdom, and the cybersecurity controls of the National Cybersecurity Authority restrict the hosting of government and certain sensitive data outside it [VERIFY]
  - Source: `src/lib/legal-studio/documents/w4/prv-26-data-localisation-register.ts:38`

#### REG-12 — Public-Sector Compliance Pack (FedRAMP / G-Cloud / MeitY / NCA) (category REG)

- **VR-0442** — note: `[VERIFY the classification level of the buyer\'s data]` — jurisdiction inferred from the sentence
  - Context: Data of government entities is hosted and processed within the Kingdom of Saudi Arabia, as the Cloud Cybersecurity Controls require for the data classification concerned, and personal data transfers outside the Kingdom meet the Personal Data Protection Law and its transfer regulations [VERIFY the classification level of the buyer's data].
  - Source: `src/lib/legal-studio/documents/w4/reg-12-public-sector-compliance-pack.ts:56`

### Singapore (SG) — 9 items

#### Country pack: Singapore — field law

- **VR-0048** — note: `[VERIFY commencement]`
  - Context: … the Employment Act 1968, the Retirement and Re-employment Act and the Workplace Fairness Act 2025 [VERIFY commencement]
  - Source: `src/lib/legal-studio/countries.ts:309`

#### Country pack: Singapore — field esign.note.wetInkFor

- **VR-0047** — note: `[VERIFY current ETA First Schedule]`
  - Context: Electronic signatures are valid under the Electronic Transactions Act 2010.', wetInkFor: ['Wills', 'Negotiable instruments', 'Declarations of trust', 'Powers of attorney [VERIFY current ETA First Schedule]
  - Source: `src/lib/legal-studio/countries.ts:304`

#### EMP-26 — Leave Policy (Statutory & Company) (category EMP)

- **VR-0247** — note: `[VERIFY current parental leave lengths]`
  - Context: … maternity leave for an eligible mother, and paternity, shared parental, adoption and childcare leave under the Child Development Co-Savings Act 2001, of the length the law provides for the child's date of birth [VERIFY current parental leave lengths];
  - Source: `src/lib/legal-studio/documents/w3/emp-26-leave-policy.ts:94`

#### EMP-27 — Equal Opportunity, Anti-Harassment & Grievance Policy (Global) (category EMP)

- **VR-0249** — note: `[VERIFY commencement date]`
  - Context: In Singapore, the Company follows the Tripartite Guidelines on Fair Employment Practices, which protect age, nationality, sex, marital status, pregnancy, caregiving responsibilities, race, religion, language and disability, and complies with the Workplace Fairness Act 2025 when it comes into force [VERIFY commencement date].
  - Source: `src/lib/legal-studio/documents/w3/emp-27-equal-opportunity-grievance-policy.ts:41`

#### LIT-08 — Common Interest / Joint Defence Agreement (category LIT)

- **VR-0168** — note: `[VERIFY its application to the Matter]`
  - Context: In Singapore, common-interest privilege is recognised at common law, following the English approach [VERIFY its application to the Matter].
  - Source: `src/lib/legal-studio/documents/w2/lit-08-common-interest-agreement.ts:32`

#### LIT-13 — Privilege Protocol (category LIT)

- **VR-0276** — note: `[VERIFY]`
  - Context: Legal advice privilege and litigation privilege apply under the Evidence Act 1893 and the common law, and section 128A of that Act extends legal advice privilege to communications with in-house legal counsel acting in that capacity [VERIFY].
  - Source: `src/lib/legal-studio/documents/w3/lit-13-privilege-protocol.ts:32`

#### PRV-07 — DPO Appointment Letter & Charter (category PRV)

- **VR-0177** — note: `[VERIFY]`
  - Context: Vouli IQ shall make the DPO's business contact information available to the public (section 11(5) of the Personal Data Protection Act 2012) and register it with the Accounting and Corporate Regulatory Authority through BizFile+ where required [VERIFY].
  - Source: `src/lib/legal-studio/documents/w2/prv-07-dpo-appointment.ts:45`

#### PRV-12 — Global Privacy Policy (Internal) (category PRV)

- **VR-0289** — note: `[VERIFY]`
  - Context: Singapore: the Company responds to an access or correction request as soon as reasonably possible and, if it cannot do so within thirty (30) days, tells the person within that period when it will respond [VERIFY].
  - Source: `src/lib/legal-studio/documents/w3/prv-12-global-privacy-policy.ts:50`

#### PRV-18 — DPO / Supervisory Authority Registration Filing (category PRV)

- **VR-0404** — note: `[VERIFY]`
  - Context: … of at least one individual responsible for compliance must be made available to the public (section 11(5) of the Personal Data Protection Act 2012); the DPO's contact details are also registered with the Accounting and Corporate Regulatory Authority where Vouli IQ has a Singapore-registered entity [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/prv-18-dpo-registration-filing.ts:98`

### South Africa (ZA) — 6 items

#### Country pack: South Africa — field antiBribery

- **VR-0029** — note: `[VERIFY commencement]`
  - Context: … the Prevention and Combating of Corrupt Activities Act 12 of 2004 (PRECCA), including the s. 34A failure-to-prevent offence inserted by the Judicial Matters Amendment Act 15 of 2023 [VERIFY commencement]
  - Source: `src/lib/legal-studio/countries-w2b.ts:142`

#### Country pack: South Africa — field leave

- **VR-0028** — note: `[VERIFY parental leave after the 2025 Constitutional Court ruling]`
  - Context: … 21 consecutive days’ annual leave per cycle (15 working days on a 5-day week), 30 days’ sick leave in a 3-year cycle, 4 months’ maternity leave and family responsibility leave (BCEA ss. 20 to 27) [VERIFY parental leave after the 2025 Constitutional Court ruling]
  - Source: `src/lib/legal-studio/countries-w2b.ts:137`

#### EMP-02 — Employment Agreement [shared helper emp-w2-countries.ts: W2\_PROBATION\_NOTE] (category EMP)

- **VR-0074** — note: `[VERIFY current Code]`
  - Context: The probation period is of reasonable duration for the nature of the job and is subject to the Code of Good Practice: Dismissal [VERIFY current Code].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:160`

#### GOV-04 — Power of Attorney (Corporate) (category GOV)

- **VR-0111** — note: `[VERIFY with the receiving authority]`
  - Context: … to be used in a transaction concerning immovable property, or before the Registrar of Deeds or a court in South Africa, it shall comply with the requirements of that office or court for documents executed outside South Africa, including any authentication under rule 63 of the Uniform Rules of Court [VERIFY with the receiving authority].
  - Source: `src/lib/legal-studio/documents/gov-04-power-of-attorney.ts:60`

#### LIT-02 — Legal Notice / Demand Letter (category LIT)

- **VR-0125** — note: `[VERIFY that it is given within six (6) months of the debt becoming due]`
  - Context: This letter is also notice of intended legal proceedings under section 3 of the Institution of Legal Proceedings against Certain Organs of State Act 40 of 2002 [VERIFY that it is given within six (6) months of the debt becoming due].
  - Source: `src/lib/legal-studio/documents/lit-02-legal-notice.ts:153`

#### PRV-18 — DPO / Supervisory Authority Registration Filing (category PRV)

- **VR-0400** — note: `[VERIFY]`
  - Context: … before the Information Officer or Deputy Information Officer takes up duties, and on any change [VERIFY]
  - Source: `src/lib/legal-studio/documents/w4/prv-18-dpo-registration-filing.ts:64`

### South Korea (KR) — 10 items

#### Country pack: South Korea — field stamp

- **VR-0009** — note: `[VERIFY scope for the document type]`
  - Context: Stamp tax (Stamp Tax Act) applies to certain documents, such as real-estate transfer documents and certain financial instruments, including electronic documents [VERIFY scope for the document type].
  - Source: `src/lib/legal-studio/countries-w2a.ts:171`

#### AI-02 — AI System Inventory (category AI)

- **VR-0317** — note: `[VERIFY implementing decree]`
  - Context: In South Korea, the Framework Act on the Development of Artificial Intelligence and Establishment of Trust applies from 22 January 2026, including duties for high-impact and generative AI [VERIFY implementing decree].
  - Source: `src/lib/legal-studio/documents/w4/ai-02-ai-system-inventory.ts:153`

#### CMP-02 — Anti-Bribery & Anti-Corruption Policy (category POL)

- **VR-0131** — note: `[VERIFY the current limits]`
  - Context: In South Korea, the Improper Solicitation and Graft Act sets statutory value limits for meals, gifts and other benefits given to public officials, teachers and journalists, which apply in place of the thresholds in this Policy where they are lower [VERIFY the current limits].
  - Source: `src/lib/legal-studio/documents/w2/cmp-02-abac-policy.ts:36`

#### CMP-11 — Gifts, Hospitality & Entertainment Procedure & Register (category CMP)

- **VR-0203** — note: `[VERIFY the current limits]`
  - Context: In South Korea, the Improper Solicitation and Graft Act sets statutory limits on meals, gifts and congratulatory or condolence payments to public officials, teachers and journalists, which apply in place of the thresholds in this Procedure where they are lower [VERIFY the current limits].
  - Source: `src/lib/legal-studio/documents/w3/cmp-11-gifts-hospitality-procedure.ts:34`

#### COM-06 — Data Processing Agreement (Processor / Service-Provider Terms) (category PRV)

- **VR-0054** — note: `[VERIFY]`
  - Context: The Customer shall disclose the entrustment, including that the Personal Data is processed by Vouli IQ in India, in its privacy policy or otherwise as article 26(2) and article 28-8 of the PIPA require for the overseas entrustment of processing [VERIFY], and Vouli IQ shall notify the Customer without delay of any leak of Personal Data so tha
  - Source: `src/lib/legal-studio/documents/com-06-dpa.ts:35`

#### COM-15 — Customer AI Acceptable Use Policy (category AI)

- **VR-0140** — note: `[VERIFY effective date and subordinate decrees]`
  - Context: In the Republic of Korea, you are responsible for complying with the Framework Act on the Development of Artificial Intelligence and Establishment of Trust as it applies to high-impact AI and generative AI [VERIFY effective date and subordinate decrees], and with the Personal Information Protection Act on automated decisions.
  - Source: `src/lib/legal-studio/documents/w2/com-15-ai-acceptable-use-policy.ts:28`

#### COM-28 — Commercial Agency Agreement (category COM)

- **VR-0221** — note: `[VERIFY]`
  - Context: [source line] BR: 'Law No. 4,886 of 1965 on commercial representatives, including its termination indemnity and the registration of the Agent with the regional council of commercial representatives [VERIFY]', KR: 'article 92-2 of the Korean Commercial Act (agent's claim for compensation) [VERIFY] ',
  - Source: `src/lib/legal-studio/documents/w3/com-28-commercial-agency-agreement.ts:81`

#### GOV-04 — Power of Attorney (Corporate) (category GOV)

- **VR-0105** — note: `[VERIFY with the receiving authority]`
  - Context: A Korean translation, with a translator's certificate or notarised, shall accompany it where a court, registry or other authority in the Republic of Korea so requires [VERIFY with the receiving authority].
  - Source: `src/lib/legal-studio/documents/gov-04-power-of-attorney.ts:52`

#### IP-13 — Invention Disclosure & Inventor Remuneration Form (category IP)

- **VR-0261** — note: `[VERIFY the notification periods and article numbers]`
  - Context: … n employee invention in writing without delay, the Company must notify the Inventor within the statutory period whether it will succeed to the rights in it, and an employee whose rights the Company succeeds to is entitled to reasonable compensation determined under the Company's compensation rules [VERIFY the notification periods and article numbers].
  - Source: `src/lib/legal-studio/documents/w3/ip-13-invention-disclosure-form.ts:64`

#### PRV-12 — Global Privacy Policy (Internal) (category PRV)

- **VR-0290** — note: `[VERIFY]`
  - Context: South Korea: the Company responds to an access request within ten (10) days, or tells the person within that period of the reason for any delay [VERIFY].
  - Source: `src/lib/legal-studio/documents/w3/prv-12-global-privacy-policy.ts:53`

### Switzerland (CH) — 5 items

#### EMP-02 — Employment Agreement [shared helper emp-w2-countries.ts: W2\_PROTECTED] (category EMP)

- **VR-0093** — note: `[VERIFY current Swiss whistleblowing rules]`
  - Context: … des a report to a competent authority that is justified in the circumstances, in particular after the Company has failed to deal with an internal report, consistently with the Employee's duty of loyalty under article 321a of the Swiss Code of Obligations as interpreted by the Federal Supreme Court [VERIFY current Swiss whistleblowing rules].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:341`

#### EMP-02; EMP-26 — Employment Agreement; Leave Policy (Statutory & Company) [shared helper emp-w2-countries.ts: W2\_SICKNESS] (category EMP)

- **VR-0085** — note: `[VERIFY insurance terms]`
  - Context: … provide daily sickness benefit insurance paying at least eighty per cent (80%) of salary for up to seven hundred and twenty (720) days within nine hundred (900) days, at least half of the premium being paid by the Company, which the parties agree in writing is at least equivalent (article 324a(4)) [VERIFY insurance terms].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:249`

#### GOV-04 — Power of Attorney (Corporate) (category GOV)

- **VR-0110** — note: `[VERIFY with the Swiss notary]`
  - Context: … the formation of a company or a transaction concerning real estate), this Power of Attorney shall be in the form the Swiss notary or commercial register requires, which may include certification of the signatures, and a translation into the official language of the canton concerned may be required [VERIFY with the Swiss notary].
  - Source: `src/lib/legal-studio/documents/gov-04-power-of-attorney.ts:57`

#### INC-08 — Infrastructure Regulatory Map & NIS2 / CER Applicability Memo (category INC)

- **VR-0386** — note: `[VERIFY scope and whether Vouli IQ is an operator]`
  - Context: Under the Information Security Act, operators of critical infrastructure must report cyber-attacks to the National Cyber Security Centre within 24 hours of discovery [VERIFY scope and whether Vouli IQ is an operator].
  - Source: `src/lib/legal-studio/documents/w4/inc-08-nis2-cer-applicability-memo.ts:220`

#### LIT-13 — Privilege Protocol (category LIT)

- **VR-0275** — note: `[VERIFY the conditions and their scope]`
  - Context: Communications with an attorney admitted to practise are protected by professional secrecy; protection for in-house counsel in civil proceedings depends on the conditions introduced by the revised Civil Procedure Code [VERIFY the conditions and their scope], and does not extend to criminal or administrative investigations.
  - Source: `src/lib/legal-studio/documents/w3/lit-13-privilege-protocol.ts:31`

### Türkiye (TR) — 7 items

#### Country pack: Türkiye — field limitation

- **VR-0031** — note: `[VERIFY by claim type]`
  - Context: Turkish Code of Obligations art. 146: 10 years generally; 5 years for periodic payments, rent and certain other claims listed in art. 147 [VERIFY by claim type].
  - Source: `src/lib/legal-studio/countries-w2b.ts:192`

#### Country pack: Türkiye — field stamp

- **VR-0030** — note: `[VERIFY current rate and cap]`
  - Context: Stamp tax applies under Stamp Tax Law No. 488 to signed contracts stating a monetary amount, at 0.948% of the highest amount stated, subject to an annual per-document cap [VERIFY current rate and cap].
  - Source: `src/lib/legal-studio/countries-w2b.ts:167`

#### COM-28 — Commercial Agency Agreement (category COM)

- **VR-0219** — note: `[VERIFY]`
  - Context: [source line] const OTHER\_AGENCY: Record\<string, string\> = { TR: 'article 122 of the Turkish Commercial Code (portfolio compensation) [VERIFY] ',
  - Source: `src/lib/legal-studio/documents/w3/com-28-commercial-agency-agreement.ts:79`

#### EMP-02 — Employment Agreement [shared helper emp-w2-countries.ts: W2\_SOCIAL] (category EMP)

- **VR-0080** — note: `[VERIFY]`
  - Context: Where the law requires it, the Employee is enrolled in the automatic private pension system (Law No. 4632) and may opt out within the period allowed [VERIFY].
  - Source: `src/lib/legal-studio/documents/emp-w2-countries.ts:207`

#### GOV-04 — Power of Attorney (Corporate) (category GOV)

- **VR-0109** — note: `[VERIFY with the receiving authority]`
  - Context: Many authorities in Türkiye, including land registries and trade registries, accept only a power of attorney issued or approved by a Turkish notary public, and a special power is required for the acts listed in article 504(3) of the Turkish Code of Obligations [VERIFY with the receiving authority].
  - Source: `src/lib/legal-studio/documents/gov-04-power-of-attorney.ts:56`

#### LIT-02 — Legal Notice / Demand Letter (category LIT)

- **VR-0124** — note: `[VERIFY]`
  - Context: … period stated, Vouli IQ will apply to the mediation bureau of the competent court and calls upon the Noticee to attend the mediation meetings in good faith; a party that fails to attend the first meeting without a valid excuse may be ordered to bear the costs of the proceedings even if it succeeds [VERIFY].
  - Source: `src/lib/legal-studio/documents/lit-02-legal-notice.ts:141`

#### PRV-18 — DPO / Supervisory Authority Registration Filing (category PRV)

- **VR-0401** — note: `[VERIFY]`
  - Context: … before processing begins, and within the period set by the Authority for any change of particulars [VERIFY]
  - Source: `src/lib/legal-studio/documents/w4/prv-18-dpo-registration-filing.ts:70`

### United Arab Emirates (AE) — 11 items

#### Country pack: United Arab Emirates — field litigation.preAction.limitation

- **VR-0043** — note: `[VERIFY by claim type]`
  - Context: Commercial claims: generally 10 years onshore (Commercial Transactions Law), 6 years in the DIFC (DIFC Law of Obligations) [VERIFY by claim type].
  - Source: `src/lib/legal-studio/countries.ts:266`

#### Country pack: United Arab Emirates — field privacy.law.regulator.breachClock

- **VR-0042** — note: `[VERIFY executive regulations]`
  - Context: … the UAE Data Office (onshore) / the DIFC Commissioner of Data Protection', breachClock: 'notify the regulator without delay under onshore rules [VERIFY executive regulations];
  - Source: `src/lib/legal-studio/countries.ts:251`

#### EMP-01 — Offer Letter (category EMP)

- **VR-0061** — note: `[VERIFY]`
  - Context: Where the law requires wages to be paid in UAE dirhams, the amount stated in {{currency}} will be paid in UAE dirhams at the conversion rate on the payment date [VERIFY].
  - Source: `src/lib/legal-studio/documents/emp-01-offer-letter.ts:35`

#### EMP-02 — Employment Agreement (category EMP)

- **VR-0063** — note: `[VERIFY]`
  - Context: Where the law requires wages to be paid in UAE dirhams, the amount stated in {{currency}} is paid in UAE dirhams at the conversion rate on the payment date [VERIFY].
  - Source: `src/lib/legal-studio/documents/emp-02-employment-agreement.ts:352`

#### EMP-18 — Appointment / Promotion / Increment Letter (category EMP)

- **VR-0236** — note: `[VERIFY the current procedure]`
  - Context: The Company will update your employment contract registered with the Ministry of Human Resources and Emiratisation to reflect this change where the law requires it [VERIFY the current procedure].
  - Source: `src/lib/legal-studio/documents/w3/emp-18-appointment-promotion-letter.ts:73`

#### GOV-04 — Power of Attorney (Corporate) (category GOV)

- **VR-0112** — note: `[VERIFY with the receiving authority]`
  - Context: Some authorities require a power of attorney to be re-executed before, or registered with, a notary public in the United Arab Emirates, and free-zone authorities may apply their own requirements [VERIFY with the receiving authority].
  - Source: `src/lib/legal-studio/documents/gov-04-power-of-attorney.ts:70`

#### LIT-02 — Legal Notice / Demand Letter (category LIT)

- **VR-0120** — note: `[VERIFY]`
  - Context: … interest or compensation for delay at the rate permitted by the law of the United Arab Emirates [VERIFY]
  - Source: `src/lib/legal-studio/documents/lit-02-legal-notice.ts:113`
- **VR-0128** — note: `[VERIFY whether the forum requires notarial service]` — jurisdiction inferred from the sentence
  - Context: Vouli IQ reserves the right to serve this notice, or a notice in the same terms, through a notary public in the United Arab Emirates, and to submit an Arabic translation of it to the competent court or authority [VERIFY whether the forum requires notarial service].
  - Source: `src/lib/legal-studio/documents/lit-02-legal-notice.ts:337`

#### PRV-18 — DPO / Supervisory Authority Registration Filing (category PRV)

- **VR-0405** — note: `[VERIFY]`
  - Context: For onshore processing, registration under Federal Decree-Law No. 45 of 2021 depends on its executive regulations [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/prv-18-dpo-registration-filing.ts:104`
- **VR-0406** — note: `[VERIFY]`
  - Context: [source line] channel: 'the DIFC client portal (DIFC entities)', due: 'on commencement of processing and on each annual renewal [VERIFY] ',
  - Source: `src/lib/legal-studio/documents/w4/prv-18-dpo-registration-filing.ts:106`
- **VR-0407** — note: `[VERIFY amount]`
  - Context: [source line] due: 'on commencement of processing and on each annual renewal [VERIFY]', fee: 'The annual notification fee set by the DIFC is payable by DIFC entities [VERIFY amount] .',
  - Source: `src/lib/legal-studio/documents/w4/prv-18-dpo-registration-filing.ts:107`

### United Kingdom (GB) — 17 items

#### Country pack: United Kingdom — field law

- **VR-0038** — note: `[VERIFY phased commencement]`
  - Context: … the Employment Rights Act 1996, the Working Time Regulations 1998, the Equality Act 2010 and the National Minimum Wage Act 1998, as amended by the Employment Rights Act 2025 [VERIFY phased commencement]
  - Source: `src/lib/legal-studio/countries.ts:113`

#### ACC-01 — Accessibility Policy (category ACC)

- **VR-0196** — note: `[VERIFY current version referenced by the Government Digital Service]`
  - Context: … 2010 requires service providers and employers to make reasonable adjustments for disabled people and prohibits disability discrimination, and the Public Sector Bodies (Websites and Mobile Applications) (No. 2) Accessibility Regulations 2018 require public-sector customers to meet WCAG 2.2 Level AA [VERIFY current version referenced by the Government Digital Service].
  - Source: `src/lib/legal-studio/documents/w3/acc-01-accessibility-policy.ts:202`

#### CNS-03 — Subscription & Auto-renewal Compliance Checklist (category CNS)

- **VR-0334** — note: `[VERIFY commencement date]`
  - Context: The Consumer Contracts (Information, Cancellation and Additional Charges) Regulations 2013 require pre-contract information, and the subscription contract regime in Part 4, Chapter 2 of the Digital Markets, Competition and Consumers Act 2024 adds key-information requirements once in force [VERIFY commencement date].
  - Source: `src/lib/legal-studio/documents/w4/cns-03-subscription-auto-renewal-checklist.ts:35`
- **VR-0337** — note: `[VERIFY commencement date]`
  - Context: The subscription contract regime requires reminder notices before the end of a free or discounted period and before each renewal, once in force [VERIFY commencement date].
  - Source: `src/lib/legal-studio/documents/w4/cns-03-subscription-auto-renewal-checklist.ts:47`
- **VR-0338** — note: `[VERIFY commencement date]`
  - Context: The subscription contract regime requires that a consumer can end the contract in a single, straightforward communication, once in force [VERIFY commencement date].
  - Source: `src/lib/legal-studio/documents/w4/cns-03-subscription-auto-renewal-checklist.ts:53`

#### COM-14 — Online Terms of Service (click-wrap, self-serve) (category CNS)

- **VR-0138** — note: `[VERIFY commencement]`
  - Context: In the United Kingdom, they also reflect the Consumer Contracts (Information, Cancellation and Additional Charges) Regulations 2013 and, once in force, the subscription-contract rules in Part 4, Chapter 2 of the Digital Markets, Competition and Consumers Act 2024 [VERIFY commencement].
  - Source: `src/lib/legal-studio/documents/w2/com-14-online-terms-of-service.ts:33`

#### COM-23 — Renewal / Non-renewal / Price-change Notice (category COM)

- **VR-0208** — note: `[VERIFY whether those rules are in force on the date of this notice]`
  - Context: Your statutory rights are not affected, including any right to a renewal reminder and to cancel under the subscription-contract rules of the Digital Markets, Competition and Consumers Act 2024 once they are in force [VERIFY whether those rules are in force on the date of this notice].
  - Source: `src/lib/legal-studio/documents/w3/com-23-renewal-price-change-notice.ts:72`

#### COR-06 — Employee Stock Option Plan (ESOP) (category COR)

- **VR-0230** — note: `[VERIFY the exemption relied on]`
  - Context: Grants shall be made in reliance on the exemptions for employee share schemes under the Financial Services and Markets Act 2000 and the UK rules on public offers of securities [VERIFY the exemption relied on].
  - Source: `src/lib/legal-studio/documents/w3/cor-06-esop.ts:115`

#### COR-14 — Risk Factor Backup File (category COR)

- **VR-0344** — note: `[VERIFY provision under the 2024 public offers regime]`
  - Context: In the United Kingdom, persons responsible for a prospectus or listing particulars are liable for loss caused by untrue or misleading statements or omissions under the Financial Services and Markets Act 2000 and the rules made under it [VERIFY provision under the 2024 public offers regime].
  - Source: `src/lib/legal-studio/documents/w4/cor-14-risk-factor-backup-file.ts:26`

#### COR-15 — Equity Issuance Log (category COR)

- **VR-0345** — note: `[VERIFY exemption relied on for each issue]`
  - Context: … public without an approved prospectus unless an exemption applies, and any invitation or inducement to invest is a financial promotion that must be made or approved by an authorised person or fall within an exemption under the Financial Services and Markets Act 2000 (Financial Promotion) Order 2005 [VERIFY exemption relied on for each issue].
  - Source: `src/lib/legal-studio/documents/w4/cor-15-equity-issuance-log.ts:23`

#### EMP-19 — Secondment / Assignment Letter (Cross-border) (category EMP)

- **VR-0238** — note: `[VERIFY its entry into force and coverage]`
  - Context: (a double contributions convention has been agreed between India and the United Kingdom, and applies once it is in force [VERIFY its entry into force and coverage])
  - Source: `src/lib/legal-studio/documents/w3/emp-19-secondment-agreement.ts:127`

#### INC-06 — Ransomware Response Protocol (category INC)

- **VR-0377** — note: `[VERIFY status]`
  - Context: … s available to a designated person is a criminal offence under the sanctions regulations made under the Sanctions and Anti-Money Laundering Act 2018, enforced by the Office of Financial Sanctions Implementation; proposals to require notice to the government before any ransomware payment are tracked [VERIFY status].
  - Source: `src/lib/legal-studio/documents/w4/inc-06-ransomware-protocol.ts:18`

#### INC-08 — Infrastructure Regulatory Map & NIS2 / CER Applicability Memo (category INC)

- **VR-0384** — note: `[VERIFY its status]`
  - Context: … micro businesses: a provider must register with the Information Commissioner's Office, nominate a representative in the United Kingdom if it has no establishment there, and report incidents with a substantial impact. Legislation to extend the regime to managed service providers has been introduced [VERIFY its status].
  - Source: `src/lib/legal-studio/documents/w4/inc-08-nis2-cer-applicability-memo.ts:218`

#### IP-17 — Patent / Technology Licence Agreement (category IP)

- **VR-0272** — note: `[VERIFY the instrument in force after 30 April 2026]`
  - Context: Where Chapter I of the Competition Act 1998 applies, the parties intend this Agreement to benefit from the United Kingdom block exemption for technology transfer agreements in force from time to time [VERIFY the instrument in force after 30 April 2026].
  - Source: `src/lib/legal-studio/documents/w3/ip-17-patent-technology-licence.ts:131`

#### PRV-15 — Legitimate Interests Assessment (LIA) (category PRV)

- **VR-0395** — note: `[VERIFY commencement]`
  - Context: In the United Kingdom, legitimate interests are a lawful basis under article 6(1)(f) of the UK GDPR, which requires this three-part test; the Data (Use and Access) Act 2025 adds "recognised legitimate interests" listed in the UK GDPR that need no balancing test [VERIFY commencement].
  - Source: `src/lib/legal-studio/documents/w4/prv-15-legitimate-interests-assessment.ts:61`

#### PRV-18 — DPO / Supervisory Authority Registration Filing (category PRV)

- **VR-0399** — note: `[VERIFY]`
  - Context: Where Vouli IQ is not established in the United Kingdom, whether the fee is payable by Vouli IQ or by its UK establishment is confirmed before filing [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/prv-18-dpo-registration-filing.ts:56`

#### TRD-05 — Voluntary Self-Disclosure (OFAC / BIS / OTSI) (category TRD)

- **VR-0469** — note: `[VERIFY current channel]` — jurisdiction inferred from the sentence
  - Context: This disclosure is made to OTSI, which enforces trade sanctions under regulations made under the Sanctions and Anti-Money Laundering Act 2018 and the civil-enforcement regulations of 2024 [VERIFY citation], through its published reporting route on GOV.UK [VERIFY current channel].
  - Source: `src/lib/legal-studio/documents/w4/trd-05-voluntary-self-disclosure.ts:28`

### United States (US) — 19 items

#### AI-01 — AI Governance Policy (category AI)

- **VR-0199** — note: `[VERIFY effective dates of state AI laws]`
  - Context: … law applies to AI-assisted employment and credit decisions, New York City Local Law 144 of 2021 requires bias audits and notices for automated employment decision tools, and state laws such as the Colorado Artificial Intelligence Act impose duties on developers and deployers of high-risk AI systems [VERIFY effective dates of state AI laws].
  - Source: `src/lib/legal-studio/documents/w3/ai-01-ai-governance-policy.ts:23`

#### CMP-15 — Merger Control Filing Analysis (CCI / HSR / EUMR / CMA) (category CMP)

- **VR-0322** — note: `[VERIFY current figures]`
  - Context: … ovements Act of 1976 requires both parties to notify the Federal Trade Commission and the Department of Justice, and to observe a thirty (30) day waiting period, where the acquisition exceeds the size-of-transaction threshold (with a size-of-person test below the higher tier), as adjusted each year [VERIFY current figures].
  - Source: `src/lib/legal-studio/documents/w4/cmp-15-merger-control-analysis.ts:91`

#### CMP-26 — Investigation Report (Forensic / Internal) (category CMP)

- **VR-0332** — note: `[VERIFY current version of the policy]`
  - Context: The Department of Justice's Corporate Enforcement and Voluntary Self-Disclosure Policy rewards prompt voluntary self-disclosure, full cooperation and timely remediation [VERIFY current version of the policy].
  - Source: `src/lib/legal-studio/documents/w4/cmp-26-investigation-report.ts:40`

#### CNS-03 — Subscription & Auto-renewal Compliance Checklist (category CNS)

- **VR-0335** — note: `[VERIFY 2025 amendments]`
  - Context: California requires affirmative consent to the automatic-renewal terms and an acknowledgement that includes them and explains how to cancel [VERIFY 2025 amendments].
  - Source: `src/lib/legal-studio/documents/w4/cns-03-subscription-auto-renewal-checklist.ts:41`
- **VR-0336** — note: `[VERIFY state-by-state periods]`
  - Context: Several state laws require a notice before renewal, or before a free trial converts to a paid subscription, of a stated number of days; the rule of each state in which consumers are offered the subscription is applied [VERIFY state-by-state periods].
  - Source: `src/lib/legal-studio/documents/w4/cns-03-subscription-auto-renewal-checklist.ts:46`

#### COM-07 — AI Terms / AI Addendum (category AI)

- **VR-0060** — note: `[VERIFY effective date as amended]` — jurisdiction inferred from the sentence
  - Context: … with consequential decisions about individuals or in employment decisions, it may be a "deployer" or "employer" subject to state and local laws regulating artificial intelligence and automated decision-making, including the Colorado Artificial Intelligence Act (Colo. Rev. Stat. § 6-1-1701 et seq.) [VERIFY effective date as amended], New York City Local Law 144 of 2021 on automated employment decision tools, the amendmen
  - Source: `src/lib/legal-studio/documents/com-07-ai-addendum.ts:202`

#### COM-15 — Customer AI Acceptable Use Policy (category AI)

- **VR-0139** — note: `[VERIFY effective date]`
  - Context: … , including state and local laws on automated employment decision tools (such as New York City Local Law 144 of 2021, which requires a bias audit and candidate notices), the Illinois Human Rights Act as it applies to AI in employment decisions, the Colorado Artificial Intelligence Act when in force [VERIFY effective date], the Equal Credit Opportunity Act and the Fair Credit Reporting Act, and state biometric
  - Source: `src/lib/legal-studio/documents/w2/com-15-ai-acceptable-use-policy.ts:26`

#### COM-23 — Renewal / Non-renewal / Price-change Notice (category COM)

- **VR-0207** — note: `[VERIFY the advance-notice and cancellation rules of the customer\'s state]`
  - Context: … t any time, including online through the same medium you used to subscribe where the automatic renewal law of your state (including California's, in sections 17600 to 17606 of the Business and Professions Code) requires it. This notice is given in addition to any renewal reminder that law requires [VERIFY the advance-notice and cancellation rules of the customer's state].
  - Source: `src/lib/legal-studio/documents/w3/com-23-renewal-price-change-notice.ts:71`

#### EMP-04 — Independent Contractor Agreement (category EMP)

- **VR-0067** — note: `[VERIFY classification under the state ABC test before signature]`
  - Context: … business exemption in section 2776 applies), under which the Contractor must be free from the Company's control and direction, perform work outside the usual course of the Company's business, and be customarily engaged in an independently established trade, occupation or business of the same nature [VERIFY classification under the state ABC test before signature].
  - Source: `src/lib/legal-studio/documents/emp-04-contractor-agreement.ts:26`

#### EMP-14 — Contractor Classification Assessment (incl. UK IR35 SDS) (category EMP)

- **VR-0347** — note: `[VERIFY current Department of Labor rule]`
  - Context: Federal tax status follows the IRS common-law test (behavioural control, financial control and the relationship of the parties); wage-and-hour status under the Fair Labor Standards Act follows the economic-reality test [VERIFY current Department of Labor rule].
  - Source: `src/lib/legal-studio/documents/w4/emp-14-contractor-classification-assessment.ts:39`

#### EMP-20 — Non-Compete / Non-Solicit Agreement (category EMP)

- **VR-0240** — note: `[VERIFY the current requirements of the state where the Employee works before signature]`
  - Context: … employees in California (Business and Professions Code section 16600), North Dakota, Oklahoma and Minnesota, and several states restrict non-competes by reference to earnings thresholds, advance notice, review periods or consideration (for example, Massachusetts, Illinois, Washington and Colorado) [VERIFY the current requirements of the state where the Employee works before signature].
  - Source: `src/lib/legal-studio/documents/w3/emp-20-non-compete-non-solicit-agreement.ts:135`

#### EMP-21 — ESOP Grant Letter (category EMP)

- **VR-0243** — note: `[VERIFY section 409A treatment with US tax counsel]`
  - Context: The Exercise Price is below the fair market value at grant ({{fmv\_at\_grant}}); the Options may therefore be subject to section 409A, with additional tax and interest for you, unless they are restructured before vesting [VERIFY section 409A treatment with US tax counsel].
  - Source: `src/lib/legal-studio/documents/w3/emp-21-esop-grant-letter.ts:112`

#### INC-08 — Infrastructure Regulatory Map & NIS2 / CER Applicability Memo (category INC)

- **VR-0385** — note: `[VERIFY]`
  - Context: Federal incident reporting applies to covered critical-infrastructure entities under the Cyber Incident Reporting for Critical Infrastructure Act of 2022 once the CISA final rule is in force [VERIFY], state breach-notification laws apply to personal information, and regulated customers (f
  - Source: `src/lib/legal-studio/documents/w4/inc-08-nis2-cer-applicability-memo.ts:219`

#### INC-10 — Vulnerability Disclosure Policy (VDP) & Safe Harbour (category INC)

- **VR-0258** — note: `[VERIFY that the policy remains in force]`
  - Context: In the United States, the Department of Justice has adopted a charging policy under which good-faith security research should not be charged under the Computer Fraud and Abuse Act [VERIFY that the policy remains in force].
  - Source: `src/lib/legal-studio/documents/w3/inc-10-vulnerability-disclosure-policy.ts:37`

#### LIT-19 — Affidavit / Statutory Declaration / Undertaking (category LIT)

- **VR-0281** — note: `[VERIFY the requirements of the receiving court or authority]`
  - Context: If it is to be used in a state court or before an authority that does not accept unsworn declarations, it shall instead be sworn before a notary in India and apostilled [VERIFY the requirements of the receiving court or authority].
  - Source: `src/lib/legal-studio/documents/w3/lit-19-affidavit-declaration-undertaking.ts:95`

#### REG-08 — Lobbying Registration & Disclosure (US LDA / EU Transparency Register) (category REG)

- **VR-0434** — note: `[VERIFY the current threshold]` — jurisdiction inferred from the sentence
  - Context: Registration is required because the registrant's lobbying expenses are expected to exceed the quarterly threshold in 2 U.S.C. 1603(a)(3), as adjusted every four years [VERIFY the current threshold], and expenses are then reported on each quarterly Form LD-2.
  - Source: `src/lib/legal-studio/documents/w4/reg-08-lobbying-registration-disclosure.ts:162`

#### REG-12 — Public-Sector Compliance Pack (FedRAMP / G-Cloud / MeitY / NCA) (category REG)

- **VR-0440** — note: `[VERIFY the agency\'s requirement]` — jurisdiction inferred from the sentence
  - Context: Federal data is hosted in the authorised boundary of the cloud service; agencies commonly require hosting and support in the United States, and any such commitment in the authorisation package or contract is recorded below [VERIFY the agency's requirement].
  - Source: `src/lib/legal-studio/documents/w4/reg-12-public-sector-compliance-pack.ts:23`

#### TRD-01 — Export Classification Record (ECCN / SCOMET) (category TRD)

- **VR-0463** — note: `[VERIFY]` — jurisdiction inferred from the sentence
  - Context: United States classification: ${e}. ${detail} Access to the software as a hosted service does not, by itself, export the software to the user, but any downloadable client, agent or source code is classified and controlled in its own right [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/trd-01-export-classification-record.ts:66`

#### TRD-04 — Anti-boycott Procedure & Request Report (category TRD)

- **VR-0466** — note: `[VERIFY]` — jurisdiction inferred from the sentence
  - Context: The request was received by a United States person in connection with an activity in United States commerce, so it is reportable under 15 C.F.R. § 760.5 unless an exception in that section applies; the {{compliance\_owner}} has checked the exceptions and none applies [VERIFY].
  - Source: `src/lib/legal-studio/documents/w4/trd-04-antiboycott-request-report.ts:55`

## Engine and template references (no legal review needed)

These 19 tags are counted in the total but assert nothing: they are code comments, the engine's own tag-detection code, or boilerplate that tells the reader what a tag means.

- **VR-0001** — `src/lib/legal-studio/assemble.ts:245` — [source line] const verifyItems = Array.from(new Set(text.match(/[^.]\*\[VERIFY[^\] ]\*\][^.]\*\./g) ?? [])).map((s) =\> s.trim());
- **VR-0002** — `src/lib/legal-studio/assemble.ts:251` — [source line] if (verifyItems.length) { g.push({ id: 'G10', name: 'Items marked [VERIFY] ', status: doc.tier === 'A' && values.counsel\_confirmed === 
- **VR-0003** — `src/lib/legal-studio/assemble.ts:251` — A' && values.counsel\_confirmed === true ? 'pass' : 'warn', detail: \`${verifyItems.length} statement(s) carry a [VERIFY] tag;
- **VR-0004** — `src/lib/legal-studio/countries-w2a.ts:7` — \* appear in contract text are clause-ready prose, and every statement the \* reviewing counsel must confirm carries a [VERIFY] tag (printed in the
- **VR-0022** — `src/lib/legal-studio/countries-w2b.ts:9` — \* printed in contract text are clause-ready prose, and an item marked \* [VERIFY] is printed in the compliance annex for the reviewing counsel to
- **VR-0035** — `src/lib/legal-studio/countries.ts:11` — Each statement carries the level of \* certainty the dossier gave it: an item marked [VERIFY] is printed in the
- **VR-0070** — `src/lib/legal-studio/documents/emp-w2-countries.ts:8` (EMP-01; EMP-02; EMP-04; EMP-07; EMP-20; EMP-26) — [source line] \* the law of the place of work, written as contract wording. Statements \* counsel must confirm carry a [VERIFY] tag. Kept in per-country maps so the
- **VR-0315** — `src/lib/legal-studio/documents/w4/acc-02-accessibility-audit-report.ts:180` (ACC-02) — Each is tagged VERIFY and must be confirmed or corrected, and this {{doc\_noun}} re-issued, before it is relied on for that point: ${items.map((t, i) =\> \`(${i + 1}) ${t} [VERIFY].
- **VR-0329** — `src/lib/legal-studio/documents/w4/cmp-20-country-compliance-pack.ts:96` (CMP-20) — const walk = (v: unknown, path: string): void =\> { if (typeof v === 'string') { if (v.includes('[VERIFY
- **VR-0331** — `src/lib/legal-studio/documents/w4/cmp-24-analytics-rulebook.ts:171` (CMP-24) — The conclusion is given subject to them, and each is closed or re-rated before the conclusion is relied on for a final decision: ${items.map((t, i) =\> \`(${i + 1}) ${t} [VERIFY].
- **VR-0333** — `src/lib/legal-studio/documents/w4/cmp-26-investigation-report.ts:117` (CMP-26) — The following items have not been verified and are confirmed before the findings are relied on: ${items.map((t, i) =\> \`(${i + 1}) ${t} [VERIFY].
- **VR-0372** — `src/lib/legal-studio/documents/w4/inc-02-breach-notification-matrix.ts:87` (INC-02) — INC02-ATTEST', 'each row reflects the notification requirement of its jurisdiction as confirmed at the date of this {{doc\_noun}}, save where a statement is marked [VERIFY].
- **VR-0373** — `src/lib/legal-studio/documents/w4/inc-03-notifiability-decision-memo.ts:12` (INC-03) — \* r. 7) and then the selected country from its rule pack; the decision and \* its timestamp, options, confidence and [VERIFY] items, and distribution.
- **VR-0375** — `src/lib/legal-studio/documents/w4/inc-03-notifiability-decision-memo.ts:64` (INC-03) — Privileged memo on whether an incident must be notified: question, short answer, facts, India analysis (CERT-In, DPDP) then the selected country, decision and timestamp, options, confidence, [VERIFY] items and distribution.
- **VR-0380** — `src/lib/legal-studio/documents/w4/inc-08-nis2-cer-applicability-memo.ts:116` (INC-08) — The following points are not yet verified. Each is marked [VERIFY] and must be confirmed or corrected, and this {{doc\_noun}} re-issued, before it is relied
- **VR-0381** — `src/lib/legal-studio/documents/w4/inc-08-nis2-cer-applicability-memo.ts:116` (INC-08) — Each is marked [VERIFY] and must be confirmed or corrected, and this {{doc\_noun}} re-issued, before it is relied on for that point: ${items.map((t, i) =\> \`(${i + 1}) ${t} [VERIFY].
- **VR-0417** — `src/lib/legal-studio/documents/w4/prv-20-dpo-opinion.ts:103` (PRV-20) — Confidence: ${CONFIDENCE[String(c.values.confidence)] ?? ''} ${v.length ? \`The following points are not yet verified. Each is marked [VERIFY] and is confirmed or corrected before the {{doc\_noun}} is relied on for that point: ${v.
- **VR-0418** — `src/lib/legal-studio/documents/w4/prv-20-dpo-opinion.ts:103` (PRV-20) — Each is marked [VERIFY] and is confirmed or corrected before the {{doc\_noun}} is relied on for that point: ${v.map((t, i) =\> \`(${i + 1}) ${t} [VERIFY].
- **VR-0471** — `src/lib/legal-studio/schema.ts:141` — … counsel\_confirmed', label: 'Counsel has reviewed this draft, including every item marked [VERIFY], and approved it for signature
