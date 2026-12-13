# Legal Studio counsel review pack

Every `[VERIFY ...]` tag in the Legal Studio document engine (`boardroomiq-apex/src/lib/legal-studio`): statements of law that a qualified lawyer must confirm before anyone relies on them.

- **471 items** (VR-0001 to VR-0471): 452 legal statements for review, 19 code/template references that need none.
- `verify-items-by-jurisdiction.md` — readable pack, grouped by jurisdiction then document. Start here.
- `verify-items.csv` — one row per item, with blank columns for the review (opens in Excel; UTF-8).

Generated 2026-12-13 by a text-only Node script (`extract.js`; regex over the .ts sources, nothing imported or executed). The count matches `grep -rno "\[VERIFY" src/lib/legal-studio --include=*.ts | wc -l`. Item ids follow file path then line order, so they change if tags are added or removed: regenerate and re-issue rather than mixing versions.

**To return the review:** fill in `counsel_status` (confirm / correct / reject), `counsel_comment` (corrected wording and authority), `reviewed_by` and `reviewed_on` in the CSV, and send it back. Quote the item id on every correction. No statement has been checked or altered in producing this pack.
