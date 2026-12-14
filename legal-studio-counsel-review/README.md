# Legal Studio counsel review pack

For qualified counsel. Two review lists on the Legal Studio document engine (`boardroomiq-apex/src/lib/legal-studio`), which generates 289 business legal documents for 21 countries, each meant to satisfy Indian law and the selected country's law. Nothing here has been legally checked.

- **Part A, VR-0001 to VR-0471:** every `[VERIFY ...]` tag. 452 are legal statements to confirm; 19 are code or template references that need no review.
- **Part B, ES-001 to ES-035:** questions on the approval and e-signature workflow (consent wording, email-code identity evidence, certificate, wet-ink exclusions, deeds, stamp duty, DocuSign and Leegality, retention and data protection). Questions only.

## Files
| File | Use |
|---|---|
| `Legal-Studio-Counsel-Review.xlsx` | **Record the review here.** Sheets: How to review; Summary; All items (452); one sheet per jurisdiction with 10+ items and "Other jurisdictions"; E-signature matters (35); Wet-ink lists by country (21); Non-legal references (19). |
| `Legal-Studio-Counsel-Review.docx` | The same items as a 180-page reading and mark-up copy: instructions, summary tables, Part A by jurisdiction then document, Part B. |
| `verify-items.csv` | Source data for Part A, one row per tag (UTF-8). |
| `verify-items-by-jurisdiction.md` | Plain-text version of Part A. |

## How to use
1. Send each country's lawyer their jurisdiction sheet (or the matching section of the Word file), plus "E-signature matters" and "Wet-ink lists by country". Indian counsel also needs "General – India".
2. For each item the lawyer picks a status from the list (Confirmed / Correct as amended / Reject / Needs local counsel), puts the corrected wording and authority in the comment, and enters name and date.
3. Each item is marked in one place only: "All items" or the jurisdiction sheet, which is a copy of the same rows. The Summary sheet counts progress per sheet.
4. Every correction must come back with its item ID.

Jurisdiction is inferred for 228 Part A items (100 from the wording of the sentence, 128 filed under "General / India" by default): see the "Jurisdiction basis" column, and ask counsel to flag any that belong elsewhere.

Generated 2026-12-14 from the CSV of 2026-12-13 and a read-only reading of the workflow source. Item IDs follow file and line order, so they change if tags are added or removed: regenerate and re-issue the whole pack; do not mix versions. In Word, right-click the contents list and choose Update Field if page numbers have shifted.
